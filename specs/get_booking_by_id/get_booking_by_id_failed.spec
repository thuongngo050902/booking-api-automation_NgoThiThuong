# Xem booking thất bại

tags: api, get-booking-by-id, fail

Chỉ admin mới xem được booking của khách. Token là mã nhận được khi đăng nhập admin.
Status 403 nghĩa là không có quyền xem.

## Khi không gửi token (TS055)

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công và lưu mã booking
* xem booking theo mã booking vừa nhận, không gửi token
* kiểm tra status bằng "403"
* kiểm tra không lộ thông tin khách
