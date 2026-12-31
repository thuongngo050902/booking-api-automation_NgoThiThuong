# Tra cứu lịch phòng thành công

tags: api, get-booking-summary, success, R2

// Lịch phòng chỉ cho biết ngày nào đã có người đặt, không cho biết ai đặt.

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-13"

## Khi phòng đã có người đặt

* tra cứu lịch phòng "1"
* kiểm tra kết quả tra cứu thành công với status "200"
* kiểm tra lịch vừa tra cứu có khoảng ngày "2029-05-10" đến "2029-05-13"
* kiểm tra không lộ thông tin khách
