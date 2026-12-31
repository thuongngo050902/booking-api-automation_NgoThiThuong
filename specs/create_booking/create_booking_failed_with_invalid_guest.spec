# Tạo booking thất bại (thông tin khách không hợp lệ)

tags: api, create-booking, guest, fail, R3, R4

// Các trường hợp thông tin khách không hợp lệ. Theo tài liệu API (Swagger), thông tin khách hợp lệ khi có đủ:
// - Tên: 3 đến 18 ký tự, không chỉ gồm khoảng trắng
// - Họ: 3 đến 30 ký tự, không chỉ gồm khoảng trắng
// - Số điện thoại: 11 đến 21 ký tự
// - Email: đúng định dạng

// Status 400: bị từ chối vì thông tin thiếu hoặc sai.

// Mỗi dòng trong bảng là một lần đặt phòng, chỉ sai một thông tin, lần nào cũng phải bị từ chối.
// Không ghi gì khác thì đặt phòng 1, từ ngày 10 đến ngày 13 tháng 5.
// Không gửi, để trống và null là ba cách thiếu thông tin. Với khách thì đều là chưa điền.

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

// BUG-05: không gửi email vẫn đặt được phòng.

* tạo booking nhiều lần, mỗi lần chỉ đổi một field

   |field|value    |trường hợp            |
   |-----|---------|----------------------|
   |email|không gửi|email bị thiếu        |
   |email|""       |email để trống        |
   |email|null     |email không có giá trị|

* kiểm tra bị từ chối với status "400" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi thiếu hoặc để trống số điện thoại

// BUG-05: không gửi số điện thoại vẫn đặt được phòng.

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
