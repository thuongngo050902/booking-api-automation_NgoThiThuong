# Tra cứu phòng thất bại

tags: api, get-room, fail, R2

// Phòng 999999 không có trong hệ thống.
// Mã phòng là một phần của URL (/api/room/1), nên mã viết sai cũng là không tìm thấy phòng.
// Theo source code, chỉ mã abc và -1 có kèm thông báo lỗi, các mã khác thì không.
// Status 404: không tìm thấy phòng. Status 405: gửi sai method.

## Khi phòng không tồn tại

// BUG-08: tra cứu phòng 999999 bị lỗi 500.

* tra cứu phòng "999999"
* kiểm tra status bằng "404"
* kiểm tra không có thông tin phòng

## Khi mã phòng không hợp lệ

// BUG-08: tra cứu phòng 0 bị lỗi 500.

* tra cứu phòng "abc"
* kiểm tra status bằng "404"
* kiểm tra có thông báo lỗi
* kiểm tra không có thông tin phòng
* tra cứu phòng "0"
* kiểm tra status bằng "404"
* kiểm tra không có thông tin phòng
* tra cứu phòng "-1"
* kiểm tra status bằng "404"
* kiểm tra có thông báo lỗi
* kiểm tra không có thông tin phòng

## Khi gửi sai method

* tra cứu phòng "1"
* kiểm tra kết quả tra cứu thành công với status "200"
* ghi lại thông tin phòng vừa tra cứu
* tra cứu phòng "1", gửi sai method "POST"
* kiểm tra status bằng "405"
* kiểm tra có thông báo lỗi
* kiểm tra thông tin phòng "1" không đổi
