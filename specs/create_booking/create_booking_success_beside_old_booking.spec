# Tạo booking thành công

tags: api, create-booking, success, R1, R2, R4

Các trường hợp phòng 1 đã có người đặt nhưng khách vẫn đặt được:

- Không chung đêm nào với booking cũ, ngày trả phòng không tính là một đêm
- Hoặc đặt phòng khác

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"
* ghi lại lịch phòng "1"

## Khi nhận phòng đúng ngày booking cũ trả phòng

Booking cũ: phòng 1, từ 10/05 đến 15/05.
Booking mới: phòng 1, từ 15/05 đến 17/05.
Không trùng đêm nào.

* tạo booking cho phòng "1" từ "2029-05-15" đến "2029-05-17"
* kiểm tra tạo booking thành công
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-15" đến "2029-05-17"

## Khi trả phòng đúng ngày booking cũ nhận phòng

Booking cũ: phòng 1, từ 10/05 đến 15/05.
Booking mới: phòng 1, từ 08/05 đến 10/05.
Không trùng đêm nào.

* tạo booking cho phòng "1" từ "2029-05-08" đến "2029-05-10"
* kiểm tra tạo booking thành công
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-08" đến "2029-05-10"

## Khi ngày đặt trùng với booking cũ nhưng khác phòng

Booking cũ: phòng 1, từ 10/05 đến 15/05.
Booking mới: phòng 2, từ 10/05 đến 15/05.
Trùng ngày nhưng phòng 2 còn trống.

* ghi lại lịch phòng "2"
* tạo booking cho phòng "2" từ "2029-05-10" đến "2029-05-15"
* kiểm tra tạo booking thành công
* kiểm tra lịch phòng "2" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-15"
* kiểm tra lịch phòng "1" giữ nguyên
