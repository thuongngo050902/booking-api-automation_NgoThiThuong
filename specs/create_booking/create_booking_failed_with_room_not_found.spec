# Tạo booking thất bại

tags: api, create-booking, room, fail, R2, R4

Nhóm: phòng không tồn tại.
Quy tắc R2: phòng phải tồn tại, và không nhận hai booking có chung đêm ở.
Quy tắc R4: bị từ chối thì không có booking mới, lịch phòng giữ nguyên.
Phòng 999999 không có trong hệ thống. Status 404 nghĩa là không tìm thấy phòng.
Lịch vẫn tra cứu được theo mã 999999, nên so lịch trước và sau khi gửi để biết có booking mới hay không.

## Khi phòng không tồn tại (TS039)

* ghi lại lịch phòng "999999"
* tạo booking cho phòng "999999" từ "2029-05-10" đến "2029-05-13"
* kiểm tra bị từ chối với status "404", không nhận được mã booking
* kiểm tra lịch phòng "999999" giữ nguyên
