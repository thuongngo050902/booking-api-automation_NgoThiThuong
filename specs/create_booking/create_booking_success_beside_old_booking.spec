# Tạo booking thành công (sát ngày booking cũ)

tags: api, create-booking, success, R1, R2, R4

// Các trường hợp phòng 1 đã có người đặt nhưng khách vẫn đặt được:
// - Không chung đêm nào với booking cũ, ngày trả phòng không tính là một đêm
// - Hoặc đặt phòng khác

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"
* ghi lại lịch phòng "1"

## Khi nhận phòng đúng ngày booking cũ trả phòng

// Booking cũ: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Booking mới: phòng 1, từ ngày 15 đến ngày 17 tháng 5.
// Không trùng đêm nào.

* tạo booking cho phòng "1" từ "2029-05-15" đến "2029-05-17"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-15" đến "2029-05-17"

## Khi trả phòng đúng ngày booking cũ nhận phòng

// BUG-04: không đặt được phòng khi ngày trả phòng trùng ngày nhận phòng của booking đã có.
// Booking cũ: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Booking mới: phòng 1, từ ngày 8 đến ngày 10 tháng 5.
// Không trùng đêm nào.

* tạo booking cho phòng "1" từ "2029-05-08" đến "2029-05-10"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-08" đến "2029-05-10"

## Khi ngày đặt trùng với booking cũ nhưng khác phòng

// Booking cũ: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Booking mới: phòng 2, từ ngày 10 đến ngày 15 tháng 5.
// Trùng ngày nhưng phòng 2 còn trống.

* ghi lại lịch phòng "2"
* tạo booking cho phòng "2" từ "2029-05-10" đến "2029-05-15"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* kiểm tra lịch phòng "2" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-15"
* kiểm tra lịch phòng "1" giữ nguyên
