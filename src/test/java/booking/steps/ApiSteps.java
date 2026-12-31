package booking.steps;

import booking.api.JsonPath;
import booking.support.AdminSession;
import booking.support.ScenarioState;
import booking.support.TestConfig;
import com.google.gson.JsonElement;
import com.google.gson.JsonNull;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import com.google.gson.JsonPrimitive;
import com.thoughtworks.gauge.SkipScenarioException;
import com.thoughtworks.gauge.Step;
import com.thoughtworks.gauge.Table;
import com.thoughtworks.gauge.TableRow;

import java.util.LinkedHashMap;
import java.util.Map;

/** Các step chuẩn bị request, gửi đi và lưu giá trị. Step kiểm tra nằm ở CheckSteps và CalendarSteps. */
public class ApiSteps {

    // ---------- Chuẩn bị request ----------

    /** Xóa header, query params, body cũ để bắt đầu một request mới. */
    @Step("khởi tạo request")
    public void startRequest() {
        ScenarioState.current().startRequest();
    }

    /** Thêm header. Mỗi dòng của bảng là một header: key là tên, value là giá trị. */
    @Step("với headers <table>")
    public void withHeaders(Table table) {
        ScenarioState state = ScenarioState.current();
        for (TableRow row : table.getTableRows()) {
            state.headers.put(row.getCell("key"), state.valueOf(row.getCell("value")));
        }
    }

    /** Token là mã nhận khi đăng nhập, gửi trong header Cookie: token=... để hệ thống biết là admin. */
    @Step("với token <token> trong header Cookie")
    public void withToken(String token) {
        ScenarioState state = ScenarioState.current();
        state.headers.put("Cookie", "token=" + state.valueOf(token));
    }

    /** Thêm query param vào sau path, ví dụ ?roomid=1. */
    @Step("với query params <table>")
    public void withQueryParams(Table table) {
        ScenarioState state = ScenarioState.current();
        for (TableRow row : table.getTableRows()) {
            state.queryParams.put(row.getCell("key"), state.valueOf(row.getCell("value")));
        }
    }

    /** Ghép body JSON từ bảng, mỗi dòng là một field: path là vị trí, type là kiểu dữ liệu, value là giá trị. */
    @Step("với json body <table>")
    public void withJsonBody(Table table) {
        ScenarioState state = ScenarioState.current();
        if (state.body == null) {
            state.body = new JsonObject();
        }
        for (TableRow row : table.getTableRows()) {
            JsonElement value = toJson(row.getCell("type"), state.valueOf(row.getCell("value")));
            JsonPath.set(state.body, row.getCell("path"), value);
        }
    }

    /** Lấy body hợp lệ đã chuẩn bị, chỉ đổi những field có trong bảng. */
    @Step("đổi các field trong json body <table>")
    public void changeJsonBody(Table table) {
        for (TableRow row : table.getTableRows()) {
            changeField(ScenarioState.current().body, row.getCell("field"), typeIn(table, row), row.getCell("value"));
        }
    }

    // ---------- Gửi ----------

    /** Gửi request đã chuẩn bị. Kết quả được nhớ lại để các bước kiểm tra dùng. */
    @Step("gửi request <method> đến <url>")
    public void send(String method, String url) {
        ScenarioState state = ScenarioState.current();
        state.latest.clear();
        state.send(ScenarioState.SINGLE_REQUEST, method, url, state.body);
    }

    /** Thay chỗ trống trong path rồi gửi, ví dụ /api/room/{roomid} thành /api/room/1. */
    @Step("gửi request <method> đến <url> với path params <table>")
    public void sendWithPathParams(String method, String url, Table table) {
        String path = url;
        for (TableRow row : table.getTableRows()) {
            String value = ScenarioState.current().valueOf(row.getCell("value"));
            path = path.replace("{" + row.getCell("name") + "}", value);
        }
        send(method, path);
    }

    /** Mỗi dòng của bảng là một lần gửi. Mỗi lần chỉ sai một field, nên bị từ chối là do đúng field đó. */
    @Step("gửi request <method> đến <url> nhiều lần, mỗi lần chỉ đổi một field <table>")
    public void sendChangingOneField(String method, String url, Table table) {
        ScenarioState state = ScenarioState.current();
        state.latest.clear();
        for (TableRow row : table.getTableRows()) {
            // Mỗi lần dùng một khoảng ngày trống khác, để không bị từ chối nhầm vì trùng lịch.
            state.dates.moveToNextFreeDates();
            JsonObject body = state.body.deepCopy();
            changeField(body, row.getCell("field"), typeIn(table, row), row.getCell("value"));
            state.send(row.getCell("trường hợp"), method, url, body);
        }
    }

    /** Mỗi dòng của bảng là một lần gửi, đổi mọi field có trong dòng đó. */
    @Step("gửi request <method> đến <url> lần lượt theo từng dòng <table>")
    public void sendForEachRow(String method, String url, Table table) {
        ScenarioState state = ScenarioState.current();
        state.latest.clear();
        for (TableRow row : table.getTableRows()) {
            state.send(row.getCell("trường hợp"), method, url, bodyOf(table, row));
        }
    }

    /** Mỗi dòng của bảng là một request, gửi hết rồi mới chờ response. Dùng để thử nhiều khách đặt cùng lúc. */
    @Step("gửi request <method> đến <url> cùng lúc, mỗi dòng một request <table>")
    public void sendTogether(String method, String url, Table table) {
        ScenarioState state = ScenarioState.current();
        state.latest.clear();
        Map<String, JsonObject> bodies = new LinkedHashMap<>();
        for (TableRow row : table.getTableRows()) {
            bodies.put(row.getCell("trường hợp"), bodyOf(table, row));
        }
        state.sendTogether(method, url, bodies);
    }

