# Tạo booking thất bại

tags: api, create-booking, conflict, fail, R1, R2, R4

Chỉ cần chung một đêm với booking cũ là trùng lịch.
Ngày trả phòng không tính là một đêm, nên booking cũ gồm các đêm 10 đến 14 tháng 5.

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"
* ghi lại lịch phòng "1"

## Khi ngày đặt trùng hoàn toàn với booking cũ

Trùng từ đêm 10 đến đêm 14 tháng 5.

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-15"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt trùng những đêm đầu của booking cũ

Trùng đêm 10 và đêm 11 tháng 5.

* tạo booking cho phòng "1" từ "2029-05-08" đến "2029-05-12"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt trùng những đêm cuối của booking cũ

Trùng đêm 13 và đêm 14 tháng 5.

* tạo booking cho phòng "1" từ "2029-05-13" đến "2029-05-17"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt nằm trong thời gian của booking cũ

* tạo booking lần lượt theo từng dòng

   |checkin   |checkout  |trường hợp           |
   |----------|----------|---------------------|
   |2029-05-11|2029-05-14|nằm giữa booking cũ  |
   |2029-05-10|2029-05-12|chung ngày nhận phòng|
   |2029-05-13|2029-05-15|chung ngày trả phòng |

* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt bao gồm toàn bộ thời gian của booking cũ

* tạo booking lần lượt theo từng dòng

   |checkin   |checkout  |trường hợp           |
   |----------|----------|---------------------|
   |2029-05-08|2029-05-17|dài hơn cả hai đầu   |
   |2029-05-10|2029-05-17|chung ngày nhận phòng|
   |2029-05-08|2029-05-15|chung ngày trả phòng |

* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt chỉ trùng 1 đêm với booking cũ

* tạo booking lần lượt theo từng dòng

   |checkin   |checkout  |trường hợp                   |
   |----------|----------|-----------------------------|
   |2029-05-08|2029-05-11|trùng đêm đầu của booking cũ |
   |2029-05-14|2029-05-17|trùng đêm cuối của booking cũ|

* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên

## Khi ngày đặt trùng với booking cũ và có gửi kèm mã booking cũ

Gửi kèm mã booking cũ vẫn là đặt mới, không phải sửa booking cũ.

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-15", gửi kèm mã booking cũ
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
