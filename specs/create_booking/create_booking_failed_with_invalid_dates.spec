# Tạo booking thất bại (thời gian lưu trú không hợp lệ)

Quy tắc R1: ngày nhận và ngày trả bắt buộc, ngày trả phải sau ngày nhận và không tính là một đêm.
Quy tắc R4: bị từ chối thì không có booking mới, lịch phòng giữ nguyên.
Status 400: thiếu ngày nhận hoặc ngày trả.
Status 409: có đủ hai ngày nhưng ngày trả trùng hoặc trước ngày nhận.
Thông tin không ghi trong bảng đều hợp lệ: phòng 1, ngày nhận 2029-05-10, ngày trả 2029-05-13.

tags: create-booking, R1, R4

* ghi lại lịch phòng "1"

## Khi thiếu ngày nhận (TS033)

tags: TS033

* tạo booking với thông tin

   |field  |value    |trường hợp        |
   |-------|---------|------------------|
   |checkin|không gửi|ngày nhận bị thiếu|

* kiểm tra bị từ chối với status "400", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi thiếu ngày trả (TS034)

tags: TS034

* tạo booking với thông tin

   |field   |value    |trường hợp       |
   |--------|---------|-----------------|
   |checkout|không gửi|ngày trả bị thiếu|

* kiểm tra bị từ chối với status "400", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày trả trùng ngày nhận (TS036)

tags: TS036

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-10"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày trả trước ngày nhận (TS037)

tags: TS037

* tạo booking cho phòng "1" từ "2029-05-15" đến "2029-05-10"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
