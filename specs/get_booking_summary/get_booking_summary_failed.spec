# Tra cứu lịch phòng thất bại

tags: api, get-booking-summary, fail

Muốn tra cứu lịch phòng thì phải gửi mã phòng, bằng method GET.

## Khi thiếu mã phòng

* tra cứu lịch phòng, không gửi mã phòng
* kiểm tra status bằng "400"
* kiểm tra có thông báo lỗi

## Khi gửi sai method

* ghi lại lịch phòng "1"
* tra cứu lịch phòng "1", gửi sai method POST
* kiểm tra status bằng "405"
* kiểm tra lịch phòng "1" giữ nguyên
