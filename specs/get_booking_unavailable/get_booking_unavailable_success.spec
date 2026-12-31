# Tra cứu danh sách phòng đã được đặt thấy phòng 1

tags: api, get-booking-unavailable, success, R2

// Phòng có người đặt trong khoảng ngày tra cứu, dù chỉ một đêm, thì phải có trong danh sách.

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"

## Khi ngày tra cứu trùng hoàn toàn với booking

// Booking: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Ngày tra cứu: từ ngày 10 đến ngày 15 tháng 5.
// Đêm bị trùng: từ ngày 10 đến ngày 14 tháng 5.

* tra cứu danh sách phòng đã được đặt từ "2029-05-10" đến "2029-05-15"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có phòng "1"
* kiểm tra mã phòng trong danh sách đều là số

## Khi ngày tra cứu trùng những đêm đầu của booking

// BUG-03: danh sách bị sót phòng khi ngày tra cứu chỉ trùng một phần booking.
// Booking: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Ngày tra cứu: từ ngày 8 đến ngày 12 tháng 5.
// Đêm bị trùng: ngày 10 và ngày 11 tháng 5.

* tra cứu danh sách phòng đã được đặt từ "2029-05-08" đến "2029-05-12"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có phòng "1"

## Khi ngày tra cứu trùng những đêm cuối của booking

// BUG-03: danh sách bị sót phòng khi ngày tra cứu chỉ trùng một phần booking.
// Booking: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Ngày tra cứu: từ ngày 13 đến ngày 17 tháng 5.
// Đêm bị trùng: ngày 13 và ngày 14 tháng 5.

* tra cứu danh sách phòng đã được đặt từ "2029-05-13" đến "2029-05-17"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có phòng "1"

## Khi ngày tra cứu nằm trong thời gian của booking

// BUG-03: danh sách bị sót phòng khi ngày tra cứu chỉ trùng một phần booking.
// Booking: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Ngày tra cứu: từ ngày 11 đến ngày 14 tháng 5.
// Đêm bị trùng: từ ngày 11 đến ngày 13 tháng 5.

* tra cứu danh sách phòng đã được đặt từ "2029-05-11" đến "2029-05-14"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có phòng "1"

## Khi ngày tra cứu bao gồm toàn bộ thời gian của booking

// Booking: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Ngày tra cứu: từ ngày 8 đến ngày 17 tháng 5.
// Đêm bị trùng: từ ngày 10 đến ngày 14 tháng 5.

* tra cứu danh sách phòng đã được đặt từ "2029-05-08" đến "2029-05-17"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có phòng "1"

## Khi ngày tra cứu chỉ trùng 1 đêm với booking

// BUG-03: danh sách bị sót phòng khi ngày tra cứu chỉ trùng một phần booking.
// Booking: phòng 1, từ ngày 10 đến ngày 15 tháng 5.
// Đêm bị trùng: ngày 10 tháng 5 ở lần đầu, ngày 14 tháng 5 ở lần sau.

* tra cứu danh sách phòng đã được đặt từ "2029-05-08" đến "2029-05-11"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có phòng "1"
* tra cứu danh sách phòng đã được đặt từ "2029-05-14" đến "2029-05-17"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có phòng "1"
