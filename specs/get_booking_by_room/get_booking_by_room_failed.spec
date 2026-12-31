# Xem booking của phòng thất bại

tags: api, get-booking-by-room, fail

// Muốn xem booking của khách thì phải có token, là mã nhận được khi đăng nhập admin.
// Token đã đăng xuất thì không dùng được nữa.
// Status 403: không có quyền xem. Status 400: mã phòng gửi lên không hợp lệ.

## Khi không gửi token

* xem các booking của phòng "1", không gửi token
* kiểm tra status bằng "403"
* kiểm tra không lộ thông tin khách

## Khi mã phòng không phải là số

// BUG-09: mã phòng "abc" bị lỗi 500.
// Mã phòng ở đây gửi kèm để lọc (?roomid=abc), nên mã sai là thông tin gửi lên sai.

* đăng nhập admin
* xem các booking của phòng "abc"
* kiểm tra status bằng "400"
* kiểm tra có thông báo lỗi
* kiểm tra không lộ thông tin khách

## Khi token không hợp lệ

// Thử hai loại: token sai, và token của lần đăng nhập đã đăng xuất.

* đăng nhập admin
* đăng xuất admin
* xem các booking của phòng "1", gửi token sai
* kiểm tra status bằng "403"
* kiểm tra không lộ thông tin khách
* xem các booking của phòng "1", gửi token đã đăng xuất
* kiểm tra status bằng "403"
* kiểm tra không lộ thông tin khách
