# Tạo booking thành công

tags: api, create-booking, success, R1, R2, R4

Nhóm: phòng đã có booking cũ nhưng không trùng lịch.
Khách vẫn đặt được phòng khi không chung đêm nào với booking cũ, hoặc đặt phòng khác.
Quy tắc R1: ngày nhận và ngày trả bắt buộc, ngày trả phải sau ngày nhận và không tính là một đêm.
Quy tắc R2: phòng phải tồn tại, và không nhận hai booking có chung đêm ở.

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"
* ghi lại lịch phòng "1"

## Khi nhận phòng đúng ngày booking cũ trả phòng (TS042)

* tạo booking cho phòng "1" từ "2029-05-15" đến "2029-05-17"
* kiểm tra tạo booking thành công
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-15" đến "2029-05-17"

## Khi trả phòng đúng ngày booking cũ nhận phòng (TS043)

* tạo booking cho phòng "1" từ "2029-05-08" đến "2029-05-10"
* kiểm tra tạo booking thành công
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-08" đến "2029-05-10"

## Khi trùng ngày với booking cũ nhưng khác phòng (TS044)

* ghi lại lịch phòng "2"
* tạo booking cho phòng "2" từ "2029-05-10" đến "2029-05-15"
* kiểm tra tạo booking thành công
* kiểm tra lịch phòng "2" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-15"
* kiểm tra lịch phòng "1" giữ nguyên
