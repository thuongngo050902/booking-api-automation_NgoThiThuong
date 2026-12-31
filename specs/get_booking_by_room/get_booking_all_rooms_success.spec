# Xem booking của tất cả phòng thành công

tags: api, get-booking-by-room, success, R4

// Không gửi mã phòng thì nhận được booking của mọi phòng.

* đăng nhập admin
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* tạo booking cho phòng "2" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi

## Khi có token admin và không gửi mã phòng

* xem booking của tất cả phòng
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có đủ các booking vừa tạo, thông tin giống lúc tạo
