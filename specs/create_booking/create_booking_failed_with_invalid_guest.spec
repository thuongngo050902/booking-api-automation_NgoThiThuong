# Tạo booking thất bại

tags: api, create-booking, guest, fail, R3, R4

// Status 400: thông tin thiếu hoặc sai.
// Theo Swagger: tên 3 đến 18 ký tự, họ 3 đến 30 ký tự, số điện thoại 11 đến 21 ký tự.
// Bảng chỉ ghi phần thay đổi. Phần còn lại đều hợp lệ: phòng 1, từ ngày 10 đến ngày 13 tháng 5.

* ghi lại lịch phòng "1"

## Khi thiếu hoặc để trống tên

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field    |value    |trường hợp          |
   |---------|---------|--------------------|
   |firstname|không gửi|tên bị thiếu        |
   |firstname|""       |tên để trống        |
   |firstname|null     |tên không có giá trị|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi thiếu hoặc để trống họ

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field   |value    |trường hợp         |
   |--------|---------|-------------------|
   |lastname|không gửi|họ bị thiếu        |
   |lastname|""       |họ để trống        |
   |lastname|null     |họ không có giá trị|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi thiếu hoặc để trống email

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field|value    |trường hợp            |
   |-----|---------|----------------------|
   |email|không gửi|email bị thiếu        |
   |email|""       |email để trống        |
   |email|null     |email không có giá trị|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi thiếu hoặc để trống số điện thoại

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field|value    |trường hợp                    |
   |-----|---------|------------------------------|
   |phone|không gửi|số điện thoại bị thiếu        |
   |phone|""       |số điện thoại để trống        |
   |phone|null     |số điện thoại không có giá trị|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi tên, họ hoặc số điện thoại quá ngắn

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field    |value     |trường hợp                   |
   |---------|----------|-----------------------------|
   |firstname|Ab        |tên chỉ có 2 ký tự           |
   |lastname |Ab        |họ chỉ có 2 ký tự            |
   |phone    |1111111111|số điện thoại chỉ có 10 ký tự|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi tên, họ hoặc số điện thoại quá dài

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field    |value                          |trường hợp                |
   |---------|-------------------------------|--------------------------|
   |firstname|AAAAAAAAAAAAAAAAAAA            |tên dài 19 ký tự          |
   |lastname |BBBBBBBBBBBBBBBBBBBBBBBBBBBBBBB|họ dài 31 ký tự           |
   |phone    |1111111111111111111111         |số điện thoại dài 22 ký tự|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi email sai định dạng

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field|value               |trường hợp                 |
   |-----|--------------------|---------------------------|
   |email|abc                 |email không có @           |
   |email|abc@                |email không có phần sau @  |
   |email|@example.com        |email không có phần trước @|
   |email|an khach@example.com|email có khoảng trắng      |

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi tên hoặc họ chỉ có khoảng trắng

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field    |value         |trường hợp           |
   |---------|--------------|---------------------|
   |firstname|3 khoảng trắng|tên toàn khoảng trắng|
   |lastname |3 khoảng trắng|họ toàn khoảng trắng |

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
