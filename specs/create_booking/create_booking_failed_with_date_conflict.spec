# Tạo booking thất bại

tags: api, create-booking, conflict, fail, R1, R2, R4

Các trường hợp khách đặt phòng 1 vào những ngày đã có người đặt trước. Booking cũ là booking của người đặt trước.
Phòng đã có người đặt thì khách khác không đặt được, dù chỉ trùng một đêm.
Ngày trả phòng không tính là một đêm.

Mỗi dòng trong bảng là một lần đặt phòng.

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"
* ghi lại lịch phòng "1"

## Khi ngày đặt trùng hoàn toàn với booking cũ

Booking cũ: phòng 1, từ 10/05 đến 15/05.
Booking mới: phòng 1, từ 10/05 đến 15/05.
Đêm bị trùng: 10/05 đến 14/05.

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-15"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt trùng những đêm đầu của booking cũ

Booking cũ: phòng 1, từ 10/05 đến 15/05.
Booking mới: phòng 1, từ 08/05 đến 12/05.
Đêm bị trùng: 10/05 và 11/05.

* tạo booking cho phòng "1" từ "2029-05-08" đến "2029-05-12"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt trùng những đêm cuối của booking cũ

Booking cũ: phòng 1, từ 10/05 đến 15/05.
Booking mới: phòng 1, từ 13/05 đến 17/05.
Đêm bị trùng: 13/05 và 14/05.

* tạo booking cho phòng "1" từ "2029-05-13" đến "2029-05-17"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt nằm trong thời gian của booking cũ

Booking cũ: phòng 1, từ 10/05 đến 15/05.
Booking mới: phòng 1, ngày theo từng dòng trong bảng.

* tạo booking lần lượt theo từng dòng

   |checkin   |checkout  |trường hợp           |
   |----------|----------|---------------------|
   |2029-05-11|2029-05-14|nằm giữa booking cũ |
   |2029-05-10|2029-05-12|chung ngày nhận phòng|
   |2029-05-13|2029-05-15|chung ngày trả phòng |

* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt bao gồm toàn bộ thời gian của booking cũ

Booking cũ: phòng 1, từ 10/05 đến 15/05.
Booking mới: phòng 1, ngày theo từng dòng trong bảng.

* tạo booking lần lượt theo từng dòng

   |checkin   |checkout  |trường hợp           |
   |----------|----------|---------------------|
   |2029-05-08|2029-05-17|dài hơn cả hai đầu   |
   |2029-05-10|2029-05-17|chung ngày nhận phòng|
   |2029-05-08|2029-05-15|chung ngày trả phòng |

* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt chỉ trùng 1 đêm với booking cũ

Booking cũ: phòng 1, từ 10/05 đến 15/05.
Đêm bị trùng: 10/05 ở lần đầu, 14/05 ở lần sau.

* tạo booking lần lượt theo từng dòng

   |checkin   |checkout  |trường hợp                   |
   |----------|----------|-----------------------------|
   |2029-05-08|2029-05-11|trùng đêm đầu của booking cũ |
   |2029-05-14|2029-05-17|trùng đêm cuối của booking cũ|

* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt trùng với booking cũ và request có mã booking cũ

Kiểm tra hệ thống vẫn phát hiện trùng lịch, không bỏ qua booking cũ khi request có mã của booking đó.

Booking cũ: phòng 1, từ 10/05 đến 15/05.
Booking mới: phòng 1, từ 10/05 đến 15/05.
Đêm bị trùng: 10/05 đến 14/05.

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-15", gửi kèm mã booking cũ
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
