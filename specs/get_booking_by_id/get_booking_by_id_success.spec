# Xem booking thành công

tags: api, get-booking-by-id, success, R4

// Email và số điện thoại không so được, vì hệ thống không trả về.

* đăng nhập admin
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* lưu mã booking vừa nhận

## Khi có token admin và booking tồn tại

* xem booking theo mã booking vừa nhận
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra thông tin booking giống lúc tạo
* kiểm tra kết quả xem booking có đủ thông tin, đúng kiểu dữ liệu
