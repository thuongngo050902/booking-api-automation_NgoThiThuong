# Integration test: dữ liệu khớp giữa các API

Mỗi scenario dùng nhiều API và kiểm tra dữ liệu giữa các API khớp nhau.
Quy tắc R4: đặt thành công thì thông tin được lưu đúng, lịch phòng có thêm những ngày vừa đặt.
Thông tin được so gồm phòng, tên, họ, đặt cọc, ngày nhận, ngày trả. Hệ thống không trả về email và số điện thoại nên không so được hai thông tin này.

tags: integration, R4

## Xem booking thành công khi dùng mã booking vừa nhận được (TS068)

tags: TS068, admin

* đăng nhập admin
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công và lưu mã booking
* xem booking theo mã booking vừa nhận
* kiểm tra kết quả tra cứu thành công
* kiểm tra thông tin booking giống lúc tạo

## Xem booking của phòng thành công khi phòng vừa có người đặt (TS069)

tags: TS069, admin

* đăng nhập admin
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công và lưu mã booking
* xem các booking của phòng "1"
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách có đúng một booking mang mã vừa nhận, thông tin giống lúc tạo
* xem booking theo mã booking vừa nhận
* kiểm tra thông tin booking giống lúc tạo

## Tra cứu lịch phòng thành công khi phòng vừa có người đặt (TS070)

tags: TS070, R2

* ghi lại lịch phòng "1"
* ghi lại lịch phòng "2"
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-13"
* kiểm tra lịch phòng "2" giữ nguyên

## Tra cứu danh sách phòng đã được đặt thấy phòng vừa đặt khi khách vừa đặt phòng thành công (TS071)

tags: TS071, R2

* tra cứu danh sách phòng đã được đặt từ "2029-05-10" đến "2029-05-13"
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách không có phòng "1"
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công
* tra cứu danh sách phòng đã được đặt từ "2029-05-10" đến "2029-05-13"
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách có phòng "1"

## Tạo booking thành công khi đặt phòng vừa tra cứu vào những ngày còn trống (TS097)

tags: TS097, R2, smoke

* tra cứu phòng "1"
* kiểm tra kết quả tra cứu thành công
* ghi lại thông tin phòng vừa tra cứu
* ghi lại lịch phòng "1"
* tra cứu danh sách phòng đã được đặt từ "2029-05-10" đến "2029-05-13"
* kiểm tra danh sách không có phòng "1"
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-13"
* kiểm tra thông tin phòng "1" không đổi
