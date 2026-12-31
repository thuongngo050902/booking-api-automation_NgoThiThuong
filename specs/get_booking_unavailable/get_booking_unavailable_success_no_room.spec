# Tra cứu danh sách phòng đã được đặt không thấy phòng nào

tags: api, get-booking-unavailable, success, R2

Nếu những ngày này đã có người đặt, test tự chuyển sang ngày còn trống.

## Khi chưa có ai đặt phòng trong những ngày đó

* tra cứu danh sách phòng đã được đặt từ "2029-05-10" đến "2029-05-13"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách không có phòng nào

## Khi ngày trả phòng trùng ngày nhận phòng

Theo source code, hệ thống trả danh sách trống, không báo lỗi.

* tra cứu danh sách phòng đã được đặt từ "2029-05-10" đến "2029-05-10"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách không có phòng nào

## Khi ngày trả phòng trước ngày nhận phòng

Theo source code, hệ thống trả danh sách trống, không báo lỗi.

* tra cứu danh sách phòng đã được đặt từ "2029-05-15" đến "2029-05-10"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách không có phòng nào
