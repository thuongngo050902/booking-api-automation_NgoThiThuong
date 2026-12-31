# Tra cứu danh sách phòng đã được đặt thất bại

tags: api, get-booking-unavailable, fail

// Muốn tra cứu thì phải gửi đủ ngày nhận phòng và ngày trả phòng, dạng YYYY-MM-DD, bằng method GET.
// Status 400: ngày thiếu hoặc sai. Status 405: gửi sai method.

## Khi thiếu ngày nhận phòng hoặc ngày trả phòng

* tra cứu danh sách phòng đã được đặt, chỉ gửi ngày trả phòng "2029-05-15"
* kiểm tra status bằng "400"
* kiểm tra có thông báo lỗi
* tra cứu danh sách phòng đã được đặt, chỉ gửi ngày nhận phòng "2029-05-10"
* kiểm tra status bằng "400"
* kiểm tra có thông báo lỗi

## Khi gửi sai method

* ghi lại lịch phòng "1"
* tra cứu danh sách phòng đã được đặt từ "2029-05-10" đến "2029-05-15", gửi sai method "POST"
* kiểm tra status bằng "405"
* kiểm tra có thông báo lỗi
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày sai định dạng

// BUG-10: ngày sai định dạng bị lỗi 500.
// Mỗi dòng trong bảng là một lần tra cứu, lần nào cũng phải báo lỗi.

* tra cứu danh sách phòng đã được đặt nhiều lần, mỗi dòng một cặp ngày

   |checkin   |checkout  |trường hợp                     |
   |----------|----------|-------------------------------|
   |abc       |2029-05-15|ngày nhận phòng là chữ         |
   |2029-13-45|2029-05-15|ngày nhận phòng không có thật  |
   |2029-05-10|abc       |ngày trả phòng là chữ          |
   |2029-05-10|2029-13-45|ngày trả phòng không có thật   |
   |10/05/2029|2029-05-15|ngày nhận phòng dạng DD/MM/YYYY|
   |2029-05-10|15/05/2029|ngày trả phòng dạng DD/MM/YYYY |

* kiểm tra status bằng "400"
* kiểm tra có thông báo lỗi
