# Tạo booking thất bại

tags: api, create-booking, request-header, fail, R4

Các trường hợp gửi sai cách, còn thông tin đặt phòng đều hợp lệ. Gửi đúng cách là:

- Method, tức là loại yêu cầu: POST
- Content-Type, tức là dạng dữ liệu gửi lên: application/json

* ghi lại lịch phòng "1"

## Khi gửi sai Content-Type

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13", gửi sai Content-Type text/plain
* kiểm tra bị từ chối với status "415", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi gửi sai method

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13", gửi sai method PUT
* kiểm tra bị từ chối với status "405", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
