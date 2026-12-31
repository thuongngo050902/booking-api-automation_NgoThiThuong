# Tạo booking thất bại (khách khác vừa đặt)

tags: integration, fail, R2, R4

// Lúc khách tra cứu thì phòng còn trống, nhưng khách khác đặt trước.
// Hệ thống kiểm tra lịch phòng lúc tạo booking, nên khách đặt sau phải bị từ chối.

## Khi phòng vừa được khách khác đặt trong những ngày đó

* tra cứu danh sách phòng đã được đặt từ "2029-05-10" đến "2029-05-13"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra danh sách không có phòng "1"
* khách khác đặt phòng "1" từ "2029-05-10" đến "2029-05-13"
* ghi lại lịch phòng "1"
* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
