package booking.steps;

import booking.support.Checks;
import booking.support.RoomCalendar;
import booking.support.ScenarioState;
import booking.support.Stay;
import com.thoughtworks.gauge.Gauge;
import com.thoughtworks.gauge.SkipScenarioException;
import com.thoughtworks.gauge.Step;
import com.thoughtworks.gauge.Table;

import java.time.LocalDate;
import java.util.ArrayList;
import java.util.List;
import java.util.stream.Collectors;

/** Các step so lịch phòng trước và sau khi tạo booking. */
public class CalendarSteps {

    /** Nhớ lịch trước khi đặt, để so với lịch sau khi đặt. */
    @Step("lưu lịch trong response làm lịch cũ của phòng <room>")
    public void saveCalendar(String room) {
        ScenarioState state = ScenarioState.current();
        state.calendarBefore.put(room, RoomCalendar.parse(state.latestResponse()));
    }

    /**
     * Dùng cho ngày cố định, không dời được, ví dụ ngày đã qua.
     * Nếu đã có người đặt thì bỏ qua scenario, vì bị từ chối lúc đó là do trùng lịch, không phải do điều cần kiểm tra.
     * Xét thêm một ngày sau ngày trả phòng, vì BUG-04 cũng từ chối khi khách khác nhận phòng đúng ngày đó.
     */
    @Step("bỏ qua scenario nếu phòng <room> đã có người đặt từ <checkin> đến <checkout>")
    public void skipIfRoomIsBooked(String room, String checkin, String checkout) {
        ScenarioState state = ScenarioState.current();
        Stay stay = new Stay(checkin, checkout);
        Stay withNextDay = new Stay(checkin, LocalDate.parse(checkout).plusDays(1).toString());
        if (calendarBefore(room).stream().anyMatch(withNextDay::overlaps)) {
            throw new SkipScenarioException("Phòng " + room + " đã có người đặt trong những ngày " + withNextDay);
        }
        state.dates.markUsed(stay);
    }

    /** Dùng sau khi đặt phòng bị từ chối: lịch không được có thêm booking nào. */
    @Step("kiểm tra lịch trong response giống lịch cũ của phòng <room>")
    public void checkCalendarUnchanged(String room) {
        checkCalendarAdded(room, List.of());
    }

    /** Dùng sau khi đặt phòng thành công: lịch chỉ được thêm đúng những ngày vừa đặt. */
    @Step("kiểm tra lịch trong response bằng lịch cũ của phòng <room> cộng thêm các khoảng ngày <table>")
    public void checkCalendarAdded(String room, Table table) {
        ScenarioState state = ScenarioState.current();
        checkCalendarAdded(room, table.getTableRows().stream()
                .map(row -> state.dates.actual(row.getCell("checkin"), row.getCell("checkout")))
                .toList());
    }

    /** Lịch phải có khoảng ngày này, và mọi ngày đều đúng dạng YYYY-MM-DD. */
    @Step("kiểm tra lịch vừa tra cứu có khoảng ngày <checkin> đến <checkout>")
    public void checkCalendarContains(String checkin, String checkout) {
        ScenarioState state = ScenarioState.current();
        Stay expected = state.dates.actual(checkin, checkout);
        List<Stay> calendar = RoomCalendar.parse(state.latestResponse());
        Checks.run(softly -> {
            softly.assertThat(calendar.contains(expected))
                    .overridingErrorMessage("Đúng ra lịch phòng có %s. Thực tế: %s.", expected, listed(calendar)).isTrue();
            for (Stay stay : calendar) {
                softly.assertThat(stay.checkin() + " " + stay.checkout())
                        .overridingErrorMessage("Đúng ra ngày trong lịch có dạng YYYY-MM-DD. Thực tế: %s.", stay)
                        .matches("\\d{4}-\\d{2}-\\d{2} \\d{4}-\\d{2}-\\d{2}");
            }
        });
    }

    /** Số booking xem được phải bằng số booking có trong lịch của phòng. */
    @Step("kiểm tra số item của danh sách <path> bằng số khoảng ngày trong lịch cũ của phòng <room>")
    public void checkSameSizeAsCalendar(String path, String room) {
        ScenarioState state = ScenarioState.current();
        int expected = calendarBefore(room).size();
        int actual = state.latestResponse().at(path).getAsJsonArray().size();
        Checks.run(softly -> softly.assertThat(actual)
                .overridingErrorMessage("Đúng ra phòng %s có %s booking như trong lịch. Thực tế: %s.", room, expected, actual)
                .isEqualTo(expected));
    }

    /**
     * So lịch trước và sau.
     * Trang web dùng chung, người khác có thể đặt, hủy phòng, hoặc trang tự xóa dữ liệu đúng lúc test chạy.
     * Vì vậy chỉ những ngày scenario dùng mới phải khớp chính xác, ngày khác bị mất booking thì ghi vào report.
     */
    private static void checkCalendarAdded(String room, List<Stay> added) {
        ScenarioState state = ScenarioState.current();
        List<Stay> before = calendarBefore(room);
        List<Stay> after = RoomCalendar.parse(state.latestResponse());
        before.stream().filter(stay -> !state.dates.isUsed(stay) && !after.contains(stay)).forEach(stay ->
                Gauge.writeMessage("Phòng " + room + " mất booking " + stay + ", có thể do trang được xóa dữ liệu hoặc người khác hủy"));

        List<Stay> expected = new ArrayList<>(added);
        before.stream().filter(state.dates::isUsed).forEach(expected::add);
        List<Stay> actual = after.stream().filter(state.dates::isUsed).toList();
        Checks.run(softly -> softly.assertThat(actual)
                .overridingErrorMessage("Lịch phòng %s, chỉ xét những ngày scenario dùng, không dùng ngày nào thì xét cả lịch.%nĐúng ra: %s.%nThực tế: %s.",
                        room, listed(expected), listed(actual))
                .containsExactlyInAnyOrderElementsOf(expected));
    }

    /** Lấy lịch đã ghi lại ở đầu scenario. Spec quên bước đó thì báo rõ. */
    private static List<Stay> calendarBefore(String room) {
        List<Stay> before = ScenarioState.current().calendarBefore.get(room);
        if (before == null) {
            throw new IllegalStateException("Chưa có step \"ghi lại lịch phòng\" cho phòng " + room);
        }
        return before;
    }

    /** Ghi các khoảng ngày vào câu báo lỗi. */
    private static String listed(List<Stay> stays) {
        return stays.isEmpty() ? "không có ngày nào được đặt"
                : stays.stream().map(Stay::toString).collect(Collectors.joining("; "));
    }
}
