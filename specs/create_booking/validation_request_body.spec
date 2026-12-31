# Tạo booking thất bại (body không hợp lệ)

tags: api, create-booking, request-body, fail, R1, R2, R3, R4

// Các trường hợp body không hợp lệ. Body là phần thông tin gửi lên khi đặt phòng.
// Phần này kiểm tra cách phần mềm gửi dữ liệu, khách đặt phòng bình thường không gặp.
// Body phải viết theo định dạng JSON và:
// - Có đủ thông tin đặt cọc và mã phòng
// - Tên, họ, email, số điện thoại gửi dạng chữ (string), tức là nằm trong ngoặc kép. Số điện thoại cũng vậy: "01234567890"
// - Đặt cọc là true hoặc false (bool)
// - Mã phòng là số nguyên, từ 1 trở lên (number)

// Scenario nào cũng so lịch phòng 1, để chắc không có booking nào được lưu vào phòng này.
// Status 400: bị từ chối vì thông tin thiếu hoặc sai.

// Mỗi dòng trong bảng là một lần đặt phòng, lần nào cũng phải bị từ chối.
// Thông tin không có trong bảng đều hợp lệ. Không ghi gì khác thì đặt phòng 1, từ ngày 10 đến ngày 13 tháng 5.

* ghi lại lịch phòng "1"

## Khi thiếu thông tin đặt cọc

// BUG-06: không gửi thông tin đặt cọc vẫn đặt được phòng.

* tạo booking với thông tin

   |field      |value    |trường hợp      |
   |-----------|---------|----------------|
   |depositpaid|không gửi|đặt cọc bị thiếu|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi thiếu mã phòng

* tạo booking với thông tin

   |field |value    |trường hợp       |
   |------|---------|-----------------|
   |roomid|không gửi|mã phòng bị thiếu|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi thông tin khách hoặc ngày lưu trú sai kiểu dữ liệu

// BUG-07: tên, họ hoặc số điện thoại gửi kiểu số vẫn đặt được phòng.

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field       |type  |value      |trường hợp           |
   |------------|------|-----------|---------------------|
   |firstname   |number|12345      |tên là số            |
   |lastname    |number|12345      |họ là số             |
   |email       |number|12345      |email là số          |
   |phone       |number|12345678901|số điện thoại kiểu số|
   |bookingdates|string|abc        |phần ngày là chữ     |

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi thông tin đặt cọc không hợp lệ

// BUG-06: thông tin đặt cọc là số 123 vẫn đặt được phòng.

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field      |type  |value|trường hợp              |
   |-----------|------|-----|------------------------|
   |depositpaid|string|abc  |đặt cọc là chữ          |
   |depositpaid|number|123  |đặt cọc là số           |
   |depositpaid|bool  |null |đặt cọc không có giá trị|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi mã phòng không hợp lệ

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field |type  |value|trường hợp       |
   |------|------|-----|-----------------|
   |roomid|string|abc  |mã phòng là chữ  |
   |roomid|number|0    |mã phòng là 0    |
   |roomid|number|-1   |mã phòng là số âm|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi body trống

* tạo booking lần lượt với từng body

   |body     |trường hợp           |
   |---------|---------------------|
   |không gửi|không có body        |
   |{}       |body không có dữ liệu|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi body không đúng định dạng JSON

* tạo booking lần lượt với từng body

   |body        |trường hợp    |
   |------------|--------------|
   |{"roomid":1,|body bị cắt dở|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
