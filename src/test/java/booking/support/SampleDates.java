package booking.support;

import com.thoughtworks.gauge.Gauge;

import java.time.LocalDate;
import java.util.ArrayList;
import java.util.List;
import java.util.regex.Pattern;

/**
 * Ngày ghi trong spec là ngày mẫu (tháng 05/2029).
 * Trang web dùng chung nên ngày mẫu có thể đã có người đặt. Khi đó mọi ngày trong scenario
 * được dời đi cùng một số ngày, nên độ dài và cách trùng lịch vẫn giữ nguyên.
 * Riêng step gửi nhiều lần thì mỗi lần dời tới một khoảng trống khác.
 */
public final class SampleDates {

    // Khoảng này chứa mọi ngày mẫu dùng trong các spec, chừa thêm một ngày ở mỗi đầu.
    private static final LocalDate FIRST_DAY = LocalDate.parse("2029-05-07");
    private static final LocalDate LAST_DAY = LocalDate.parse("2029-05-18");
    private static final Pattern SAMPLE_DATE = Pattern.compile("2029-05-\\d{2}");
    private static final int STEP_DAYS = 14;
    private static final List<String> ROOMS_IN_SPECS = List.of("1", "2", "3", "999999");

    private final List<Stay> usedDates = new ArrayList<>();
    private List<Stay> bookedStays;
    private int shiftDays = -STEP_DAYS;

    /** Chọn khoảng ngày còn trống tiếp theo. */
    public void moveToNextFreeDates() {
        if (bookedStays == null) {
            bookedStays = new ArrayList<>();
            ROOMS_IN_SPECS.forEach(room -> bookedStays.addAll(RoomCalendar.read(room)));
        }
        Stay candidate;
        do {
            shiftDays += STEP_DAYS;
            candidate = new Stay(FIRST_DAY.plusDays(shiftDays).toString(), LAST_DAY.plusDays(shiftDays).toString());
        } while (bookedStays.stream().anyMatch(candidate::overlaps));
        usedDates.add(candidate);
        if (shiftDays > 0) {
            Gauge.writeMessage("Ngày thật khi chạy: ngày mẫu cộng thêm " + shiftDays
                    + " ngày, ví dụ 2029-05-10 thành " + actual("2029-05-10"));
        }
    }

    /** Đổi ngày mẫu trong spec sang ngày thật dùng khi chạy. */
    public String actual(String sampleDate) {
        if (shiftDays < 0) {
            moveToNextFreeDates();
        }
        return LocalDate.parse(sampleDate).plusDays(shiftDays).toString();
    }

    /** Đổi mọi ngày mẫu trong một đoạn chữ, dùng cho đường dẫn và body trước khi gửi. */
    public String replaceIn(String text) {
        return SAMPLE_DATE.matcher(text).replaceAll(match -> actual(match.group()));
    }

    /** Ghi nhận thêm một khoảng ngày mà scenario dùng, để bước so lịch phòng kiểm cả khoảng này. */
    public void markUsed(Stay stay) {
        usedDates.add(stay);
    }

    /**
     * Khoảng ngày này có nằm trong phần lịch mà scenario đang dùng không.
     * Scenario không gửi ngày nào, ví dụ body trống, thì tính là dùng cả lịch, để bước so lịch vẫn kiểm được.
     */
    public boolean isUsed(Stay stay) {
        return usedDates.isEmpty() || usedDates.stream().anyMatch(stay::overlaps);
    }

    public Stay actual(String sampleCheckin, String sampleCheckout) {
        return new Stay(actual(sampleCheckin), actual(sampleCheckout));
    }
}
