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
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.CompletionException;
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

        String request = method + " " + actualPath;
        boolean showBody = actualBody != null && !method.equals("GET") && !path.contains("/auth/");
        // Ghi body trước khi gửi, để mất mạng hay quá giờ thì report vẫn cho biết đã gửi gì.
        writeRequest(name, request, showBody ? actualBody : null);
        ApiResponse response = ApiClient.send(method, actualPath, headers, actualBody);
        writeResponse(response, showBody);
        remember(method, new Exchange(name, sent, response));
    }

    /**
     * Gửi mọi request rồi mới chờ response, để các request tới hệ thống gần như cùng lúc.
     * Một request bị lỗi mạng thì vẫn ghi nhận các request còn lại, để booking đã tạo được xóa.
     */
    public void sendTogether(String method, String path, Map<String, JsonObject> bodies) {
        Map<String, String> texts = new LinkedHashMap<>();
        bodies.forEach((name, bodyToSend) -> texts.put(name, dates.replaceIn(GSON.toJson(bodyToSend))));
        Map<String, CompletableFuture<ApiResponse>> waiting = new LinkedHashMap<>();
        texts.forEach((name, text) -> waiting.put(name, ApiClient.sendAsync(method, path, headers, text)));

        List<String> errors = new ArrayList<>();
        waiting.forEach((name, future) -> {
            writeRequest(name, method + " " + path, texts.get(name));
            try {
                ApiResponse response = future.join();
                writeResponse(response, true);
                remember(method, new Exchange(name, JsonParser.parseString(texts.get(name)).getAsJsonObject(), response));
            } catch (CompletionException e) {
                errors.add(name + ": " + e.getCause());
            }
        });
        if (!errors.isEmpty()) {
            throw new IllegalStateException("Không gọi được " + method + " " + path + ". " + String.join(". ", errors));
        }
    }

    /** Nhớ kết quả để bước sau kiểm tra, nhớ booking đã tạo để xóa sau scenario. */
    private void remember(String method, Exchange exchange) {
        latest.add(exchange);
        if (!method.equals("GET") && exchange.response().bookingId() != null) {
            lastCreated = exchange;
            created.add(exchange);
        }
    }

    /** Ghi tên trường hợp và body gửi đi vào report. Đăng nhập thì body là null, vì không được in mật khẩu. */
    private static void writeRequest(String name, String request, String body) {
        if (!name.equals(SINGLE_REQUEST)) {
            Gauge.writeMessage("Trường hợp: " + name);
        }
        if (body != null) {
            Gauge.writeMessage("`" + request + " " + body + "`");
        }
    }

    /** Ghi response vào report, ApiResponse lo phần che token và thông tin khách. Request đã ghi rồi thì chỉ ghi phần trả về. */
    private static void writeResponse(ApiResponse response, boolean requestWritten) {
        Gauge.writeMessage("`" + (requestWritten ? response.result() : response) + "`");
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
