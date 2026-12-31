package booking.api;

import com.google.gson.JsonElement;
import com.google.gson.JsonNull;
import com.google.gson.JsonParser;
import com.google.gson.JsonSyntaxException;

import java.net.http.HttpHeaders;

/** Kết quả của một lần gọi API: đã gọi gì, hệ thống trả status nào, header và body gì. */
public record ApiResponse(String request, int status, HttpHeaders headers, String body) {

    /** Giá trị của header, hoặc để trống nếu không có. */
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

    /** Đọc body thành JSON. Body không phải JSON thì coi như không có field nào, không làm dừng test. */
    private JsonElement json() {
        try {
            return JsonParser.parseString(body);
        } catch (JsonSyntaxException e) {
            return JsonNull.INSTANCE;
        }
    }

    /** Dùng trong report. Không in body có token, hoặc có thông tin booking của khách khác. */
    @Override
    public String toString() {
        return request + " " + result();
    }

    /** Chỉ phần trả về: status và body đã che. Dùng khi request đã được ghi vào report trước đó. */
    public String result() {
        return "→ HTTP " + status + " " + printableBody();
    }

    /** Phần body được phép in: tối đa 1000 ký tự, che nội dung nhạy cảm. */
    private String printableBody() {
        if (request.contains("/auth/")) {
            return "(không in vì có token)";
        }
        if (status == 200 && hasGuestInfo()) {
            return "(không in: API này trả về thông tin khách)";
        }
        if (body.isBlank()) {
            return "(không có body)";
        }
        return body.length() <= 1000 ? body : body.substring(0, 1000) + "… (đã cắt bớt)";
    }

    /** API xem booking trả thông tin khách. Hai API tra cứu lịch thì không. */
    private boolean hasGuestInfo() {
        return request.startsWith("GET /api/booking/")
                && !request.startsWith("GET /api/booking/summary")
                && !request.startsWith("GET /api/booking/unavailable");
    }
}
