package booking.support;

/** Cấu hình chạy test. Tài khoản admin chỉ đọc từ biến môi trường, không ghi trong code. */
public final class TestConfig {

    private TestConfig() {
    }

    public static String baseUrl() {
        String url = System.getenv("base_url");
        if (url == null || url.isBlank()) {
            throw new IllegalStateException("Thiếu base_url trong env/default/default.properties");
        }
        return url.trim();
    }

    public static String adminUsername() {
        return System.getenv("BOOKING_ADMIN_USERNAME");
    }

    public static String adminPassword() {
        return System.getenv("BOOKING_ADMIN_PASSWORD");
    }

    public static boolean hasAdminAccount() {
        return adminUsername() != null && !adminUsername().isBlank()
                && adminPassword() != null && !adminPassword().isBlank();
    }
}
