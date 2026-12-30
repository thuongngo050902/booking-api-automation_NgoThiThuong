# Tạo booking thất bại

tags: api, create-booking, dates, fail, R1, R4

Các trường hợp ngày nhận phòng, ngày trả phòng không hợp lệ. Ngày hợp lệ khi:

- Có đủ cả hai ngày, viết dạng YYYY-MM-DD
- Ngày trả phòng sau ngày nhận phòng
- Ngày nhận phòng chưa qua

Mỗi dòng trong bảng là một lần đặt phòng. Thông tin không có trong bảng đều hợp lệ.

* ghi lại lịch phòng "1"

## Khi thiếu ngày nhận phòng

* tạo booking với thông tin

   |field  |value    |trường hợp              |
   |-------|---------|------------------------|
   |checkin|không gửi|ngày nhận phòng bị thiếu|

* kiểm tra bị từ chối với status "400", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi thiếu ngày trả phòng

* tạo booking với thông tin

   |field   |value    |trường hợp             |
   |--------|---------|-----------------------|
   |checkout|không gửi|ngày trả phòng bị thiếu|

* kiểm tra bị từ chối với status "400", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày trả phòng trùng ngày nhận phòng

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-10"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày trả phòng trước ngày nhận phòng

* tạo booking cho phòng "1" từ "2029-05-15" đến "2029-05-10"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày nhận phòng đã qua

* kiểm tra phòng "1" còn trống từ "2024-11-01" đến "2024-11-03"
* tạo booking cho phòng "1" từ "2024-11-01" đến "2024-11-03"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày sai định dạng

* tạo booking lần lượt theo từng dòng

   |checkin   |checkout  |trường hợp                     |
   |----------|----------|-------------------------------|
   |abc       |2029-05-13|ngày nhận phòng là chữ         |
   |2029-13-45|2029-05-13|ngày nhận phòng không có thật  |
   |2029-05-10|abc       |ngày trả phòng là chữ          |
   |2029-05-10|2029-13-45|ngày trả phòng không có thật   |
   |10/05/2029|2029-05-13|ngày nhận phòng dạng DD/MM/YYYY|
   |2029-05-10|13/05/2029|ngày trả phòng dạng DD/MM/YYYY |

* kiểm tra bị từ chối với status "400", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi thiếu cả ngày nhận phòng và ngày trả phòng

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field       |value    |trường hợp                 |
   |------------|---------|---------------------------|
   |bookingdates|không gửi|không gửi phần ngày        |
   |bookingdates|{}       |có phần ngày nhưng để trống|

* kiểm tra bị từ chối với status "400", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
