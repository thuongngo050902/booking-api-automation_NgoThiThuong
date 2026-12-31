# Xem booking của phòng không thấy booking nào

tags: api, get-booking-by-room, success

// Muốn xem booking của khách thì phải có token, là mã nhận được khi đăng nhập admin.
// Hệ thống không có phòng 888888, nên phòng này không có booking nào.
// Đề không nói rõ trường hợp này. Em lấy theo source code: nhận được danh sách trống, không báo lỗi.

* đăng nhập admin

## Khi phòng không tồn tại

* xem các booking của phòng "888888"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách không có booking nào
