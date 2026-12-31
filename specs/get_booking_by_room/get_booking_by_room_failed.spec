# Xem booking của phòng thất bại

tags: api, get-booking-by-room, fail

// Status 400: mã phòng sai. Status 403: không có quyền xem.

## Khi không gửi token

* xem các booking của phòng "1", không gửi token
* kiểm tra status bằng "403"
* kiểm tra không lộ thông tin khách

## Khi mã phòng không phải là số

// Mã phòng ở đây gửi kèm để lọc, dạng ?roomid=abc, nên mong đợi 400, không phải 404.

* đăng nhập admin
* xem các booking của phòng "abc"
* kiểm tra status bằng "400"
* kiểm tra có thông báo lỗi
* kiểm tra không lộ thông tin khách

## Khi token không hợp lệ

// Thử hai loại: token sai và token đã đăng xuất.

* đăng nhập admin
* đăng xuất admin
* xem các booking của phòng "1", gửi token sai
* kiểm tra status bằng "403"
* kiểm tra không lộ thông tin khách
* xem các booking của phòng "1", gửi token đã đăng xuất
* kiểm tra status bằng "403"
* kiểm tra không lộ thông tin khách
