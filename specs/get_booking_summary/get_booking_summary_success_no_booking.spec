# Tra cứu lịch phòng không thấy ngày nào được đặt

tags: api, get-booking-summary, success

Đề không nói rõ trường hợp này. Theo source code, hệ thống trả danh sách trống, không báo lỗi.

## Khi phòng không tồn tại

* tra cứu lịch phòng "888888"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra lịch vừa tra cứu không có ngày nào được đặt
* tra cứu lịch phòng "0"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra lịch vừa tra cứu không có ngày nào được đặt
* tra cứu lịch phòng "-1"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra lịch vừa tra cứu không có ngày nào được đặt
