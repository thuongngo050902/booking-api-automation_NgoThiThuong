package booking.api;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;

/** Đọc và ghi JSON theo path dạng "$.bookingdates.checkin". Dấu "$" là toàn bộ body. */
public final class JsonPath {

    private JsonPath() {
    }

    /** Trả về null nếu path không có trong JSON. */
    public static JsonElement find(JsonElement root, String path) {
        JsonElement current = root;
        for (String field : fields(path)) {
            if (current == null || !current.isJsonObject()) {
                return null;
            }
            current = current.getAsJsonObject().get(field);
        }
        return current;
    }

    /** Ghi giá trị vào path, tự tạo object ở giữa nếu chưa có. */
    public static void set(JsonObject root, String path, JsonElement value) {
        parent(root, path).add(lastField(path), value);
    }

    /** Bỏ một field khỏi JSON, dùng cho scenario không gửi field đó. */
    public static void remove(JsonObject root, String path) {
        parent(root, path).remove(lastField(path));
    }

    /** Tìm object chứa field cuối, ví dụ bookingdates với path $.bookingdates.checkin. */
    private static JsonObject parent(JsonObject root, String path) {
        String[] fields = fields(path);
        JsonObject current = root;
        for (int i = 0; i < fields.length - 1; i++) {
            if (!current.has(fields[i])) {
                current.add(fields[i], new JsonObject());
            }
            current = current.getAsJsonObject(fields[i]);
        }
        return current;
    }

    /** Tên field cuối trong path, ví dụ checkin. */
    private static String lastField(String path) {
        return path.substring(path.lastIndexOf('.') + 1);
    }

    /** Tách path thành từng field, ví dụ $.bookingdates.checkin thành bookingdates và checkin. */
    private static String[] fields(String path) {
        return path.equals("$") ? new String[0] : path.substring("$.".length()).split("\\.");
    }
}
