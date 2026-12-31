# Tạo booking thất bại

tags: api, create-booking, request-header, fail, R4

// Status 415: sai Content-Type, phải là application/json. Status 405: sai method, phải là POST.

* ghi lại lịch phòng "1"

## Khi gửi sai Content-Type

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13", gửi sai Content-Type "text/plain"
* kiểm tra bị từ chối với status "415" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi gửi sai method

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13", gửi sai method "PUT"
* kiểm tra bị từ chối với status "405" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
