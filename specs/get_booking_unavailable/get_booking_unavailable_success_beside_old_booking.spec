# Tra cứu danh sách phòng đã được đặt không thấy phòng 1

tags: api, get-booking-unavailable, success, R1, R2

Phòng không có người đặt đêm nào trong khoảng ngày tra cứu thì không có trong danh sách.
Ngày trả phòng không tính là một đêm.

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"

## Khi ngày trả phòng trùng ngày nhận phòng của booking

Booking: phòng 1, từ 10/05 đến 15/05.
Ngày tra cứu: từ 07/05 đến 10/05.
Không trùng đêm nào.

* tra cứu danh sách phòng đã được đặt từ "2029-05-07" đến "2029-05-10"
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách không có phòng "1"

## Khi ngày nhận phòng trùng ngày trả phòng của booking

Booking: phòng 1, từ 10/05 đến 15/05.
Ngày tra cứu: từ 15/05 đến 18/05.
Không trùng đêm nào.

* tra cứu danh sách phòng đã được đặt từ "2029-05-15" đến "2029-05-18"
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách không có phòng "1"
