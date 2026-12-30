# Xem booking thành công

Chỉ admin mới xem được booking của khách. Token là mã nhận được khi đăng nhập admin.
Thông tin được so gồm phòng, tên, họ, đặt cọc, ngày nhận, ngày trả. Hệ thống không trả về email và số điện thoại nên không so được hai thông tin này.

tags: get-booking-by-id

## Khi có token admin và booking tồn tại (TS054)

tags: TS054, admin

* đăng nhập admin
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công và lưu mã booking
* xem booking theo mã booking vừa nhận
* kiểm tra kết quả tra cứu thành công
* kiểm tra thông tin booking giống lúc tạo
* kiểm tra kết quả xem booking có đủ thông tin, đúng kiểu dữ liệu
