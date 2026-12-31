# Tra cứu danh sách phòng đã được đặt không thấy phòng 1

tags: api, get-booking-unavailable, success, R1, R2

// Phòng không có người đặt đêm nào trong khoảng ngày tra cứu thì không có trong danh sách.
// Ngày trả phòng không tính là một đêm.

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"

## Khi khoảng ngày tra cứu kết thúc đúng ngày booking nhận phòng

// Booking: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Ngày tra cứu: từ ngày 7 đến ngày 10 tháng 5.
// Không trùng đêm nào.

* tra cứu danh sách phòng đã được đặt từ "2029-05-07" đến "2029-05-10"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách không có phòng "1"

## Khi khoảng ngày tra cứu bắt đầu đúng ngày booking trả phòng

// Booking: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Ngày tra cứu: từ ngày 15 đến ngày 18 tháng 5.
// Không trùng đêm nào.

* tra cứu danh sách phòng đã được đặt từ "2029-05-15" đến "2029-05-18"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách không có phòng "1"
