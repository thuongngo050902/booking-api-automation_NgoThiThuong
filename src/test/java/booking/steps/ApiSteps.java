package booking.steps;

import booking.api.JsonPath;
import booking.support.AdminSession;
import booking.support.ScenarioState;
import booking.support.TestConfig;
import com.google.gson.JsonElement;
import com.google.gson.JsonNull;
import com.google.gson.JsonObject;
import com.google.gson.JsonPrimitive;
import com.thoughtworks.gauge.SkipScenarioException;
import com.thoughtworks.gauge.Step;
import com.thoughtworks.gauge.Table;
import com.thoughtworks.gauge.TableRow;

/** Các step chuẩn bị request, gửi đi và lưu giá trị. Step kiểm tra nằm ở CheckSteps và CalendarSteps. */
public class ApiSteps {

    // ---------- Chuẩn bị request ----------

    @Step("khởi tạo request")
    public void startRequest() {
        ScenarioState.current().startRequest();
    }

    @Step("với headers <table>")
    public void withHeaders(Table table) {
        ScenarioState state = ScenarioState.current();
        for (TableRow row : table.getTableRows()) {
            state.headers.put(row.getCell("key"), state.valueOf(row.getCell("value")));
        }
    }

    @Step("với query params <table>")
    public void withQueryParams(Table table) {
        ScenarioState state = ScenarioState.current();
        for (TableRow row : table.getTableRows()) {
            state.queryParams.put(row.getCell("key"), state.valueOf(row.getCell("value")));
        }
    }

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

    @Step("đổi các field trong json body <table>")
    public void changeJsonBody(Table table) {
        for (TableRow row : table.getTableRows()) {
            changeField(ScenarioState.current().body, row.getCell("field"), row.getCell("value"));
        }
    }

    // ---------- Gửi ----------

    @Step("gửi request <method> đến <url>")
    public void send(String method, String url) {
        ScenarioState state = ScenarioState.current();
        state.latest.clear();
        state.send("response", method, url, state.body);
    }

    @Step("gửi request <method> đến <url> với path params <table>")
    public void sendWithPathParams(String method, String url, Table table) {
        String path = url;
        for (TableRow row : table.getTableRows()) {
            String value = ScenarioState.current().valueOf(row.getCell("value"));
            path = path.replace("{" + row.getCell("name") + "}", value);
        }
        send(method, path);
    }

    @Step("gửi request <method> đến <url> nhiều lần, mỗi lần chỉ đổi một field <table>")
    public void sendChangingOneField(String method, String url, Table table) {
        ScenarioState state = ScenarioState.current();
        state.latest.clear();
        for (TableRow row : table.getTableRows()) {
            // Mỗi lần dùng một khoảng ngày trống khác, để không bị từ chối nhầm vì trùng lịch.
            state.dates.moveToNextFreeDates();
            JsonObject body = state.body.deepCopy();
            changeField(body, row.getCell("field"), row.getCell("value"));
            state.send(row.getCell("trường hợp"), method, url, body);
        }
    }

    @Step("gửi request <method> đến <url> lần lượt theo từng dòng <table>")
    public void sendForEachRow(String method, String url, Table table) {
        ScenarioState state = ScenarioState.current();
        state.latest.clear();
        for (TableRow row : table.getTableRows()) {
            JsonObject body = state.body.deepCopy();
            for (String column : table.getColumnNames()) {
                if (!column.equals("trường hợp")) {
                    changeField(body, column, row.getCell(column));
                }
            }
            state.send(row.getCell("trường hợp"), method, url, body);
        }
    }

    // ---------- Lưu giá trị để dùng ở step sau ----------

    @Step("lưu giá trị body <path> vào <variable>")
    public void saveBodyValue(String path, String variable) {
        ScenarioState state = ScenarioState.current();
        JsonElement value = state.latestResponse().at(path);
        if (value == null || value.isJsonNull()) {
            throw new IllegalStateException("Response không có " + path + ": " + state.latestResponse());
        }
        state.save(variable, value.getAsString());
    }

    @Step("lưu toàn bộ body vào <variable>")
    public void saveBody(String variable) {
        ScenarioState state = ScenarioState.current();
        state.save(variable, state.latestResponse().body());
    }

    // ---------- Admin ----------

    @Step("cần tài khoản admin")
    public void requireAdminAccount() {
        if (!TestConfig.hasAdminAccount()) {
            throw new SkipScenarioException("Chưa khai báo BOOKING_ADMIN_USERNAME và BOOKING_ADMIN_PASSWORD");
        }
    }

    @Step("lưu token trong response vào <variable>")
    public void saveToken(String variable) {
        ScenarioState state = ScenarioState.current();
        state.save(variable, AdminSession.tokenFrom(state.latestResponse()));
    }

    // ---------- Phần dùng chung ----------

    private static JsonElement toJson(String type, String value) {
        return switch (type) {
            case "string" -> new JsonPrimitive(value);
            case "number" -> new JsonPrimitive(Integer.parseInt(value));
            case "bool" -> new JsonPrimitive(Boolean.parseBoolean(value));
            default -> throw new IllegalArgumentException("Bảng json body ghi type không hỗ trợ: " + type);
        };
    }

    /** Đổi một field của body hợp lệ. Giữ nguyên kiểu dữ liệu của field đó. */
    private static void changeField(JsonObject body, String field, String value) {
        String path = field.startsWith("check") ? "$.bookingdates." + field : "$." + field;
        JsonElement current = JsonPath.find(body, path);
        if (current == null) {
            throw new IllegalArgumentException("Body không có field " + field);
        }
        switch (value) {
            case "không gửi" -> JsonPath.remove(body, path);
            case "null" -> JsonPath.set(body, path, JsonNull.INSTANCE);
            case "\"\"" -> JsonPath.set(body, path, new JsonPrimitive(""));
            default -> {
                JsonPrimitive old = current.getAsJsonPrimitive();
                String type = old.isNumber() ? "number" : old.isBoolean() ? "bool" : "string";
                JsonPath.set(body, path, toJson(type, value));
            }
        }
    }
}
