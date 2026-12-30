# Tạo booking thành công

Khách đặt được phòng khi thông tin hợp lệ và phòng còn trống.
Quy tắc R4: đặt thành công thì thông tin được lưu đúng, lịch phòng có thêm những ngày vừa đặt.
Thông tin được so gồm phòng, tên, họ, đặt cọc, ngày nhận, ngày trả. Hệ thống không trả về email và số điện thoại nên không so được hai thông tin này.
Thông tin không ghi trong bảng thì lấy như TS018: phòng 1, từ 2029-05-10 đến 2029-05-13.
Bảng có cột "trường hợp" thì mỗi dòng là một lần gửi, lần nào cũng phải đạt kết quả mong đợi.

tags: create-booking, R4

* ghi lại lịch phòng "1"

## Khi thông tin đặt phòng đầy đủ và hợp lệ (TS018)

tags: TS018, R3, smoke

* tạo booking với thông tin

   |field      |value              |ghi chú      |
   |-----------|-------------------|-------------|
   |roomid     |1                  |phòng        |
   |firstname  |Testan             |tên          |
   |lastname   |Nguyenqc           |họ           |
   |email      |qc.test@example.com|email        |
   |phone      |01234567890        |số điện thoại|
   |depositpaid|false              |đặt cọc      |
   |checkin    |2029-05-10         |ngày nhận    |
   |checkout   |2029-05-13         |ngày trả     |

* kiểm tra tạo booking thành công
* kiểm tra kết quả tạo booking có đủ thông tin, đúng kiểu dữ liệu

* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-13"

## Khi tên, họ, số điện thoại ngắn nhất được phép (TS019)

tags: TS019, R3

* tạo booking với thông tin

   |field    |value      |ghi chú                |
   |---------|-----------|-----------------------|
   |firstname|Abc        |tên, 3 ký tự           |
   |lastname |Xyz        |họ, 3 ký tự            |
   |phone    |00000000000|số điện thoại, 11 ký tự|

* kiểm tra tạo booking thành công
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-13"

## Khi tên, họ, số điện thoại dài nhất được phép (TS020)

tags: TS020, R3

* tạo booking với thông tin

   |field    |value                         |ghi chú                |
   |---------|------------------------------|-----------------------|
   |firstname|AAAAAAAAAAAAAAAAAA            |tên, 18 ký tự          |
   |lastname |BBBBBBBBBBBBBBBBBBBBBBBBBBBBBB|họ, 30 ký tự           |
   |phone    |111111111111111111111         |số điện thoại, 21 ký tự|

* kiểm tra tạo booking thành công
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-13"

## Khi khách đã cọc hoặc chưa cọc (TS028)

tags: TS028, R3

* tạo booking lần lượt theo từng dòng

   |depositpaid|checkin   |checkout  |trường hợp   |
   |-----------|----------|----------|-------------|
   |true       |2029-05-10|2029-05-13|có đặt cọc   |
   |false      |2029-05-13|2029-05-16|không đặt cọc|

* kiểm tra tạo booking thành công
* kiểm tra lịch phòng "1" chỉ thêm các khoảng ngày

   |checkin   |checkout  |
   |----------|----------|
   |2029-05-10|2029-05-13|
   |2029-05-13|2029-05-16|

## Khi khách ở 1 đêm (TS031)

tags: TS031, R1

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-11"
* kiểm tra tạo booking thành công
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-11"

## Khi khách ở nhiều đêm (TS032)

tags: TS032, R1

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-17"
* kiểm tra tạo booking thành công
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-17"
