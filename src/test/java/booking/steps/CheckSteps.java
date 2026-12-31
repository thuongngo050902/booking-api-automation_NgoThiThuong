package booking.steps;

import booking.api.ApiResponse;
import booking.api.JsonPath;
import booking.support.Checks;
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
import java.util.stream.Collectors;
import java.util.stream.StreamSupport;

/** Các step so response với kết quả mong đợi. Gửi nhiều lần thì kiểm tra mọi lần. */
public class CheckSteps {

    // ---------- Status, header, body ----------

    /** Status sai vẫn kiểm tra tiếp bước kế, để report cho thấy response có trả mã booking hay không. */
    @ContinueOnFailure
    @Step("kiểm tra status bằng <status>")
    public void checkStatus(int status) {
        forEachResponse((exchange, softly) ->
                softly.assertThat(exchange.response().status())
                        .overridingErrorMessage("%sĐúng ra status %s. Thực tế status %s.",
                                caseName(exchange), status, exchange.response().status())
                        .isEqualTo(status));
    }

    /** Dùng khi nhiều khách đặt cùng lúc. Sai vẫn chạy tiếp, để report cho thấy lịch phòng có thêm mấy booking. */
    @ContinueOnFailure
    @Step("kiểm tra đúng một request trả status <status>, các request còn lại trả status <otherStatus>")
    public void checkOnlyOneStatus(int status, int otherStatus) {
        List<Exchange> exchanges = ScenarioState.current().latest;
        long matched = exchanges.stream().filter(exchange -> exchange.response().status() == status).count();
        long others = exchanges.stream().filter(exchange -> exchange.response().status() == otherStatus).count();
        String actual = exchanges.stream()
                .map(exchange -> exchange.name() + " " + exchange.response().status())
                .collect(Collectors.joining(", "));
        Checks.run(softly -> softly.assertThat(matched == 1 && others == exchanges.size() - 1)
                .overridingErrorMessage("Đúng ra chỉ một request có status %s, còn lại %s. Thực tế: %s.",
                        status, otherStatus, actual)
                .isTrue());
    }

    /** Kiểm tra header của response, ví dụ Content-Type phải là JSON. */
    @Step("kiểm tra header <name> chứa <text>")
    public void checkHeader(String name, String text) {
        forEachResponse((exchange, softly) ->
                softly.assertThat(exchange.response().header(name))
                        .overridingErrorMessage("%sĐúng ra header %s có \"%s\". Thực tế: %s.",
                                caseName(exchange), name, text,
                                exchange.response().header(name).isEmpty() ? "không có" : exchange.response().header(name))
                        .contains(text));
    }

    /**
     * Mỗi dòng của bảng là một điều kiện: field nào, kiểu gì, giá trị phải ra sao.
     * Fail vẫn chạy tiếp, để report cho thấy booking có bị lưu vào lịch phòng hay không.
     */
    @ContinueOnFailure
    @Step("kiểm tra body response đúng với các điều kiện trong bảng <table>")
    public void checkBody(Table table) {
        ScenarioState state = ScenarioState.current();
        forEachResponse((exchange, softly) -> {
            for (TableRow row : table.getTableRows()) {
                String path = row.getCell("path");
                String type = row.getCell("type");
                String expression = state.valueOf(row.getCell("expression"));
                JsonElement value = exchange.response().at(path);
                softly.assertThat(satisfies(value, type, expression))
                        .overridingErrorMessage("%s%s", caseName(exchange),
                                expectedAndActual(row.getCell("ghi chú"), path, type, expression, value))
                        .isTrue();
            }
        });
    }

    /** Khi Fail chỉ báo bị lộ thông tin gì, không in body vì có thể là thông tin của khách khác. */
    @Step("kiểm tra body response không chứa các chữ trong bảng <table>")
    public void checkBodyDoesNotContain(Table table) {
        forEachResponse((exchange, softly) -> {
            for (TableRow row : table.getTableRows()) {
                softly.assertThat(exchange.response().body().contains(row.getCell("chữ")))
                        .overridingErrorMessage("%sĐúng ra response không có %s. Thực tế có.",
                                caseName(exchange), row.getCell("ghi chú"))
                        .isFalse();
            }
        });
    }

    /** So với đúng thông tin scenario đã gửi, để biết response có làm lộ thông tin khách không. */
    @Step("kiểm tra body response không chứa tên, họ, email, số điện thoại của các booking vừa tạo")
    public void checkBodyDoesNotContainCreatedGuests() {
        List<Exchange> created = ScenarioState.current().created;
        forEachResponse((exchange, softly) -> {
            for (Exchange booking : created) {
                for (String field : List.of("firstname", "lastname", "email", "phone")) {
                    softly.assertThat(exchange.response().body().contains(textOf(booking.sent().get(field))))
                            .overridingErrorMessage("%sĐúng ra response không có %s của khách. Thực tế có.",
                                    caseName(exchange), field)
                            .isFalse();
                }
            }
        });
    }

