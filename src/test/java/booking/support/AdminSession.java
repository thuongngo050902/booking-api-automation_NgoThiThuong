package booking.support;

import booking.api.ApiClient;
import booking.api.ApiResponse;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;

import java.util.Map;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Đăng nhập admin để dọn booking sau khi chạy. Request của scenario thì nằm trong concept. */
public final class AdminSession {

    private static final Pattern TOKEN = Pattern.compile("token=([^;]+)");
    private static String token;

    private AdminSession() {
    }

    /** Hệ thống có từ chối tài khoản này không. Lỗi tạm thời như 500 thì chưa kết luận là sai tài khoản. */
    public static boolean isAccountRejected() {
        return isDenied(sendLogin());
    }

    /** Đăng nhập và nhớ token để dùng cho các lần xóa sau. */
    private static void logIn() {
        token = tokenFrom(sendLogin());
    }

    /** Gửi request đăng nhập với tài khoản lấy từ environment variable. */
    private static ApiResponse sendLogin() {
        JsonObject account = new JsonObject();
        account.addProperty("username", TestConfig.adminUsername());
        account.addProperty("password", TestConfig.adminPassword());
        return ApiClient.send("POST", "/api/auth/login",
                Map.of("Content-Type", "application/json"), account.toString());
    }

    /** Xóa một booking. Token hết hạn thì đăng nhập lại rồi thử thêm một lần. */
    public static ApiResponse deleteBooking(int bookingId) {
        if (token == null) {
            logIn();
        }
        ApiResponse response = sendDelete(bookingId);
        if (isDenied(response)) {
            logIn();
            response = sendDelete(bookingId);
        }
        return response;
    }

    /** Lấy token trong response đăng nhập. Thông báo lỗi không in nội dung response. */
    public static String tokenFrom(ApiResponse login) {
        Matcher inHeader = TOKEN.matcher(login.header("Set-Cookie"));
        JsonElement inBody = login.at("$.token");
        if (login.status() == 200 && inHeader.find()) {
            return inHeader.group(1);
        }
        if (login.status() == 200 && inBody != null && !inBody.isJsonNull()) {
            return inBody.getAsString();
        }
        throw new IllegalStateException("Đăng nhập admin không thành công. HTTP " + login.status());
    }

    /** 401, 403: hệ thống không cho phép. */
    private static boolean isDenied(ApiResponse response) {
        return response.status() == 401 || response.status() == 403;
    }

    /** Gửi request xóa kèm token. */
    private static ApiResponse sendDelete(int bookingId) {
        return ApiClient.send("DELETE", "/api/booking/" + bookingId, Map.of("Cookie", "token=" + token), null);
    }
}
