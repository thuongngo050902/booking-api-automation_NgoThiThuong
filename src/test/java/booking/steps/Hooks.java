package booking.steps;

import booking.api.ApiResponse;
import booking.support.AdminSession;
import booking.support.ScenarioState;
import booking.support.TestConfig;
import com.thoughtworks.gauge.AfterScenario;
import com.thoughtworks.gauge.BeforeSuite;
import com.thoughtworks.gauge.Gauge;

import java.util.List;

/** Những việc Gauge tự chạy, không có trong spec. */
public class Hooks {

    /** Gõ sai tài khoản admin thì báo ngay từ đầu, không đợi chạy xong cả bộ. */
    @BeforeSuite
    public void checkAdminAccount() {
        if (TestConfig.hasAdminAccount() && AdminSession.isAccountRejected()) {
            throw new IllegalStateException("Sai tài khoản admin, hãy chạy lại và gõ đúng tài khoản");
        }
    }

    /** Sau mỗi scenario, kể cả khi Fail: xóa các booking do chính scenario đó tạo. */
    @AfterScenario
    public void deleteCreatedBookings() {
        List<Integer> bookingIds = ScenarioState.current().created.stream()
                .map(exchange -> exchange.response().bookingId())
                .toList();
        if (bookingIds.isEmpty()) {
            return;
        }
        if (!TestConfig.hasAdminAccount()) {
            Gauge.writeMessage("Chưa khai báo tài khoản admin nên chưa xóa booking " + bookingIds);
            return;
        }
        bookingIds.forEach(Hooks::deleteBooking);
    }

    /** Xóa không được thì ghi vào report, không làm Fail scenario vì đây không phải phần cần kiểm tra. */
    private static void deleteBooking(int bookingId) {
        try {
            ApiResponse response = AdminSession.deleteBooking(bookingId);
            if (response.status() < 200 || response.status() > 299) {
                Gauge.writeMessage("Không xóa được booking " + bookingId + ": HTTP " + response.status());
            }
        } catch (IllegalStateException e) {
            Gauge.writeMessage("Không xóa được booking " + bookingId + ": " + e.getMessage());
        }
    }
}
