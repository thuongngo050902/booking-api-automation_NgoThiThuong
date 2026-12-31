package booking.support;

import booking.api.ApiClient;
import booking.api.ApiResponse;
import com.google.gson.Gson;
import com.google.gson.GsonBuilder;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import com.thoughtworks.gauge.Gauge;
import com.thoughtworks.gauge.datastore.ScenarioDataStore;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;
import java.util.stream.Collectors;

/** Những gì các step trong cùng một scenario cần nhớ để dùng chung. Mỗi scenario có một bản riêng. */
public final class ScenarioState {

    /** Tên dùng khi một bước chỉ gửi một request, tức là không có nhiều trường hợp để phân biệt. */
    public static final String SINGLE_REQUEST = "response";

    /** Một lần gửi request: trường hợp nào, body đã gửi, response nhận được. */
    public record Exchange(String name, JsonObject sent, ApiResponse response) {
    }

    private static final String KEY = "scenario-state";
    private static final Pattern VARIABLE = Pattern.compile(":(SC|ENV)_\\w+");
    // Giữ lại giá trị null khi đổi sang JSON, vì có scenario cố tình gửi null.
    private static final Gson GSON = new GsonBuilder().serializeNulls().create();

    // Request đang chuẩn bị
    public final Map<String, String> headers = new LinkedHashMap<>();
    public final Map<String, String> queryParams = new LinkedHashMap<>();
    public JsonObject body;

    /** Kết quả của lần gửi gần nhất. Gửi nhiều lần trong một step thì có nhiều kết quả. */
    public final List<Exchange> latest = new ArrayList<>();
    /** Booking được tạo gần nhất. */
    public Exchange lastCreated;
    /** Mọi booking scenario đã tạo, kèm thông tin đã gửi của từng booking. */
    public final List<Exchange> created = new ArrayList<>();

    public final SampleDates dates = new SampleDates();
    public final Map<String, List<Stay>> calendarBefore = new HashMap<>();
    private final Map<String, String> variables = new HashMap<>();

    /** Bộ nhớ của scenario đang chạy. Scenario mới thì tạo bộ nhớ mới, nên không dính dữ liệu của scenario trước. */
    public static ScenarioState current() {
        ScenarioState state = (ScenarioState) ScenarioDataStore.get(KEY);
        if (state == null) {
            state = new ScenarioState();
            ScenarioDataStore.put(KEY, state);
        }
        return state;
    }

    /** Xóa request cũ. */
    public void startRequest() {
        headers.clear();
        queryParams.clear();
        body = null;
    }

    /** Gửi request đang chuẩn bị. Ngày mẫu được đổi sang ngày thật ngay trước khi gửi. */
    public void send(String name, String method, String path, JsonObject bodyToSend) {
        String actualBody = bodyToSend == null ? null : dates.replaceIn(GSON.toJson(bodyToSend));
        JsonObject sent = actualBody == null ? null : JsonParser.parseString(actualBody).getAsJsonObject();
        send(name, method, path, actualBody, sent);
    }

    /** Gửi body đúng từng chữ, dùng khi cần body không phải JSON hợp lệ. Không có body thì truyền null. */
    public void sendText(String name, String method, String path, String body) {
        send(name, method, path, body, null);
    }

    /** Nơi mọi request của scenario đi qua: gửi, nhớ kết quả, nhớ booking đã tạo để dọn, ghi vào report. */
    private void send(String name, String method, String path, String actualBody, JsonObject sent) {
        String query = queryParams.entrySet().stream()
                .map(param -> param.getKey() + "=" + param.getValue())
                .collect(Collectors.joining("&"));
        String actualPath = dates.replaceIn(query.isEmpty() ? path : path + "?" + query);

        ApiResponse response = ApiClient.send(method, actualPath, headers, actualBody);

        Exchange exchange = new Exchange(name, sent, response);
        latest.add(exchange);
        if (!method.equals("GET") && response.bookingId() != null) {
            lastCreated = exchange;
            created.add(exchange);
        }
        writeToReport(exchange, method + " " + actualPath, actualBody);
    }

    /** Ghi request và response vào report. ApiResponse tự che token và thông tin khách. Đăng nhập thì không in body gửi đi vì có mật khẩu. */
    private static void writeToReport(Exchange exchange, String request, String body) {
        ApiResponse response = exchange.response();
        if (!exchange.name().equals(SINGLE_REQUEST)) {
            Gauge.writeMessage("Trường hợp: " + exchange.name());
        }
        if (body == null || request.startsWith("GET ") || request.contains("/auth/")) {
            Gauge.writeMessage("`" + response + "`");
        } else {
            Gauge.writeMessage("`" + request + " " + body + "`");
            Gauge.writeMessage("`→ HTTP " + response.status() + " " + response.body() + "`");
        }
    }

    /** Response của lần gửi gần nhất. */
    public ApiResponse latestResponse() {
        if (latest.isEmpty()) {
            throw new IllegalStateException("Chưa có step nào gửi request");
        }
        return latest.get(latest.size() - 1).response();
    }

    /** Lưu một giá trị để bước sau dùng lại qua tên :SC_… */
    public void save(String variable, String value) {
        variables.put(variable, value);
    }

    /** Đổi :SC_… thành giá trị đã lưu trong scenario, :ENV_… thành environment variable. Phần còn lại giữ nguyên. */
    public String valueOf(String text) {
        return VARIABLE.matcher(text).replaceAll(match -> Matcher.quoteReplacement(lookUp(match.group())));
    }

    /** Tìm giá trị theo tên. Chưa có thì báo lỗi rõ ràng, không gửi giá trị trống. */
    private String lookUp(String name) {
        String value = name.startsWith(":ENV_")
                ? System.getenv(name.substring(":ENV_".length()))
                : variables.get(name);
        if (value == null) {
            throw new IllegalStateException("Chưa có giá trị cho " + name);
        }
        return value;
    }
}
