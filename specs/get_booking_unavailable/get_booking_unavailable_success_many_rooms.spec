# Tra cứu danh sách phòng đã được đặt thấy đủ các phòng

tags: api, get-booking-unavailable, success, R2

// Phòng 1 có 2 booking, phòng 2 có 1 booking, phòng 3 còn trống.
// Phòng có nhiều booking cũng chỉ xuất hiện một lần trong danh sách.

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-13"
* phòng "1" đã có booking từ "2029-05-14" đến "2029-05-17"
* phòng "2" đã có booking từ "2029-05-11" đến "2029-05-14"

## Khi có nhiều phòng được đặt trong những ngày đó

* tra cứu danh sách phòng đã được đặt từ "2029-05-10" đến "2029-05-18"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có phòng "1" đúng một lần
* kiểm tra danh sách có phòng "2" đúng một lần
* kiểm tra danh sách không có phòng "3"
