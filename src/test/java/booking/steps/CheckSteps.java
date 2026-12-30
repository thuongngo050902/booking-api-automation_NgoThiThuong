package booking.steps;

import booking.api.ApiResponse;
import booking.api.JsonPath;
import booking.support.ScenarioState;
import booking.support.ScenarioState.Exchange;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import com.thoughtworks.gauge.ContinueOnFailure;
import com.thoughtworks.gauge.Step;
import com.thoughtworks.gauge.Table;
import com.thoughtworks.gauge.TableRow;
import org.assertj.core.api.SoftAssertions;

import java.util.List;
import java.util.stream.StreamSupport;

import static org.assertj.core.api.Assertions.assertThat;

/** Các step so response với kết quả mong đợi. Gửi nhiều lần thì kiểm mọi lần. */
public class CheckSteps {

    // ---------- Status, header, body ----------

    /** Status sai vẫn kiểm tiếp bước kế, để report cho thấy response có trả mã booking hay không. */
    @ContinueOnFailure
    @Step("kiểm tra status bằng <status>")
    public void checkStatus(int status) {
        forEachResponse((exchange, softly) ->
                softly.assertThat(exchange.response().status())
                        .as("%s: %s", exchange.name(), exchange.response()).isEqualTo(status));
    }

    /** Dùng khi tài liệu không ghi rõ mã nào. Theo chuẩn HTTP, 4xx là lỗi do người gửi, 5xx là lỗi của hệ thống. */
    @ContinueOnFailure
    @Step("kiểm tra status là mã lỗi 4xx")
    public void checkClientErrorStatus() {
        forEachResponse((exchange, softly) ->
                softly.assertThat(exchange.response().status())
                        .as("%s: %s", exchange.name(), exchange.response()).isBetween(400, 499));
    }

    @Step("kiểm tra header <name> chứa <text>")
    public void checkHeader(String name, String text) {
        forEachResponse((exchange, softly) ->
                softly.assertThat(exchange.response().header(name))
                        .as("%s: header %s", exchange.name(), name).contains(text));
    }

    @Step("kiểm tra body response thỏa các điều kiện trong bảng <table>")
    public void checkBody(Table table) {
        ScenarioState state = ScenarioState.current();
        forEachResponse((exchange, softly) -> {
            for (TableRow row : table.getTableRows()) {
                String path = row.getCell("path");
                String type = row.getCell("type");
                String expression = state.valueOf(row.getCell("expression"));
                JsonElement value = exchange.response().at(path);
                softly.assertThat(satisfies(value, type, expression))
                        .overridingErrorMessage("%s: %s (%s) phải là %s, %s. Thực tế: %s",
                                exchange.name(), path, row.getCell("ghi chú"), type, expression, value)
                        .isTrue();
            }
        });
    }

    @Step("kiểm tra body response không chứa các chữ trong bảng <table>")
    public void checkBodyDoesNotContain(Table table) {
        forEachResponse((exchange, softly) -> {
            for (TableRow row : table.getTableRows()) {
                softly.assertThat(exchange.response().body())
                        .as("%s: %s", exchange.name(), row.getCell("ghi chú")).doesNotContain(row.getCell("chữ"));
            }
        });
    }

    @Step("kiểm tra toàn bộ body giống <variable>")
    public void checkSameBody(String variable) {
        ScenarioState state = ScenarioState.current();
        assertThat(state.latestResponse().at("$")).as("body")
                .isEqualTo(JsonParser.parseString(state.valueOf(variable)));
    }

    // ---------- Danh sách ----------

    @Step("kiểm tra danh sách <path> có phần tử với <field> bằng <value>")
    public void checkListContains(String path, String field, String value) {
        String expected = ScenarioState.current().valueOf(value);
        List<String> actual = valuesInList(path, field);
        assertThat(actual.contains(expected))
                .overridingErrorMessage("Danh sách phải có %s %s. Danh sách thực tế: %s", field, expected, actual).isTrue();
    }

    @Step("kiểm tra danh sách <path> không có phần tử với <field> bằng <value>")
    public void checkListDoesNotContain(String path, String field, String value) {
        String unexpected = ScenarioState.current().valueOf(value);
        List<String> actual = valuesInList(path, field);
        assertThat(actual.contains(unexpected))
                .overridingErrorMessage("Danh sách không được có %s %s. Danh sách thực tế: %s", field, unexpected, actual).isFalse();
    }

    @Step("kiểm tra danh sách <path> có đúng <count> phần tử với <field> bằng <value>")
    public void checkListContainsTimes(String path, int count, String field, String value) {
        List<String> actual = valuesInList(path, field);
        assertThat(actual.stream().filter(value::equals).count())
                .as("số lần %s %s có trong danh sách %s", field, value, actual).isEqualTo(count);
    }

    @Step("kiểm tra danh sách <path> trống")
    public void checkListIsEmpty(String path) {
        assertThat(items(path)).as("danh sách").isEmpty();
    }

    @Step("kiểm tra mọi phần tử của danh sách <path> thỏa các điều kiện trong bảng <table>")
    public void checkEveryItem(String path, Table table) {
        List<JsonObject> items = items(path);
        assertThat(items).as("danh sách").isNotEmpty();
        SoftAssertions softly = new SoftAssertions();
        for (int i = 0; i < items.size(); i++) {
            for (TableRow row : table.getTableRows()) {
                JsonElement value = JsonPath.find(items.get(i), row.getCell("path"));
                softly.assertThat(satisfies(value, row.getCell("type"), row.getCell("expression")))
                        .overridingErrorMessage("Phần tử thứ %s: %s (%s) phải là %s, %s. Thực tế: %s",
                                i + 1, row.getCell("path"), row.getCell("ghi chú"),
                                row.getCell("type"), row.getCell("expression"), value)
                        .isTrue();
            }
        }
        softly.assertAll();
    }

