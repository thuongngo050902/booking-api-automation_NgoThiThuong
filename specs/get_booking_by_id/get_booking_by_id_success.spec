# Xem booking thành công

tags: api, get-booking-by-id, success, R4

// Muốn xem booking của khách thì phải có token, là mã nhận được khi đăng nhập admin.
// Thông tin booking gồm mã booking, mã phòng, tên, họ, đặt cọc, ngày nhận phòng, ngày trả phòng.
// Hệ thống không trả về email và số điện thoại, nên hai thông tin này không so được.

* đăng nhập admin
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* lưu mã booking vừa nhận

## Khi có token admin và booking tồn tại

* xem booking theo mã booking vừa nhận
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra thông tin booking giống lúc tạo
* kiểm tra kết quả xem booking có đủ thông tin, đúng kiểu dữ liệu