    /** So cả response với response đã lưu, ví dụ thông tin phòng trước và sau. */
    @Step("kiểm tra toàn bộ body giống <variable>")
    public void checkSameBody(String variable) {
        ScenarioState state = ScenarioState.current();
        JsonElement expected = JsonParser.parseString(state.valueOf(variable));
        JsonElement actual = state.latestResponse().at("$");
        Checks.run(softly -> softly.assertThat(actual)
                .overridingErrorMessage("Đúng ra body giữ nguyên: %s%nThực tế: %s", expected, actual).isEqualTo(expected));
    }

    // ---------- Danh sách ----------

    /** Ví dụ danh sách phòng đã được đặt phải có phòng 1. Fail vẫn chạy tiếp, để scenario tra cứu nhiều lần có đủ kết quả. */
    @ContinueOnFailure
    @Step("kiểm tra danh sách <path> có item với <field> bằng <value>")
    public void checkListContains(String path, String field, String value) {
        String expected = ScenarioState.current().valueOf(value);
        List<String> actual = valuesInList(path, field);
        Checks.run(softly -> softly.assertThat(actual.contains(expected))
                .overridingErrorMessage("Đúng ra danh sách có %s %s. Thực tế: %s.", field, expected, listed(actual)).isTrue());
    }

    /** Ngược lại với bước trên: danh sách không được có giá trị này. */
    @Step("kiểm tra danh sách <path> không có item với <field> bằng <value>")
    public void checkListDoesNotContain(String path, String field, String value) {
        String unexpected = ScenarioState.current().valueOf(value);
        List<String> actual = valuesInList(path, field);
        Checks.run(softly -> softly.assertThat(actual.contains(unexpected))
                .overridingErrorMessage("Đúng ra danh sách không có %s %s. Thực tế: %s.", field, unexpected, listed(actual)).isFalse());
    }

    /** Đếm số lần xuất hiện, ví dụ phòng có hai booking vẫn chỉ được liệt kê một lần. */
    @Step("kiểm tra danh sách <path> có đúng <count> item với <field> bằng <value>")
    public void checkListContainsTimes(String path, int count, String field, String value) {
        String expected = ScenarioState.current().valueOf(value);
        List<String> actual = valuesInList(path, field);
        long times = actual.stream().filter(expected::equals).count();
        Checks.run(softly -> softly.assertThat(times)
                .overridingErrorMessage("Đúng ra %s %s có trong danh sách %s lần. Thực tế %s lần: %s.",
                        field, expected, count, times, listed(actual)).isEqualTo(count));
    }

    /** Khi Fail chỉ báo số item, không in nội dung vì có thể là thông tin của khách khác. */
    @Step("kiểm tra danh sách <path> trống")
    public void checkListIsEmpty(String path) {
        int size = items(path).size();
        Checks.run(softly -> softly.assertThat(size)
                .overridingErrorMessage("Đúng ra danh sách trống. Thực tế có %s item.", size).isZero());
    }

    /** Kiểm tra từng item, không chỉ item đầu tiên. */
    @Step("kiểm tra mọi item của danh sách <path> đúng với các điều kiện trong bảng <table>")
    public void checkEveryItem(String path, Table table) {
        List<JsonObject> items = items(path);
        Checks.run(softly -> {
            softly.assertThat(items).overridingErrorMessage("Đúng ra danh sách có item. Thực tế danh sách trống.").isNotEmpty();
            for (int i = 0; i < items.size(); i++) {
                for (TableRow row : table.getTableRows()) {
                    String fieldPath = row.getCell("path");
                    String type = row.getCell("type");
                    JsonElement value = JsonPath.find(items.get(i), fieldPath);
                    String expression = ScenarioState.current().valueOf(row.getCell("expression"));
                    softly.assertThat(satisfies(value, type, expression))
                            .overridingErrorMessage("Item thứ %s: %s", i + 1,
                                    expectedAndActual(row.getCell("ghi chú"), fieldPath, type, expression, value))
                            .isTrue();
                }
            }
        });
    }

    // ---------- So với thông tin đã gửi ----------

    /** Hệ thống trả về booking vừa tạo, thông tin phải giống lúc gửi đi. */
    @Step("kiểm tra <path> trong response giống thông tin đã gửi")
    public void checkMatchesSent(String path) {
        forEachResponse((exchange, softly) ->
                compareBooking(softly, caseName(exchange), exchange.sent(), exchange.response().at(path)));
    }

    /** Xem lại booking đã tạo, thông tin phải giống lúc tạo. */
    @Step("kiểm tra <path> trong response giống thông tin lúc tạo")
    public void checkMatchesCreated(String path) {
        ScenarioState state = ScenarioState.current();
        Checks.run(softly -> compareBooking(softly, "", state.lastCreated.sent(), state.latestResponse().at(path)));
    }

