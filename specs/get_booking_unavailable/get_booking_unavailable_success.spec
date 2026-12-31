# Tra cứu danh sách phòng đã được đặt thấy phòng 1

tags: api, get-booking-unavailable, success, R2

Chỉ cần trùng một đêm là phòng phải có trong danh sách. Ngày trả phòng không tính là một đêm, nên booking gồm các đêm 10 đến 14 tháng 5.

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"

## Khi ngày tra cứu trùng hoàn toàn với booking

Trùng từ đêm 10 đến đêm 14 tháng 5.

* tra cứu danh sách phòng đã được đặt từ "2029-05-10" đến "2029-05-15"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có phòng "1"
* kiểm tra mã phòng trong danh sách đều là số

## Khi ngày tra cứu trùng những đêm đầu của booking

Trùng đêm 10 và đêm 11 tháng 5.

* tra cứu danh sách phòng đã được đặt từ "2029-05-08" đến "2029-05-12"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có phòng "1"

## Khi ngày tra cứu trùng những đêm cuối của booking

Trùng đêm 13 và đêm 14 tháng 5.

* tra cứu danh sách phòng đã được đặt từ "2029-05-13" đến "2029-05-17"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có phòng "1"

## Khi ngày tra cứu nằm trong thời gian của booking

Trùng từ đêm 11 đến đêm 13 tháng 5.

* tra cứu danh sách phòng đã được đặt từ "2029-05-11" đến "2029-05-14"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có phòng "1"

## Khi ngày tra cứu bao gồm toàn bộ thời gian của booking

Trùng từ đêm 10 đến đêm 14 tháng 5.

* tra cứu danh sách phòng đã được đặt từ "2029-05-08" đến "2029-05-17"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có phòng "1"

## Khi ngày tra cứu chỉ trùng 1 đêm với booking

Lần đầu trùng đêm 10, lần sau trùng đêm 14 tháng 5.

* tra cứu danh sách phòng đã được đặt từ "2029-05-08" đến "2029-05-11"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có phòng "1"
* tra cứu danh sách phòng đã được đặt từ "2029-05-14" đến "2029-05-17"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách có phòng "1"
