# Tạo booking thất bại (thông tin khách không hợp lệ)

Quy tắc R3: tên, họ, email và số điện thoại bắt buộc và phải hợp lệ.
Tên dài 3 đến 18 ký tự, họ 3 đến 30, số điện thoại 11 đến 21. Email phải đúng định dạng.
Quy tắc R4: bị từ chối thì không có booking mới, lịch phòng giữ nguyên.
Status 400 nghĩa là thông tin gửi lên thiếu hoặc sai.
Mỗi dòng trong bảng là một lần gửi, lần nào cũng phải đạt kết quả mong đợi.
Thông tin không ghi trong bảng đều hợp lệ.

tags: create-booking, R3, R4

* ghi lại lịch phòng "1"

## Khi thiếu hoặc để trống tên (TS021)

tags: TS021

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field    |value    |trường hợp          |
   |---------|---------|--------------------|
   |firstname|không gửi|tên bị thiếu        |
   |firstname|""       |tên để trống        |
   |firstname|null     |tên không có giá trị|

* kiểm tra bị từ chối với status "400", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi thiếu hoặc để trống họ (TS022)

tags: TS022

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field   |value    |trường hợp         |
   |--------|---------|-------------------|
   |lastname|không gửi|họ bị thiếu        |
   |lastname|""       |họ để trống        |
   |lastname|null     |họ không có giá trị|

* kiểm tra bị từ chối với status "400", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi thiếu hoặc để trống email (TS023)

tags: TS023

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field|value    |trường hợp            |
   |-----|---------|----------------------|
   |email|không gửi|email bị thiếu        |
   |email|""       |email để trống        |
   |email|null     |email không có giá trị|

* kiểm tra bị từ chối với status "400", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi thiếu hoặc để trống số điện thoại (TS024)

tags: TS024

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field|value    |trường hợp                    |
   |-----|---------|------------------------------|
   |phone|không gửi|số điện thoại bị thiếu        |
   |phone|""       |số điện thoại để trống        |
   |phone|null     |số điện thoại không có giá trị|

* kiểm tra bị từ chối với status "400", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi tên, họ hoặc số điện thoại quá ngắn (TS025)

tags: TS025

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field    |value     |trường hợp                   |
   |---------|----------|-----------------------------|
   |firstname|Ab        |tên chỉ có 2 ký tự           |
   |lastname |Ab        |họ chỉ có 2 ký tự            |
   |phone    |1111111111|số điện thoại chỉ có 10 ký tự|

* kiểm tra bị từ chối với status "400", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi tên, họ hoặc số điện thoại quá dài (TS026)

tags: TS026

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field    |value                          |trường hợp                |
   |---------|-------------------------------|--------------------------|
   |firstname|AAAAAAAAAAAAAAAAAAA            |tên dài 19 ký tự          |
   |lastname |BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB|họ dài 31 ký tự           |
   |phone    |1111111111111111111111         |số điện thoại dài 22 ký tự|

* kiểm tra bị từ chối với status "400", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi email sai định dạng (TS027)

tags: TS027

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field|value               |trường hợp                 |
   |-----|--------------------|---------------------------|
   |email|abc                 |email không có @           |
   |email|abc@                |email không có phần sau @  |
   |email|@example.com        |email không có phần trước @|
   |email|an khach@example.com|email có khoảng trắng      |

* kiểm tra bị từ chối với status "400", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
