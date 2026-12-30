# Xem booking của phòng thất bại

tags: api, get-booking-by-room, fail

Muốn xem booking của khách thì phải có token, là mã nhận được khi đăng nhập admin.
Token đã đăng xuất thì không dùng được nữa.

## Khi không gửi token

* xem các booking của phòng "1", không gửi token
* kiểm tra status bằng "403"
* kiểm tra không lộ thông tin khách

## Khi token không hợp lệ

* đăng nhập admin
* đăng xuất admin
* xem các booking của phòng "1", gửi token sai
* kiểm tra status bằng "403"
* kiểm tra không lộ thông tin khách
* xem các booking của phòng "1", gửi token đã đăng xuất
* kiểm tra status bằng "403"
* kiểm tra không lộ thông tin khách
