# Tra cứu danh sách phòng đã được đặt thấy phòng 1

tags: api, get-booking-unavailable, success, R2

Phòng có người đặt trong khoảng ngày tra cứu, dù chỉ một đêm, thì phải có trong danh sách.

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"

## Khi ngày tra cứu trùng hoàn toàn với booking

Booking: phòng 1, từ 10/05 đến 15/05.
Ngày tra cứu: từ 10/05 đến 15/05.
Đêm bị trùng: 10/05 đến 14/05.

* tra cứu danh sách phòng đã được đặt từ "2029-05-10" đến "2029-05-15"
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách có phòng "1"
* kiểm tra mã phòng trong danh sách đều là số

## Khi ngày tra cứu trùng những đêm đầu của booking

Booking: phòng 1, từ 10/05 đến 15/05.
Ngày tra cứu: từ 08/05 đến 12/05.
Đêm bị trùng: 10/05 và 11/05.

* tra cứu danh sách phòng đã được đặt từ "2029-05-08" đến "2029-05-12"
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách có phòng "1"

## Khi ngày tra cứu trùng những đêm cuối của booking

Booking: phòng 1, từ 10/05 đến 15/05.
Ngày tra cứu: từ 13/05 đến 17/05.
Đêm bị trùng: 13/05 và 14/05.

* tra cứu danh sách phòng đã được đặt từ "2029-05-13" đến "2029-05-17"
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách có phòng "1"

## Khi ngày tra cứu nằm trong thời gian của booking

Booking: phòng 1, từ 10/05 đến 15/05.
Ngày tra cứu: từ 11/05 đến 14/05.
Đêm bị trùng: 11/05 đến 13/05.

* tra cứu danh sách phòng đã được đặt từ "2029-05-11" đến "2029-05-14"
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách có phòng "1"

## Khi ngày tra cứu bao gồm toàn bộ thời gian của booking

Booking: phòng 1, từ 10/05 đến 15/05.
Ngày tra cứu: từ 08/05 đến 17/05.
Đêm bị trùng: 10/05 đến 14/05.

* tra cứu danh sách phòng đã được đặt từ "2029-05-08" đến "2029-05-17"
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách có phòng "1"

## Khi ngày tra cứu chỉ trùng 1 đêm với booking

Booking: phòng 1, từ 10/05 đến 15/05.
Đêm bị trùng: 10/05 ở lần đầu, 14/05 ở lần sau.

* tra cứu danh sách phòng đã được đặt từ "2029-05-08" đến "2029-05-11"
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách có phòng "1"
* tra cứu danh sách phòng đã được đặt từ "2029-05-14" đến "2029-05-17"
* kiểm tra kết quả tra cứu thành công
* kiểm tra danh sách có phòng "1"
