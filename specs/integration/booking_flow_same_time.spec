# Tạo booking chỉ thành công cho một khách

tags: integration, conflict, R2, R4

// Thử 3 lần với 3 khoảng ngày khác nhau.

## Khi hai khách cùng đặt một phòng cùng lúc

* ghi lại lịch phòng "1"
* hai khách cùng lúc đặt phòng "1" từ "2029-05-10" đến "2029-05-12"
* kiểm tra chỉ một khách đặt được với status "201", khách còn lại bị từ chối với status "409"
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-10" đến "2029-05-12"

* ghi lại lịch phòng "1"
* hai khách cùng lúc đặt phòng "1" từ "2029-05-12" đến "2029-05-14"
* kiểm tra chỉ một khách đặt được với status "201", khách còn lại bị từ chối với status "409"
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-12" đến "2029-05-14"

* ghi lại lịch phòng "1"
* hai khách cùng lúc đặt phòng "1" từ "2029-05-14" đến "2029-05-16"
* kiểm tra chỉ một khách đặt được với status "201", khách còn lại bị từ chối với status "409"
* kiểm tra lịch phòng "1" chỉ thêm khoảng ngày "2029-05-14" đến "2029-05-16"
