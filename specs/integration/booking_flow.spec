# Integration test: dữ liệu khớp giữa các API

tags: integration, success, R2, R4

// Mỗi scenario gọi nhiều API và kiểm tra dữ liệu giữa các API khớp nhau.
// Hệ thống không trả về email và số điện thoại, nên hai thông tin này không so được.

## Xem booking thành công khi dùng mã booking vừa nhận được

* đăng nhập admin
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* lưu mã booking vừa nhận
* xem booking theo mã booking vừa nhận
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra thông tin booking giống lúc tạo

## Xem booking của phòng thành công khi phòng vừa có người đặt

* đăng nhập admin
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* lưu mã booking vừa nhận
* xem các booking của phòng "1"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có đúng một booking với mã vừa nhận, thông tin giống lúc tạo
* xem booking theo mã booking vừa nhận
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra thông tin booking giống lúc tạo

## Tra cứu lịch phòng thành công khi phòng vừa có người đặt

// Phòng 1 và phòng 2 đã có booking cũ. Khách đặt thêm phòng 1 rồi tra lại lịch: phòng 1 chỉ thêm những ngày mới, phòng 2 không đổi.

* phòng "1" đã có booking từ "2029-05-14" đến "2029-05-17"
* phòng "2" đã có booking từ "2029-05-14" đến "2029-05-17"
* ghi lại lịch phòng "1"
* ghi lại lịch phòng "2"
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-13"
* kiểm tra lịch phòng "2" giữ nguyên

## Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi khách vừa đặt phòng 1

* tra cứu danh sách phòng đã được đặt từ "2029-05-10" đến "2029-05-13"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách không có phòng "1"
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* tra cứu danh sách phòng đã được đặt từ "2029-05-10" đến "2029-05-13"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có phòng "1"

## Tạo booking thành công khi khách tra cứu thấy phòng 1 còn trống rồi đặt phòng đó

* tra cứu phòng "1"
* kiểm tra kết quả tra cứu thành công với status "200"
* ghi lại thông tin phòng vừa tra cứu
* ghi lại lịch phòng "1"
* tra cứu danh sách phòng đã được đặt từ "2029-05-10" đến "2029-05-13"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách không có phòng "1"
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra tạo booking thành công với status "201", có mã booking, thông tin trả về đúng như đã gửi
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-13"
* kiểm tra thông tin phòng "1" không đổi
