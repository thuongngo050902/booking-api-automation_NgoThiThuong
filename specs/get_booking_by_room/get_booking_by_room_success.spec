# Xem booking của phòng thành công

tags: api, get-booking-by-room, success, R4

Muốn xem booking của khách thì phải có token, là mã nhận được khi đăng nhập admin.
Danh sách phải có đủ booking của phòng, không lẫn phòng khác.

## Khi có token admin và phòng đã có người đặt

* đăng nhập admin
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công và lưu mã booking
* ghi lại lịch phòng "1"
* xem các booking của phòng "1"
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách có đúng một booking mang mã vừa nhận, thông tin giống lúc tạo
* kiểm tra mọi booking trong danh sách đều của phòng "1", đủ thông tin, đúng kiểu dữ liệu
* kiểm tra số booking trong danh sách bằng số khoảng ngày trong lịch phòng "1"
