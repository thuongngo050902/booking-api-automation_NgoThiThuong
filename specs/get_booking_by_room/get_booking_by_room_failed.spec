# Xem booking của phòng thất bại

Chỉ admin mới xem được booking của khách. Token là mã nhận được khi đăng nhập admin.
Status 403 nghĩa là không có quyền xem.

tags: get-booking-by-room

## Khi không gửi token (TS060)

tags: TS060

* xem các booking của phòng "1", không gửi token
* kiểm tra status bằng "403"
* kiểm tra không lộ thông tin khách
