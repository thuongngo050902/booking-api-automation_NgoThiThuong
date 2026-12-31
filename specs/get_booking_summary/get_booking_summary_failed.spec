# Tra cứu lịch phòng thất bại

tags: api, get-booking-summary, fail

// Muốn tra cứu lịch phòng thì phải gửi mã phòng, bằng method GET.
// Status 400: mã phòng thiếu hoặc sai. Status 405: gửi sai method.

## Khi thiếu mã phòng

* tra cứu lịch phòng, không gửi mã phòng
* kiểm tra status bằng "400"
* kiểm tra có thông báo lỗi

## Khi mã phòng không phải là số

// BUG-09: mã phòng "abc" bị lỗi 500.

* tra cứu lịch phòng "abc"
* kiểm tra status bằng "400"
* kiểm tra có thông báo lỗi

## Khi gửi sai method

* ghi lại lịch phòng "1"
* tra cứu lịch phòng "1", gửi sai method "POST"
* kiểm tra status bằng "405"
* kiểm tra có thông báo lỗi
* kiểm tra lịch phòng "1" giữ nguyên