    /** Lấy body hợp lệ đã chuẩn bị, đổi mọi field có trong dòng này. */
    private static JsonObject bodyOf(Table table, TableRow row) {
        JsonObject body = ScenarioState.current().body.deepCopy();
        for (String column : table.getColumnNames()) {
            if (!column.equals("trường hợp")) {
                changeField(body, column, null, row.getCell(column));
            }
        }
        return body;
    }

    /** Gửi body đúng từng chữ như trong bảng, dùng khi cố tình gửi JSON hỏng hoặc không gửi body. */
    @Step("gửi request <method> đến <url> lần lượt với từng body <table>")
    public void sendEachBody(String method, String url, Table table) {
        ScenarioState state = ScenarioState.current();
        state.latest.clear();
        for (TableRow row : table.getTableRows()) {
            String body = row.getCell("body");
            state.sendText(row.getCell("trường hợp"), method, url, body.equals("không gửi") ? null : body);
        }
    }

    /** Mỗi dòng của bảng là một lần gửi, với query param lấy từ dòng đó. */
    @Step("gửi request <method> đến <url> nhiều lần, query params theo từng dòng <table>")
    public void sendWithQueryParamsOfEachRow(String method, String url, Table table) {
        ScenarioState state = ScenarioState.current();
        state.latest.clear();
        for (TableRow row : table.getTableRows()) {
            state.queryParams.clear();
            for (String column : table.getColumnNames()) {
                if (!column.equals("trường hợp")) {
                    state.queryParams.put(column, row.getCell(column));
                }
            }
            state.send(row.getCell("trường hợp"), method, url, state.body);
        }
    }

    // ---------- Lưu giá trị để dùng ở step sau ----------

    /** Nhớ một giá trị trong response cho bước sau, ví dụ mã booking vừa tạo. */
    @Step("lưu giá trị body <path> vào <variable>")
    public void saveBodyValue(String path, String variable) {
        ScenarioState state = ScenarioState.current();
        JsonElement value = state.latestResponse().at(path);
        if (value == null || value.isJsonNull()) {
            throw new IllegalStateException("Response không có " + path + ": " + state.latestResponse());
        }
        state.save(variable, value.getAsString());
    }

    /** Nhớ cả response để so lại ở bước sau. */
    @Step("lưu toàn bộ body vào <variable>")
    public void saveBody(String variable) {
        ScenarioState state = ScenarioState.current();
        state.save(variable, state.latestResponse().body());
    }

    // ---------- Admin ----------

    /** Không có tài khoản thì bỏ qua scenario (Skipped), không tính là Fail. */
    @Step("cần tài khoản admin")
    public void requireAdminAccount() {
        if (!TestConfig.hasAdminAccount()) {
            throw new SkipScenarioException("Chưa khai báo BOOKING_ADMIN_USERNAME và BOOKING_ADMIN_PASSWORD");
        }
    }

    /** Nhớ token, là mã nhận được khi đăng nhập, để gửi kèm các request cần quyền admin. */
    @Step("lưu token trong response vào <variable>")
    public void saveToken(String variable) {
        ScenarioState state = ScenarioState.current();
        state.save(variable, AdminSession.tokenFrom(state.latestResponse()));
    }

    // ---------- Phần dùng chung ----------

    /** Đổi chữ trong bảng sang đúng kiểu JSON, ví dụ chữ 1 thành số 1. */
    private static JsonElement toJson(String type, String value) {
        return switch (type) {
            case "string" -> new JsonPrimitive(value);
            case "number" -> new JsonPrimitive(Long.parseLong(value));
            case "bool" -> new JsonPrimitive(toBoolean(value));
            case "object" -> JsonParser.parseString(value).getAsJsonObject();
            default -> throw new IllegalArgumentException("Bảng json body ghi type không hỗ trợ: " + type);
        };
    }

    /** Chỉ nhận true hoặc false. Boolean.parseBoolean đổi mọi chữ khác thành false mà không báo. */
    private static boolean toBoolean(String value) {
        if (!value.equals("true") && !value.equals("false")) {
            throw new IllegalArgumentException("Kiểu bool chỉ nhận true hoặc false, không nhận " + value);
        }
        return value.equals("true");
    }

    /** Bảng có cột type thì gửi đúng kiểu đó, không có thì trả về null để giữ kiểu cũ của field. */
    private static String typeIn(Table table, TableRow row) {
        return table.getColumnNames().contains("type") ? row.getCell("type") : null;
    }

    /** Đổi một field của body hợp lệ. Không ghi type thì giữ nguyên kiểu dữ liệu của field đó. */
    private static void changeField(JsonObject body, String field, String type, String value) {
        // checkin và checkout nằm trong bookingdates, các field khác nằm ngay trong body.
        String path = field.startsWith("check") ? "$.bookingdates." + field : "$." + field;
        JsonElement current = JsonPath.find(body, path);
        if (current == null) {
            throw new IllegalArgumentException("Body không có field " + field);
        }
        switch (value) {
            case "không gửi" -> JsonPath.remove(body, path);
            case "null" -> JsonPath.set(body, path, JsonNull.INSTANCE);
            case "\"\"" -> JsonPath.set(body, path, new JsonPrimitive(""));
            case "3 khoảng trắng" -> JsonPath.set(body, path, new JsonPrimitive("   "));
            default -> JsonPath.set(body, path, toJson(type == null ? typeOf(current) : type, value));
        }
    }

    /** Kiểu dữ liệu hiện tại của một field. */
    private static String typeOf(JsonElement value) {
        if (!value.isJsonPrimitive()) {
            return "object";
        }
        JsonPrimitive primitive = value.getAsJsonPrimitive();
        return primitive.isNumber() ? "number" : primitive.isBoolean() ? "bool" : "string";
    }
}
