# Tạo booking thất bại (trùng lịch)

tags: api, create-booking, conflict, fail, R1, R2, R4

// Các trường hợp khách đặt phòng 1 vào những ngày đã có người đặt trước. Booking cũ là booking của người đặt trước.
// Phòng đã có người đặt thì khách khác không đặt được, dù chỉ trùng một đêm.
// Ngày trả phòng không tính là một đêm.
// Status 409: bị từ chối vì trùng lịch.

// Mỗi dòng trong bảng là một lần đặt phòng, lần nào cũng phải bị từ chối.

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"
* ghi lại lịch phòng "1"

## Khi ngày đặt trùng hoàn toàn với booking cũ

// Booking cũ: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Booking mới: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Đêm bị trùng: từ ngày 10 đến ngày 14 tháng 5.

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-15"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt trùng những đêm đầu của booking cũ

// Booking cũ: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Booking mới: phòng 1, từ ngày 8 đến ngày 12 tháng 5.
// Đêm bị trùng: ngày 10 và ngày 11 tháng 5.

* tạo booking cho phòng "1" từ "2029-05-08" đến "2029-05-12"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt trùng những đêm cuối của booking cũ

// Booking cũ: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Booking mới: phòng 1, từ ngày 13 đến ngày 17 tháng 5.
// Đêm bị trùng: ngày 13 và ngày 14 tháng 5.

* tạo booking cho phòng "1" từ "2029-05-13" đến "2029-05-17"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt nằm trong thời gian của booking cũ

// Booking cũ: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Booking mới: phòng 1, ngày theo từng dòng trong bảng.

* tạo booking lần lượt theo từng dòng

   |checkin   |checkout  |trường hợp           |
   |----------|----------|---------------------|
   |2029-05-11|2029-05-14|nằm giữa booking cũ  |
   |2029-05-10|2029-05-12|chung ngày nhận phòng|
   |2029-05-13|2029-05-15|chung ngày trả phòng |

* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt bao gồm toàn bộ thời gian của booking cũ

// Booking cũ: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Booking mới: phòng 1, ngày theo từng dòng trong bảng.

* tạo booking lần lượt theo từng dòng

   |checkin   |checkout  |trường hợp           |
   |----------|----------|---------------------|
   |2029-05-08|2029-05-17|dài hơn cả hai đầu   |
   |2029-05-10|2029-05-17|chung ngày nhận phòng|
   |2029-05-08|2029-05-15|chung ngày trả phòng |

* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt chỉ trùng 1 đêm với booking cũ

// Booking cũ: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Đêm bị trùng: ngày 10 tháng 5 ở lần đầu, ngày 14 tháng 5 ở lần sau.

* tạo booking lần lượt theo từng dòng

   |checkin   |checkout  |trường hợp                   |
   |----------|----------|-----------------------------|
   |2029-05-08|2029-05-11|trùng đêm đầu của booking cũ |
   |2029-05-14|2029-05-17|trùng đêm cuối của booking cũ|

* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt trùng với booking cũ và có gửi kèm mã booking cũ

// BUG-01: gửi kèm mã booking cũ thì đặt trùng lịch được.
// Đây là lần đặt mới, không phải sửa booking cũ. Có gửi kèm mã booking cũ thì vẫn phải bị từ chối vì trùng lịch.

// Booking cũ: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Booking mới: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Đêm bị trùng: từ ngày 10 đến ngày 14 tháng 5.

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-15", gửi kèm mã booking cũ
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
