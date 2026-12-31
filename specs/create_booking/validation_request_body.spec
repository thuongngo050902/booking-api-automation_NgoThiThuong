# Tạo booking thất bại

tags: api, create-booking, request-body, fail, R1, R2, R3, R4

// Status 400: thông tin thiếu hoặc sai.
// Kiểu dữ liệu đúng: thông tin khách là chữ (string), đặt cọc là true hoặc false, mã phòng là số nguyên từ 1.
// Bảng chỉ ghi phần thay đổi. Phần còn lại đều hợp lệ: phòng 1, từ ngày 10 đến ngày 13 tháng 5.
// Riêng hai scenario cuối gửi body đúng như trong bảng.

* ghi lại lịch phòng "1"

## Khi thiếu thông tin đặt cọc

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

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field      |type  |value|trường hợp              |
   |-----------|------|-----|------------------------|
   |depositpaid|string|abc  |đặt cọc là chữ          |
   |depositpaid|number|123  |đặt cọc là số           |
   |depositpaid|bool  |null |đặt cọc không có giá trị|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi mã phòng không hợp lệ

* ghi lại lịch phòng "0"
* ghi lại lịch phòng "-1"
* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field |type  |value|trường hợp       |
   |------|------|-----|-----------------|
   |roomid|string|abc  |mã phòng là chữ  |
   |roomid|number|0    |mã phòng là 0    |
   |roomid|number|-1   |mã phòng là số âm|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
* kiểm tra lịch phòng "0" giữ nguyên
* kiểm tra lịch phòng "-1" giữ nguyên

## Khi body trống

tags: retry

* tạo booking lần lượt với từng body

   |body     |trường hợp           |
   |---------|---------------------|
   |không gửi|không có body        |
   |{}       |body không có dữ liệu|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi body không đúng định dạng JSON

tags: retry

* tạo booking lần lượt với từng body

   |body        |trường hợp    |
   |------------|--------------|
   |{"roomid":1,|body bị cắt dở|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
