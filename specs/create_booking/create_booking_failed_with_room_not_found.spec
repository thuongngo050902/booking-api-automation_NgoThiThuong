# Tạo booking thất bại

tags: api, create-booking, room, fail, R2, R4

// Status 404: không tìm thấy phòng.

* ghi lại lịch phòng "999999"

## Khi phòng không tồn tại

* tạo booking cho phòng "999999" từ "2029-05-10" đến "2029-05-13"
* kiểm tra bị từ chối với status "404", không nhận được mã booking
* kiểm tra lịch phòng "999999" giữ nguyên
