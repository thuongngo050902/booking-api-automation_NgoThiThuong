# Tra cứu danh sách phòng đã được đặt không thấy phòng nào

tags: api, get-booking-unavailable, success, R2

// Mọi phòng đều còn trống trong những ngày tra cứu.

## Khi chưa có ai đặt phòng trong những ngày đó

* tra cứu danh sách phòng đã được đặt từ "2029-05-10" đến "2029-05-13"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách không có phòng nào