    // ---------- So với thông tin đã gửi ----------

    @Step("kiểm tra <path> trong response giống thông tin đã gửi")
    public void checkMatchesSent(String path) {
        forEachResponse((exchange, softly) ->
                compareBooking(softly, exchange.name(), exchange.sent(), exchange.response().at(path)));
    }

    @Step("kiểm tra <path> trong response giống thông tin lúc tạo")
    public void checkMatchesCreated(String path) {
        ScenarioState state = ScenarioState.current();
        SoftAssertions softly = new SoftAssertions();
        compareBooking(softly, "booking xem được", state.lastCreated.sent(), state.latestResponse().at(path));
        softly.assertAll();
    }

    @Step("kiểm tra danh sách <path> có đúng một phần tử với <field> bằng <value>, giống thông tin lúc tạo")
    public void checkListItemMatchesCreated(String path, String field, String value) {
        ScenarioState state = ScenarioState.current();
        String expected = state.valueOf(value);
        List<JsonObject> found = items(path).stream()
                .filter(item -> textOf(item.get(field)).equals(expected))
                .toList();
        assertThat(found).as("phần tử có %s bằng %s", field, expected).hasSize(1);
        SoftAssertions softly = new SoftAssertions();
        compareBooking(softly, "booking trong danh sách", state.lastCreated.sent(), found.get(0));
        softly.assertAll();
    }

    /** Danh sách có thể có booking của người khác, nên chỉ kiểm các booking do scenario này tạo. */
    @Step("kiểm tra danh sách <path> có đủ các booking vừa tạo, mỗi booking đúng một lần, giống thông tin lúc tạo")
    public void checkListHasAllCreated(String path) {
        List<Exchange> created = ScenarioState.current().created;
        assertThat(created).as("booking scenario đã tạo").isNotEmpty();
        SoftAssertions softly = new SoftAssertions();
        for (Exchange exchange : created) {
            String bookingId = String.valueOf(exchange.response().bookingId());
            List<JsonObject> found = items(path).stream()
                    .filter(item -> textOf(item.get("bookingid")).equals(bookingId))
                    .toList();
            softly.assertThat(found).as("số lần booking %s có trong danh sách", bookingId).hasSize(1);
            if (found.size() == 1) {
                compareBooking(softly, "booking " + bookingId, exchange.sent(), found.get(0));
            }
        }
        softly.assertAll();
    }

    // ---------- Phần dùng chung ----------

    private interface ResponseCheck {
        void run(Exchange exchange, SoftAssertions softly);
    }

    /** Kiểm mọi response của lần gửi gần nhất, rồi báo tất cả chỗ sai cùng lúc. */
    private static void forEachResponse(ResponseCheck check) {
        List<Exchange> latest = ScenarioState.current().latest;
        assertThat(latest).as("response cần kiểm").isNotEmpty();
        SoftAssertions softly = new SoftAssertions();
        latest.forEach(exchange -> check.run(exchange, softly));
        softly.assertAll();
    }

    private static void compareBooking(SoftAssertions softly, String name, JsonObject sent, JsonElement actual) {
        // Email và số điện thoại không có trong response nên không so được.
        for (String field : List.of("roomid", "firstname", "lastname", "depositpaid", "bookingdates")) {
            softly.assertThat(JsonPath.find(actual, "$." + field)).as("%s: %s", name, field).isEqualTo(sent.get(field));
        }
    }

    private static List<JsonObject> items(String path) {
        ApiResponse response = ScenarioState.current().latestResponse();
        JsonElement list = response.at(path);
        if (list == null || !list.isJsonArray()) {
            throw new AssertionError("Response không có danh sách " + path + ": " + response);
        }
        return StreamSupport.stream(list.getAsJsonArray().spliterator(), false)
                .map(JsonElement::getAsJsonObject)
                .toList();
    }

    private static List<String> valuesInList(String path, String field) {
        return items(path).stream().map(item -> textOf(item.get(field))).toList();
    }

    private static String textOf(JsonElement value) {
        return value == null || value.isJsonNull() ? "(không có)" : value.getAsString();
    }

    /** Kiểm một giá trị theo type và expression ghi trong bảng. */
    private static boolean satisfies(JsonElement value, String type, String expression) {
        if (expression.equals("not exist")) {
            return value == null;
        }
        if (value == null || value.isJsonNull() || !hasType(value, type)) {
            return false;
        }
        return switch (expression) {
            case "not null" -> true;
            case "not empty" -> !value.getAsString().isBlank();
            default -> value.getAsString().equals(expression);
        };
    }

    private static boolean hasType(JsonElement value, String type) {
        boolean isPrimitive = value.isJsonPrimitive();
        return switch (type) {
            case "any" -> true;
            case "array" -> value.isJsonArray();
            case "number" -> isPrimitive && value.getAsJsonPrimitive().isNumber();
            case "bool" -> isPrimitive && value.getAsJsonPrimitive().isBoolean();
            case "string" -> isPrimitive && value.getAsJsonPrimitive().isString();
            case "date" -> isPrimitive && value.getAsString().matches("\\d{4}-\\d{2}-\\d{2}");
            default -> throw new IllegalArgumentException("Bảng ghi type không hỗ trợ: " + type);
        };
    }
}
