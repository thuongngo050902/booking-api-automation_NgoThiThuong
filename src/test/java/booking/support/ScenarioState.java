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

    public static ScenarioState current() {
        ScenarioState state = (ScenarioState) ScenarioDataStore.get(KEY);
        if (state == null) {
            state = new ScenarioState();
            ScenarioDataStore.put(KEY, state);
        }
        return state;
    }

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
        writeToReport(method + " " + actualPath, actualBody, response);
    }

    /** Ghi request và status vào report. Chỉ in body khi tạo booking: đăng nhập có mật khẩu, API xem có dữ liệu người khác. */
    private static void writeToReport(String request, String body, ApiResponse response) {
        if (response.bookingId() == null && (body == null || request.contains("/auth/"))) {
            Gauge.writeMessage(request + " → HTTP " + response.status());
        } else {
            Gauge.writeMessage("`" + request + " " + body + "`");
            Gauge.writeMessage("`→ HTTP " + response.status() + " " + response.body() + "`");
        }
    }

    public ApiResponse latestResponse() {
        if (latest.isEmpty()) {
            throw new IllegalStateException("Chưa có step nào gửi request");
        }
        return latest.get(latest.size() - 1).response();
    }

    public void save(String variable, String value) {
        variables.put(variable, value);
    }

    /** Đổi :SC_… thành giá trị đã lưu trong scenario, :ENV_… thành biến môi trường. Phần còn lại giữ nguyên. */
    public String valueOf(String text) {
        return VARIABLE.matcher(text).replaceAll(match -> Matcher.quoteReplacement(lookUp(match.group())));
    }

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
