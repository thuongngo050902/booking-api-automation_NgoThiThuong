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
 * Riêng step "nhiều lần, mỗi lần chỉ đổi một field" thì mỗi lần gửi dời tới một khoảng trống khác.
 */
public final class SampleDates {

    // Khoảng này chứa mọi ngày mẫu dùng trong các spec.
    private static final LocalDate FIRST_DAY = LocalDate.parse("2029-05-07");
    private static final LocalDate LAST_DAY = LocalDate.parse("2029-05-18");
    private static final Pattern SAMPLE_DATE = Pattern.compile("2029-05-\\d{2}");
    private static final int STEP_DAYS = 14;
    // Phòng không tồn tại nhưng có trong spec, và hệ thống vẫn cho đặt (BUG-02).
    private static final String MISSING_ROOM = "999999";
    private static final LocalDate LIMIT = LocalDate.parse("2099-12-31");

    private final List<Stay> usedDates = new ArrayList<>();
    private List<Stay> bookedStays;
    // Số ngày cộng vào ngày mẫu. Số âm nghĩa là chưa chọn được khoảng ngày nào.
    private int shiftDays = -STEP_DAYS;

    /** Chọn khoảng ngày còn trống tiếp theo. */
    public void moveToNextFreeDates() {
        if (bookedStays == null) {
            bookedStays = new ArrayList<>();
            RoomCalendar.roomIds().forEach(room -> bookedStays.addAll(RoomCalendar.read(room)));
            bookedStays.addAll(RoomCalendar.read(MISSING_ROOM));
        }
        Stay candidate;
        do {
            shiftDays += STEP_DAYS;
            if (LAST_DAY.plusDays(shiftDays).isAfter(LIMIT)) {
                throw new IllegalStateException("Không còn khoảng ngày nào trống tới " + LIMIT);
            }
            candidate = new Stay(FIRST_DAY.plusDays(shiftDays).toString(), LAST_DAY.plusDays(shiftDays).toString());
        } while (bookedStays.stream().anyMatch(candidate::overlaps));
        usedDates.add(candidate);
        if (shiftDays > 0) {
            Gauge.writeMessage("Các request bên dưới dùng ngày thật: ngày mẫu cộng thêm " + shiftDays
                    + " ngày, ví dụ 2029-05-10 thành " + actual("2029-05-10"));
        }
    }

    /** Đổi ngày mẫu trong spec sang ngày thật dùng khi chạy. */
    public String actual(String sampleDate) {
        LocalDate day = LocalDate.parse(sampleDate);
        if (day.isBefore(FIRST_DAY) || day.isAfter(LAST_DAY)) {
            throw new IllegalArgumentException("Ngày mẫu " + sampleDate + " phải từ " + FIRST_DAY + " đến " + LAST_DAY);
        }
        if (shiftDays < 0) {
            moveToNextFreeDates();
        }
        return day.plusDays(shiftDays).toString();
    }

    /** Đổi mọi ngày mẫu trong một đoạn chữ, dùng cho path và body trước khi gửi. */
    public String replaceIn(String text) {
        return SAMPLE_DATE.matcher(text).replaceAll(match -> actual(match.group()));
    }

    /** Ghi nhận thêm một khoảng ngày mà scenario dùng, để bước so lịch phòng kiểm tra cả khoảng này. */
    public void markUsed(Stay stay) {
        usedDates.add(stay);
    }

    /**
     * Khoảng ngày này có nằm trong phần lịch mà scenario đang dùng không.
     * Scenario chưa dùng khoảng ngày nào, ví dụ body trống, thì tính là dùng cả lịch, để bước so lịch vẫn kiểm tra được.
     */
    public boolean isUsed(Stay stay) {
        return usedDates.isEmpty() || usedDates.stream().anyMatch(stay::overlaps);
    }

    /** Đổi cả ngày nhận phòng và ngày trả phòng sang ngày thật. */
    public Stay actual(String sampleCheckin, String sampleCheckout) {
        return new Stay(actual(sampleCheckin), actual(sampleCheckout));
    }
}
