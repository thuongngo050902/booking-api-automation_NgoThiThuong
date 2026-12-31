# Tra cứu danh sách phòng đã được đặt không thấy phòng 1

tags: api, get-booking-unavailable, success, R1, R2

// Ngày trả phòng không tính là một đêm, nên hai trường hợp dưới đây không trùng đêm nào.

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"

## Khi khoảng ngày tra cứu kết thúc đúng ngày booking nhận phòng

* tra cứu danh sách phòng đã được đặt từ "2029-05-07" đến "2029-05-10"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách không có phòng "1"

## Khi khoảng ngày tra cứu bắt đầu đúng ngày booking trả phòng

* tra cứu danh sách phòng đã được đặt từ "2029-05-15" đến "2029-05-18"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách không có phòng "1"
