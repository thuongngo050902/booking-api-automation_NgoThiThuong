# Tạo booking thất bại và không lưu booking nào

tags: integration, fail, R2, R4

// Hệ thống có phòng 1, 2, 3 và không có phòng 999999.
// Đặt phòng 999999 phải bị từ chối, lịch của mọi phòng không đổi.
// Mã lỗi khi tra cứu phòng 999999 đã kiểm tra ở get_room_failed.spec, ở đây không kiểm tra lại.

* ghi lại lịch phòng "1"
* ghi lại lịch phòng "2"
* ghi lại lịch phòng "3"
* ghi lại lịch phòng "999999"

## Khi phòng không tồn tại

// BUG-02: đặt được phòng không tồn tại.

* tra cứu phòng "999999"
* kiểm tra không có thông tin phòng
* tạo booking cho phòng "999999" từ "2029-05-10" đến "2029-05-13"
* kiểm tra bị từ chối với status "404", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
* kiểm tra lịch phòng "2" giữ nguyên
* kiểm tra lịch phòng "3" giữ nguyên
* kiểm tra lịch phòng "999999" giữ nguyên
