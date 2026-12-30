# Tra cứu phòng thất bại

tags: api, get-room, fail, R2

Phòng 999999 không có trong hệ thống.

## Khi phòng không tồn tại

* tra cứu phòng "999999"
* kiểm tra status bằng "404"
* kiểm tra chỉ có thông báo lỗi, không có thông tin phòng

## Khi mã phòng không hợp lệ

* tra cứu phòng "abc"
* kiểm tra status bằng "404"
* kiểm tra chỉ có thông báo lỗi, không có thông tin phòng
* tra cứu phòng "0"
* kiểm tra status bằng "404"
* kiểm tra chỉ có thông báo lỗi, không có thông tin phòng
* tra cứu phòng "-1"
* kiểm tra status bằng "404"
* kiểm tra chỉ có thông báo lỗi, không có thông tin phòng

## Khi gửi sai method

* tra cứu phòng "1"
* ghi lại thông tin phòng vừa tra cứu
* tra cứu phòng "1", gửi sai method POST
* kiểm tra status bằng "405"
* kiểm tra thông tin phòng "1" không đổi
