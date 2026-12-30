# Tra cứu danh sách phòng đã được đặt thấy phòng 1

Quy tắc R2: phòng phải tồn tại, và không nhận hai booking có chung đêm ở.
Vì vậy phòng có một đêm đã được đặt trong khoảng ngày tra cứu thì phải có trong danh sách.

tags: get-booking-unavailable, R2

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"

## Khi ngày tra cứu trùng những đêm đầu của booking (TS008)

tags: TS008

* tra cứu danh sách phòng đã được đặt từ "2029-05-08" đến "2029-05-12"
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách có phòng "1"

## Khi ngày tra cứu trùng những đêm cuối của booking (TS009)

tags: TS009

* tra cứu danh sách phòng đã được đặt từ "2029-05-13" đến "2029-05-17"
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách có phòng "1"

## Khi ngày tra cứu nằm trong thời gian của booking (TS010)

tags: TS010

* tra cứu danh sách phòng đã được đặt từ "2029-05-11" đến "2029-05-14"
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách có phòng "1"