    /** Tìm booking vừa tạo trong danh sách rồi so từng thông tin. */
    @Step("kiểm tra danh sách <path> có đúng một item với <field> bằng <value>, giống thông tin lúc tạo")
    public void checkListItemMatchesCreated(String path, String field, String value) {
        ScenarioState state = ScenarioState.current();
        String expected = state.valueOf(value);
        List<JsonObject> found = items(path).stream()
                .filter(item -> textOf(item.get(field)).equals(expected))
                .toList();
        Checks.run(softly -> {
            checkFoundOnce(softly, field + " " + expected, found.size());
            if (found.size() == 1) {
                compareBooking(softly, "", state.lastCreated.sent(), found.get(0));
            }
        });
    }

    /** Danh sách có thể có booking của người khác, nên chỉ kiểm tra các booking do scenario này tạo. */
    @Step("kiểm tra danh sách <path> có đủ các booking vừa tạo, mỗi booking đúng một lần, giống thông tin lúc tạo")
    public void checkListHasAllCreated(String path) {
        List<Exchange> created = ScenarioState.current().created;
        if (created.isEmpty()) {
            throw new IllegalStateException("Scenario chưa tạo booking nào");
        }
        Checks.run(softly -> {
            for (Exchange exchange : created) {
                String bookingId = String.valueOf(exchange.response().bookingId());
                List<JsonObject> found = items(path).stream()
                        .filter(item -> textOf(item.get("bookingid")).equals(bookingId))
                        .toList();
                checkFoundOnce(softly, "booking " + bookingId, found.size());
                if (found.size() == 1) {
                    compareBooking(softly, "Booking " + bookingId + ": ", exchange.sent(), found.get(0));
                }
            }
        });
    }

    // ---------- Phần dùng chung ----------

    /** Một việc kiểm tra áp dụng cho một response. */
    private interface ResponseCheck {
        void run(Exchange exchange, SoftAssertions softly);
    }

    /** Kiểm tra mọi response của lần gửi gần nhất, rồi báo tất cả chỗ sai cùng lúc. */
    private static void forEachResponse(ResponseCheck check) {
        List<Exchange> latest = ScenarioState.current().latest;
        if (latest.isEmpty()) {
            throw new IllegalStateException("Chưa có step nào gửi request");
        }
        Checks.run(softly -> latest.forEach(exchange -> check.run(exchange, softly)));
    }

    /** Gửi nhiều lần thì câu báo lỗi bắt đầu bằng tên trường hợp, ví dụ "email để trống: ". */
    private static String caseName(Exchange exchange) {
        return exchange.name().equals(ScenarioState.SINGLE_REQUEST) ? "" : exchange.name() + ": ";
    }

    /** Câu báo lỗi cho một field, ví dụ "Đúng ra không có mã booking ($.bookingid). Thực tế: 8." */
    private static String expectedAndActual(String name, String path, String type, String expression, JsonElement value) {
        String expected = switch (expression) {
            case "not exist" -> "không có " + name + " (" + path + ")";
            case "not null", "not empty" -> "có " + name + " (" + path + "), kiểu " + type;
            default -> name + " (" + path + ") là " + expression;
        };
        return "Đúng ra " + expected + ". Thực tế: " + (value == null ? "không có" : value) + ".";
    }

    /** Booking phải có trong danh sách đúng một lần. */
    private static void checkFoundOnce(SoftAssertions softly, String name, int times) {
        softly.assertThat(times)
                .overridingErrorMessage("Đúng ra danh sách có %s đúng một lần. Thực tế %s lần.", name, times).isEqualTo(1);
    }

    /** Ghi danh sách vào câu báo lỗi. */
    private static String listed(List<String> values) {
        return values.isEmpty() ? "danh sách trống" : String.join(", ", values);
    }

    /** So phòng, tên, họ, đặt cọc, ngày nhận phòng, ngày trả phòng. */
    private static void compareBooking(SoftAssertions softly, String name, JsonObject sent, JsonElement actual) {
        // Email và số điện thoại không có trong response nên không so được.
        for (String field : List.of("roomid", "firstname", "lastname", "depositpaid", "bookingdates")) {
            JsonElement value = JsonPath.find(actual, "$." + field);
            softly.assertThat(value)
                    .overridingErrorMessage("%sĐúng ra %s là %s. Thực tế: %s.",
                            name, field, sent.get(field), value == null ? "không có" : value)
                    .isEqualTo(sent.get(field));
        }
    }

    /** Lấy danh sách trong response. Không có danh sách thì Fail ngay. */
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

    /** Lấy giá trị của một field ở mọi item, ví dụ mã của tất cả phòng. */
    private static List<String> valuesInList(String path, String field) {
        return items(path).stream().map(item -> textOf(item.get(field))).toList();
    }

    /** Đổi giá trị sang chữ để so sánh và in ra. */
    private static String textOf(JsonElement value) {
        return value == null || value.isJsonNull() ? "(không có)" : value.getAsString();
    }

    /** Kiểm tra một giá trị theo type và expression ghi trong bảng. */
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

    /** Giá trị có đúng kiểu dữ liệu ghi trong bảng không. */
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
