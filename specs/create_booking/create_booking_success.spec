# Tạo booking thành công

tags: api, create-booking, success, R1, R3, R4

Từ scenario thứ hai, bảng chỉ ghi phần thay đổi. Phần còn lại lấy theo scenario đầu tiên.
Email và số điện thoại không so được, vì hệ thống không trả về.

* ghi lại lịch phòng "1"

## Khi thông tin đặt phòng đầy đủ và hợp lệ

tags: smoke

* tạo booking với thông tin

   |field      |value              |ghi chú        |
   |-----------|-------------------|---------------|
   |roomid     |1                  |phòng          |
   |firstname  |Testan             |tên            |
   |lastname   |Nguyenqc           |họ             |
   |email      |qc.test@example.com|email          |
   |phone      |01234567890        |số điện thoại  |
   |depositpaid|false              |đặt cọc        |
   |checkin    |2029-05-10         |ngày nhận phòng|
   |checkout   |2029-05-13         |ngày trả phòng |

* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* kiểm tra kết quả tạo booking có đủ thông tin, đúng kiểu dữ liệu
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-13"

## Khi tên, họ, số điện thoại ngắn nhất được phép

* tạo booking với thông tin

   |field    |value      |ghi chú                |
   |---------|-----------|-----------------------|
   |firstname|Abc        |tên, 3 ký tự           |
   |lastname |Xyz        |họ, 3 ký tự            |
   |phone    |00000000000|số điện thoại, 11 ký tự|

* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-13"

## Khi tên, họ, số điện thoại dài nhất được phép

* tạo booking với thông tin

   |field    |value                         |ghi chú                |
   |---------|------------------------------|-----------------------|
   |firstname|AAAAAAAAAAAAAAAAAA            |tên, 18 ký tự          |
   |lastname |BBBBBBBBBBBBBBBBBBBBBBBBBBBBBB|họ, 30 ký tự           |
   |phone    |111111111111111111111         |số điện thoại, 21 ký tự|

* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-13"

## Khi khách đã cọc hoặc chưa cọc

* tạo booking lần lượt theo từng dòng

   |depositpaid|checkin   |checkout  |trường hợp   |
   |-----------|----------|----------|-------------|
   |true       |2029-05-10|2029-05-13|có đặt cọc   |
   |false      |2029-05-14|2029-05-17|không đặt cọc|

* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* kiểm tra lịch phòng "1" chỉ thêm các khoảng ngày

   |checkin   |checkout  |
   |----------|----------|
   |2029-05-10|2029-05-13|
   |2029-05-14|2029-05-17|

## Khi khách ở 1 đêm

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-11"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-11"

## Khi khách ở nhiều đêm

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-17"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-17"

## Khi tên, họ có dấu tiếng Việt

* tạo booking với thông tin

   |field    |value |ghi chú   |
   |---------|------|----------|
   |firstname|Thương|tên có dấu|
   |lastname |Nguyễn|họ có dấu |

* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-13"
