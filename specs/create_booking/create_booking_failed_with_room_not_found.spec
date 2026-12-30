# Tạo booking thất bại

tags: api, create-booking, room, fail, R2, R4

Phòng 999999 không có trong hệ thống nên không đặt được.
Lịch phòng 999999 vẫn tra cứu được, nhờ đó biết có booking mới hay không.

## Khi phòng không tồn tại

* ghi lại lịch phòng "999999"
* tạo booking cho phòng "999999" từ "2029-05-10" đến "2029-05-13"
* kiểm tra bị từ chối với status "404", không nhận được mã booking
* kiểm tra lịch phòng "999999" giữ nguyên
