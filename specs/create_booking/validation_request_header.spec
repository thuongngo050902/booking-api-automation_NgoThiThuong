# Tạo booking thất bại (sai Content-Type hoặc method)

tags: api, create-booking, request-header, fail, R4

// Các trường hợp gửi sai cách, còn thông tin đặt phòng đều hợp lệ.
// Phần này kiểm tra cách phần mềm gửi dữ liệu, khách đặt phòng bình thường không gặp. Gửi đúng cách là:
// - Method, tức là loại request: POST
// - Content-Type, tức là dạng dữ liệu gửi lên: application/json

// Status 415: sai Content-Type. Status 405: sai method.

* ghi lại lịch phòng "1"

## Khi gửi sai Content-Type

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13", gửi sai Content-Type "text/plain"
* kiểm tra bị từ chối với status "415" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi gửi sai method

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13", gửi sai method "PUT"
* kiểm tra bị từ chối với status "405" và có thông báo lỗi, không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
