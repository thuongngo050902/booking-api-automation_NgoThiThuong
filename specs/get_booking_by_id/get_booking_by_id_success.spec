# Xem booking thành công

tags: api, get-booking-by-id, success

Muốn xem booking của khách thì phải có token, là mã nhận được khi đăng nhập admin.
Hệ thống không trả về email và số điện thoại, nên hai thông tin này không so được.

## Khi có token admin và booking tồn tại

* đăng nhập admin
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công và lưu mã booking
* xem booking theo mã booking vừa nhận
* kiểm tra kết quả tra cứu thành công
* kiểm tra thông tin booking giống lúc tạo
* kiểm tra kết quả xem booking có đủ thông tin, đúng kiểu dữ liệu
