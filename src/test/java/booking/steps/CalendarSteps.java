package booking.steps;

import booking.support.RoomCalendar;
import booking.support.ScenarioState;
import booking.support.Stay;
import com.thoughtworks.gauge.Gauge;
import com.thoughtworks.gauge.SkipScenarioException;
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

    /**
     * Dùng cho ngày cố định, không dời được, ví dụ ngày đã qua.
     * Nếu đã có người đặt thì bỏ qua scenario, vì bị từ chối lúc đó là do trùng lịch, không phải do điều cần kiểm.
     */
    @Step("kiểm tra phòng <room> còn trống từ <checkin> đến <checkout>")
    public void requireRoomIsFree(String room, String checkin, String checkout) {
        ScenarioState state = ScenarioState.current();
        Stay stay = new Stay(checkin, checkout);
        if (state.calendarBefore.get(room).stream().anyMatch(stay::overlaps)) {
            throw new SkipScenarioException("Phòng " + room + " đã có người đặt trong những ngày " + stay);
        }
        state.dates.markUsed(stay);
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
                    assertThat(stay.checkin()).as("ngày nhận phòng").matches("\\d{4}-\\d{2}-\\d{2}");
                    assertThat(stay.checkout()).as("ngày trả phòng").matches("\\d{4}-\\d{2}-\\d{2}");
                });
    }

    @Step("kiểm tra số phần tử của danh sách <path> bằng số khoảng ngày trong lịch cũ của phòng <room>")
    public void checkSameSizeAsCalendar(String path, String room) {
        ScenarioState state = ScenarioState.current();
        assertThat(state.latestResponse().at(path).getAsJsonArray().size())
                .as("số booking của phòng %s", room).isEqualTo(state.calendarBefore.get(room).size());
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
