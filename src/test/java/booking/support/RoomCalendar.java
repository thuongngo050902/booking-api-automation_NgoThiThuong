package booking.support;

import booking.api.ApiClient;
import booking.api.ApiResponse;
import booking.api.JsonPath;
import com.google.gson.JsonElement;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;

/** Đọc lịch đặt của một phòng. */
public final class RoomCalendar {

    private RoomCalendar() {
    }

    /** Mã của mọi phòng đang có trên trang web. */
    public static List<String> roomIds() {
        ApiResponse response = ApiClient.send("GET", "/api/room/", Map.of(), null);
        JsonElement rooms = response.at("$.rooms");
        if (response.status() != 200 || rooms == null || !rooms.isJsonArray()) {
            throw new IllegalStateException("Không đọc được danh sách phòng: " + response);
        }
        List<String> ids = new ArrayList<>();
        rooms.getAsJsonArray().forEach(room -> ids.add(room.getAsJsonObject().get("roomid").getAsString()));
        return ids;
    }

    /** Gọi API lấy lịch, dùng để tìm ngày còn trống trước khi chạy scenario. */
    public static List<Stay> read(String roomId) {
        return parse(ApiClient.send("GET", "/api/booking/summary?roomid=" + roomId, Map.of(), null));
    }

    /** Lấy các khoảng ngày trong response của API lịch phòng. */
    public static List<Stay> parse(ApiResponse summary) {
        JsonElement bookings = summary.at("$.bookings");
        if (summary.status() != 200 || bookings == null || !bookings.isJsonArray()) {
            throw new IllegalStateException("Không đọc được lịch phòng: " + summary);
        }
        List<Stay> stays = new ArrayList<>();
        for (JsonElement booking : bookings.getAsJsonArray()) {
            // API lịch phòng viết bookingDates với chữ D hoa, khác API tạo booking.
            JsonElement checkin = JsonPath.find(booking, "$.bookingDates.checkin");
            JsonElement checkout = JsonPath.find(booking, "$.bookingDates.checkout");
            if (checkin == null || checkin.isJsonNull() || checkout == null || checkout.isJsonNull()) {
                throw new IllegalStateException("Lịch phòng có booking thiếu ngày: " + summary);
            }
            stays.add(new Stay(checkin.getAsString(), checkout.getAsString()));
        }
        return stays;
    }
}
