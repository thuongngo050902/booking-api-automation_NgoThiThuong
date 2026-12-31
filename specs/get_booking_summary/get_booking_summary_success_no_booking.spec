# Tra cứu lịch phòng không thấy ngày nào được đặt

tags: api, get-booking-summary, success

// Hệ thống không có phòng 888888, nên không có ngày nào của phòng này được đặt.
// Đề không nói rõ trường hợp này. Em lấy theo source code: nhận được danh sách trống, không báo lỗi.

## Khi phòng không tồn tại

* tra cứu lịch phòng "888888"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra lịch vừa tra cứu không có ngày nào được đặt
