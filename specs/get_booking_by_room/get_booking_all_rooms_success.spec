# Xem booking của tất cả phòng thành công

tags: api, get-booking-by-room, success, R4

Muốn xem booking của khách thì phải có token, là mã nhận được khi đăng nhập admin.
Không gửi mã phòng thì hệ thống trả về booking của mọi phòng.

## Khi có token admin và không gửi mã phòng

* đăng nhập admin
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công
* tạo booking cho phòng "2" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công
* xem booking của tất cả phòng
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách có đủ các booking vừa tạo, thông tin giống lúc tạo
