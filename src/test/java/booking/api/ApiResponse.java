package booking.api;

import com.google.gson.JsonElement;
import com.google.gson.JsonNull;
import com.google.gson.JsonParser;
import com.google.gson.JsonSyntaxException;

import java.net.http.HttpHeaders;

/** Kết quả của một lần gọi API: đã gọi gì, hệ thống trả status nào, header và body gì. */
public record ApiResponse(String request, int status, HttpHeaders headers, String body) {

    /** Giá trị của header, hoặc chuỗi rỗng nếu không có. */
    public String header(String name) {
        return headers.firstValue(name).orElse("");
    }

    /** Lấy giá trị theo path, ví dụ "$.booking.roomid". Trả về null nếu không có field đó. */
    public JsonElement at(String path) {
        return JsonPath.find(json(), path);
    }

    /** Mã booking hệ thống vừa cấp, hoặc null nếu không tạo booking. */
    public Integer bookingId() {
        JsonElement id = at("$.bookingid");
        return id == null || id.isJsonNull() ? null : id.getAsInt();
    }

    private JsonElement json() {
        try {
            return JsonParser.parseString(body);
        } catch (JsonSyntaxException e) {
            return JsonNull.INSTANCE;
        }
    }

    /** Dùng trong report. Response đăng nhập có token nên không in body. */
    @Override
    public String toString() {
        String content = request.contains("/auth/") ? "(không in vì có token)"
                : body.isBlank() ? "(không có nội dung)"
                : body.substring(0, Math.min(body.length(), 300));
        return request + " → HTTP " + status + " " + content;
    }
}
