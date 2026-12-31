# Xem booking thất bại

tags: api, get-booking-by-id, fail

// Muốn xem booking của khách thì phải có token, là mã nhận được khi đăng nhập admin.
// Token đã đăng xuất thì không dùng được nữa.
// Hệ thống không có booking 999999.
// Mã booking là một phần của URL (/api/booking/1), nên mã viết sai cũng là không tìm thấy booking.
// Theo source code, chỉ mã abc và -1 có kèm thông báo lỗi, các mã khác thì không.
// Status 403: không có quyền xem. Status 404: không tìm thấy booking. Status 405: gửi sai method.

## Khi không gửi token

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* lưu mã booking vừa nhận
* xem booking theo mã booking vừa nhận, không gửi token
* kiểm tra status bằng "403"
* kiểm tra không lộ thông tin khách

## Khi booking không tồn tại

* đăng nhập admin
* xem booking có mã "999999"
* kiểm tra status bằng "404"
* kiểm tra không lộ thông tin khách

## Khi mã booking không hợp lệ

* đăng nhập admin
* xem booking có mã "abc"
* kiểm tra status bằng "404"
* kiểm tra có thông báo lỗi
* kiểm tra không lộ thông tin khách
* xem booking có mã "0"
* kiểm tra status bằng "404"
* kiểm tra không lộ thông tin khách
* xem booking có mã "-1"
* kiểm tra status bằng "404"
* kiểm tra có thông báo lỗi
* kiểm tra không lộ thông tin khách

## Khi gửi sai method

// Lịch phòng chỉ có thêm booking tạo để thử. Lần gửi sai method không được tạo thêm booking nào.

* ghi lại lịch phòng "1"
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* lưu mã booking vừa nhận
* xem booking theo mã booking vừa nhận, gửi sai method "POST"
* kiểm tra status bằng "405"
* kiểm tra có thông báo lỗi
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-13"

## Khi token không hợp lệ

// Thử hai loại: token sai, và token của lần đăng nhập đã đăng xuất.
// Đặt phòng không cần đăng nhập, nên vẫn tạo được booking để thử.

* đăng nhập admin
* đăng xuất admin
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* lưu mã booking vừa nhận
* xem booking theo mã booking vừa nhận, gửi token sai
* kiểm tra status bằng "403"
* kiểm tra không lộ thông tin khách
* xem booking theo mã booking vừa nhận, gửi token đã đăng xuất
* kiểm tra status bằng "403"
* kiểm tra không lộ thông tin khách
