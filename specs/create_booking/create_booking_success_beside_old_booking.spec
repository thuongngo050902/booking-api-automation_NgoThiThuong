# Tạo booking thành công (không trùng lịch với booking cũ)

Khách vẫn đặt được phòng khi không chung đêm nào với booking cũ, hoặc đặt phòng khác.
Quy tắc R1: ngày nhận và ngày trả bắt buộc, ngày trả phải sau ngày nhận và không tính là một đêm.
Quy tắc R2: phòng phải tồn tại, và không nhận hai booking có chung đêm ở.

tags: create-booking, R4

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"
* ghi lại lịch phòng "1"

## Khi nhận phòng đúng ngày booking cũ trả phòng (TS042)

tags: TS042, R1, R2

* tạo booking cho phòng "1" từ "2029-05-15" đến "2029-05-17"
* kiểm tra tạo booking thành công
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-15" đến "2029-05-17"

## Khi trả phòng đúng ngày booking cũ nhận phòng (TS043)

tags: TS043, R1, R2

* tạo booking cho phòng "1" từ "2029-05-08" đến "2029-05-10"
* kiểm tra tạo booking thành công
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-08" đến "2029-05-10"

## Khi trùng ngày với booking cũ nhưng khác phòng (TS044)

tags: TS044, R2

* ghi lại lịch phòng "2"
* tạo booking cho phòng "2" từ "2029-05-10" đến "2029-05-15"
* kiểm tra tạo booking thành công
* kiểm tra lịch phòng "2" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-15"
* kiểm tra lịch phòng "1" giữ nguyên
