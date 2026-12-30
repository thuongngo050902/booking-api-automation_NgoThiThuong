# Tạo booking thất bại (trùng lịch với booking cũ)

Quy tắc R1: ngày nhận và ngày trả bắt buộc, ngày trả phải sau ngày nhận và không tính là một đêm.
Quy tắc R2: phòng phải tồn tại, và không nhận hai booking có chung đêm ở.
Quy tắc R4: bị từ chối thì không có booking mới, lịch phòng giữ nguyên.
Status 409 nghĩa là không đặt được vì trùng lịch.
Mỗi dòng trong bảng là một lần gửi, lần nào cũng phải đạt kết quả mong đợi.

tags: create-booking, R2, R4

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"
* ghi lại lịch phòng "1"

## Khi trùng hoàn toàn với booking cũ (TS045)

tags: TS045, smoke

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-15"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi trùng những đêm đầu của booking cũ (TS046)

tags: TS046

* tạo booking cho phòng "1" từ "2029-05-08" đến "2029-05-12"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi trùng những đêm cuối của booking cũ (TS047)

tags: TS047

* tạo booking cho phòng "1" từ "2029-05-13" đến "2029-05-17"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt nằm trong thời gian của booking cũ (TS048)

tags: TS048

* tạo booking cho phòng "1" từ "2029-05-11" đến "2029-05-14"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt bao gồm toàn bộ thời gian của booking cũ (TS049)

tags: TS049

* tạo booking cho phòng "1" từ "2029-05-08" đến "2029-05-17"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi chỉ trùng 1 đêm với booking cũ (TS089)

tags: TS089, R1

* tạo booking lần lượt theo từng dòng

   |checkin   |checkout  |trường hợp                   |
   |----------|----------|-----------------------------|
   |2029-05-08|2029-05-11|trùng đêm đầu của booking cũ |
   |2029-05-14|2029-05-17|trùng đêm cuối của booking cũ|

* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi trùng lịch và gửi kèm mã booking cũ (TS090)

tags: TS090

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-15", gửi kèm mã booking cũ
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
