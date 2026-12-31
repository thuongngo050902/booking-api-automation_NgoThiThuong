# Tạo booking thất bại (phòng không tồn tại)

tags: api, create-booking, room, fail, R2, R4

// Phòng 999999 không có trong hệ thống nên không đặt được.
// Status 404: không tìm thấy phòng.
// Bị từ chối thì lịch của phòng này không được có thêm ngày nào.

* ghi lại lịch phòng "999999"

## Khi phòng không tồn tại

// BUG-02: đặt được phòng không tồn tại.

* tạo booking cho phòng "999999" từ "2029-05-10" đến "2029-05-13"
* kiểm tra bị từ chối với status "404", không nhận được mã booking
* kiểm tra lịch phòng "999999" giữ nguyên
