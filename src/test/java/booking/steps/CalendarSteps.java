package booking.steps;

import booking.support.RoomCalendar;
import booking.support.ScenarioState;
import booking.support.Stay;
import com.thoughtworks.gauge.Gauge;
import com.thoughtworks.gauge.Step;
import com.thoughtworks.gauge.Table;

import java.util.ArrayList;
import java.util.List;

import static org.assertj.core.api.Assertions.assertThat;

/** Các step so lịch phòng trước và sau khi tạo booking. */
public class CalendarSteps {

    @Step("lưu lịch trong response làm lịch cũ của phòng <room>")
    public void saveCalendar(String room) {
        ScenarioState state = ScenarioState.current();
        state.calendarBefore.put(room, RoomCalendar.parse(state.latestResponse()));
    }

    @Step("kiểm tra lịch trong response giống lịch cũ của phòng <room>")
    public void checkCalendarUnchanged(String room) {
        checkCalendarAdded(room, List.of());
    }

    @Step("kiểm tra lịch trong response bằng lịch cũ của phòng <room> cộng thêm các khoảng ngày <table>")
    public void checkCalendarAdded(String room, Table table) {
        ScenarioState state = ScenarioState.current();
        checkCalendarAdded(room, table.getTableRows().stream()
                .map(row -> state.dates.actual(row.getCell("checkin"), row.getCell("checkout")))
                .toList());
    }

    @Step("kiểm tra lịch vừa tra cứu có khoảng ngày <checkin> đến <checkout>")
    public void checkCalendarContains(String checkin, String checkout) {
        ScenarioState state = ScenarioState.current();
        assertThat(RoomCalendar.parse(state.latestResponse())).as("lịch phòng")
                .contains(state.dates.actual(checkin, checkout))
                .allSatisfy(stay -> {
                    assertThat(stay.checkin()).as("ngày nhận").matches("\\d{4}-\\d{2}-\\d{2}");
                    assertThat(stay.checkout()).as("ngày trả").matches("\\d{4}-\\d{2}-\\d{2}");
                });
    }

    /**
     * So lịch trước và sau.
     * Trang web dùng chung, người khác có thể đặt hoặc hủy phòng ở ngày khác đúng lúc test chạy.
     * Vì vậy chỉ những ngày scenario dùng mới phải khớp chính xác, ngày khác bị mất booking thì ghi vào report.
     */
    private static void checkCalendarAdded(String room, List<Stay> added) {
        ScenarioState state = ScenarioState.current();
        List<Stay> before = state.calendarBefore.get(room);
        assertThat(before).as("lịch cũ của phòng %s, cần step \"ghi lại lịch phòng\" trước đó", room).isNotNull();
        List<Stay> after = RoomCalendar.parse(state.latestResponse());
        before.stream().filter(stay -> !state.dates.isUsed(stay) && !after.contains(stay)).forEach(stay ->
                Gauge.writeMessage("Phòng " + room + " mất booking " + stay + ", có thể do người khác hủy"));

        List<Stay> expected = new ArrayList<>(added);
        before.stream().filter(state.dates::isUsed).forEach(expected::add);
        assertThat(after).filteredOn(state.dates::isUsed)
                .as("lịch phòng %s trong những ngày scenario dùng", room)
                .containsExactlyInAnyOrderElementsOf(expected);
    }
}
