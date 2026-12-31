# Xem booking của phòng không thấy booking nào

tags: api, get-booking-by-room, success

Đề không nói rõ trường hợp này. Theo source code, hệ thống trả danh sách trống, không báo lỗi.

* đăng nhập admin

## Khi phòng không tồn tại

* xem các booking của phòng "888888"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách không có booking nào
* xem các booking của phòng "0"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách không có booking nào
* xem các booking của phòng "-1"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách không có booking nào
