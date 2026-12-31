# Tra cứu phòng thất bại

tags: api, get-room, fail, R2

// Status 404: không tìm thấy phòng. Status 405: gửi sai method.
// Mã phòng nằm trong URL, nên mã viết sai cũng trả 404.
// Chỉ kiểm tra thông báo lỗi với mã abc và -1, vì theo source code, các mã khác không kèm thông báo lỗi.

## Khi phòng không tồn tại

* tra cứu phòng "999999"
* kiểm tra status bằng "404"
* kiểm tra không có thông tin phòng

## Khi mã phòng không hợp lệ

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
