# Tạo booking thành công

tags: api, create-booking, success, R1, R2, R4

// Ngày trả phòng không tính là một đêm, nên khách khác nhận phòng được trong ngày đó.

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"
* ghi lại lịch phòng "1"

## Khi nhận phòng đúng ngày booking cũ trả phòng

* tạo booking cho phòng "1" từ "2029-05-15" đến "2029-05-17"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-15" đến "2029-05-17"

## Khi trả phòng đúng ngày booking cũ nhận phòng

* tạo booking cho phòng "1" từ "2029-05-08" đến "2029-05-10"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-08" đến "2029-05-10"

## Khi ngày đặt trùng với booking cũ nhưng khác phòng

* ghi lại lịch phòng "2"
* tạo booking cho phòng "2" từ "2029-05-10" đến "2029-05-15"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* kiểm tra lịch phòng "2" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-15"
* kiểm tra lịch phòng "1" giữ nguyên
