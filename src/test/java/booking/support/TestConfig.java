package booking.support;

/** Cấu hình chạy test. Tài khoản admin chỉ đọc từ environment variable, không ghi trong code. */
public final class TestConfig {

    private TestConfig() {
    }

    /** URL của hệ thống, ghi trong env/default/default.properties. */
    public static String baseUrl() {
        String url = System.getenv("base_url");
        if (url == null || url.isBlank()) {
            throw new IllegalStateException("Thiếu base_url trong env/default/default.properties");
        }
        return url.trim();
    }

    /** Tên đăng nhập admin, null nếu chưa khai báo. */
    public static String adminUsername() {
        return System.getenv("BOOKING_ADMIN_USERNAME");
    }

    /** Mật khẩu admin, null nếu chưa khai báo. */
    public static String adminPassword() {
        return System.getenv("BOOKING_ADMIN_PASSWORD");
    }

    /** Đã khai báo đủ tên đăng nhập và mật khẩu chưa. */
    public static boolean hasAdminAccount() {
        return adminUsername() != null && !adminUsername().isBlank()
                && adminPassword() != null && !adminPassword().isBlank();
    }
}
