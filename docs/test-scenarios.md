# Danh sách 91 Test Scenario tuần 3

79 scenario đã tự động hóa, 12 scenario chưa.

Cột Mã và Test Scenario lấy từ bài tuần 3. Cột Tên trong spec là dòng `##` của scenario đó trong file spec.

## Tra cứu phòng (4/4)

| Mã | Test Scenario | Tên trong spec | Kết quả | File spec, hoặc lý do chưa tự động hóa |
|---|---|---|---|---|
| TS001 | Tra cứu phòng thành công khi phòng tồn tại | Khi phòng tồn tại | Pass | [get_room_success.spec](../specs/get_room/get_room_success.spec) |
| TS002 | Tra cứu phòng thất bại khi phòng không tồn tại | Khi phòng không tồn tại | Fail (BUG-08) | [get_room_failed.spec](../specs/get_room/get_room_failed.spec) |
| TS003 | Tra cứu phòng thất bại khi mã phòng không hợp lệ | Khi mã phòng không hợp lệ | Fail (BUG-08) | [get_room_failed.spec](../specs/get_room/get_room_failed.spec) |
| TS077 | Tra cứu phòng thất bại khi gửi sai method | Khi gửi sai method | Pass | [get_room_failed.spec](../specs/get_room/get_room_failed.spec) |

## Tra cứu lịch phòng (3/6)

| Mã | Test Scenario | Tên trong spec | Kết quả | File spec, hoặc lý do chưa tự động hóa |
|---|---|---|---|---|
| TS004 | Tra cứu lịch phòng thành công khi phòng đã có người đặt | Khi phòng đã có người đặt | Pass | [get_booking_summary_success.spec](../specs/get_booking_summary/get_booking_summary_success.spec) |
| TS005 | Tra cứu lịch phòng thành công khi phòng chưa có ai đặt | | Chưa làm | Phòng 1, 2, 3 trên trang đều đã có booking của người khác. Muốn chạy phải tạo thêm phòng trên trang dùng chung |
| TS006 | Tra cứu lịch phòng thất bại khi thiếu mã phòng | Khi thiếu mã phòng | Pass | [get_booking_summary_failed.spec](../specs/get_booking_summary/get_booking_summary_failed.spec) |
| TS078 | Tra cứu lịch phòng thất bại khi mã phòng không hợp lệ | | Chưa làm | Swagger chưa quy định kết quả khi mã phòng là abc, 0, -1 |
| TS079 | Tra cứu lịch phòng không thấy ngày nào được đặt khi phòng không tồn tại | | Chưa làm | Đề và Swagger chưa quy định kết quả khi phòng không tồn tại |
| TS080 | Tra cứu lịch phòng thất bại khi gửi sai method | Khi gửi sai method | Pass | [get_booking_summary_failed.spec](../specs/get_booking_summary/get_booking_summary_failed.spec) |

## Tra cứu phòng đã được đặt (13/15)

| Mã | Test Scenario | Tên trong spec | Kết quả | File spec, hoặc lý do chưa tự động hóa |
|---|---|---|---|---|
| TS007 | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu trùng hoàn toàn với booking | Khi ngày tra cứu trùng hoàn toàn với booking | Pass | [get_booking_unavailable_success.spec](../specs/get_booking_unavailable/get_booking_unavailable_success.spec) |
| TS008 | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu trùng những đêm đầu của booking | Khi ngày tra cứu trùng những đêm đầu của booking | Fail (BUG-03) | [get_booking_unavailable_success.spec](../specs/get_booking_unavailable/get_booking_unavailable_success.spec) |
| TS009 | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu trùng những đêm cuối của booking | Khi ngày tra cứu trùng những đêm cuối của booking | Fail (BUG-03) | [get_booking_unavailable_success.spec](../specs/get_booking_unavailable/get_booking_unavailable_success.spec) |
| TS010 | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu nằm trong thời gian của booking | Khi ngày tra cứu nằm trong thời gian của booking | Fail (BUG-03) | [get_booking_unavailable_success.spec](../specs/get_booking_unavailable/get_booking_unavailable_success.spec) |
| TS011 | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu bao gồm toàn bộ thời gian của booking | Khi ngày tra cứu bao gồm toàn bộ thời gian của booking | Pass | [get_booking_unavailable_success.spec](../specs/get_booking_unavailable/get_booking_unavailable_success.spec) |
| TS012 | Tra cứu danh sách phòng đã được đặt không thấy phòng 1 khi ngày trả trùng ngày nhận của booking | Khi ngày trả phòng trùng ngày nhận phòng của booking | Pass | [get_booking_unavailable_success_beside_old_booking.spec](../specs/get_booking_unavailable/get_booking_unavailable_success_beside_old_booking.spec) |
| TS013 | Tra cứu danh sách phòng đã được đặt không thấy phòng 1 khi ngày nhận trùng ngày trả của booking | Khi ngày nhận phòng trùng ngày trả phòng của booking | Pass | [get_booking_unavailable_success_beside_old_booking.spec](../specs/get_booking_unavailable/get_booking_unavailable_success_beside_old_booking.spec) |
| TS014 | Tra cứu danh sách phòng đã được đặt thất bại khi thiếu ngày nhận hoặc ngày trả | Khi thiếu ngày nhận phòng hoặc ngày trả phòng | Pass | [get_booking_unavailable_failed.spec](../specs/get_booking_unavailable/get_booking_unavailable_failed.spec) |
| TS015 | Tra cứu danh sách phòng đã được đặt thất bại khi ngày sai định dạng | Khi ngày sai định dạng | Fail (BUG-10) | [get_booking_unavailable_failed.spec](../specs/get_booking_unavailable/get_booking_unavailable_failed.spec) |
| TS016 | Tra cứu danh sách phòng đã được đặt thất bại khi ngày trả trùng ngày nhận | | Chưa làm | R1 nói về đặt phòng, chưa nói tra cứu với ngày như vậy thì xử lý thế nào |
| TS017 | Tra cứu danh sách phòng đã được đặt thất bại khi ngày trả trước ngày nhận | | Chưa làm | R1 nói về đặt phòng, chưa nói tra cứu với ngày như vậy thì xử lý thế nào |
| TS081 | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu chỉ trùng 1 đêm với booking | Khi ngày tra cứu chỉ trùng 1 đêm với booking | Fail (BUG-03) | [get_booking_unavailable_success.spec](../specs/get_booking_unavailable/get_booking_unavailable_success.spec) |
| TS082 | Tra cứu danh sách phòng đã được đặt không thấy phòng nào khi chưa có ai đặt phòng trong những ngày đó | Khi chưa có ai đặt phòng trong những ngày đó | Pass | [get_booking_unavailable_success_no_room.spec](../specs/get_booking_unavailable/get_booking_unavailable_success_no_room.spec) |
| TS083 | Tra cứu danh sách phòng đã được đặt thấy đủ các phòng khi có nhiều phòng được đặt trong những ngày đó | Khi có nhiều phòng được đặt trong những ngày đó | Pass | [get_booking_unavailable_success_many_rooms.spec](../specs/get_booking_unavailable/get_booking_unavailable_success_many_rooms.spec) |
| TS084 | Tra cứu danh sách phòng đã được đặt thất bại khi gửi sai method | Khi gửi sai method | Pass | [get_booking_unavailable_failed.spec](../specs/get_booking_unavailable/get_booking_unavailable_failed.spec) |

## Tạo booking (42/42)

| Mã | Test Scenario | Tên trong spec | Kết quả | File spec, hoặc lý do chưa tự động hóa |
|---|---|---|---|---|
| TS018 | Tạo booking thành công khi thông tin đặt phòng đầy đủ và hợp lệ | Khi thông tin đặt phòng đầy đủ và hợp lệ | Pass | [create_booking_success.spec](../specs/create_booking/create_booking_success.spec) |
| TS019 | Tạo booking thành công khi tên, họ, số điện thoại ngắn nhất được phép | Khi tên, họ, số điện thoại ngắn nhất được phép | Pass | [create_booking_success.spec](../specs/create_booking/create_booking_success.spec) |
| TS020 | Tạo booking thành công khi tên, họ, số điện thoại dài nhất được phép | Khi tên, họ, số điện thoại dài nhất được phép | Pass | [create_booking_success.spec](../specs/create_booking/create_booking_success.spec) |
| TS021 | Tạo booking thất bại khi thiếu hoặc để trống tên | Khi thiếu hoặc để trống tên | Pass | [create_booking_failed_with_invalid_guest.spec](../specs/create_booking/create_booking_failed_with_invalid_guest.spec) |
| TS022 | Tạo booking thất bại khi thiếu hoặc để trống họ | Khi thiếu hoặc để trống họ | Pass | [create_booking_failed_with_invalid_guest.spec](../specs/create_booking/create_booking_failed_with_invalid_guest.spec) |
| TS023 | Tạo booking thất bại khi thiếu hoặc để trống email | Khi thiếu hoặc để trống email | Fail (BUG-05) | [create_booking_failed_with_invalid_guest.spec](../specs/create_booking/create_booking_failed_with_invalid_guest.spec) |
| TS024 | Tạo booking thất bại khi thiếu hoặc để trống số điện thoại | Khi thiếu hoặc để trống số điện thoại | Fail (BUG-05) | [create_booking_failed_with_invalid_guest.spec](../specs/create_booking/create_booking_failed_with_invalid_guest.spec) |
| TS025 | Tạo booking thất bại khi tên, họ hoặc số điện thoại quá ngắn | Khi tên, họ hoặc số điện thoại quá ngắn | Pass | [create_booking_failed_with_invalid_guest.spec](../specs/create_booking/create_booking_failed_with_invalid_guest.spec) |
| TS026 | Tạo booking thất bại khi tên, họ hoặc số điện thoại quá dài | Khi tên, họ hoặc số điện thoại quá dài | Pass | [create_booking_failed_with_invalid_guest.spec](../specs/create_booking/create_booking_failed_with_invalid_guest.spec) |
| TS027 | Tạo booking thất bại khi email sai định dạng | Khi email sai định dạng | Pass | [create_booking_failed_with_invalid_guest.spec](../specs/create_booking/create_booking_failed_with_invalid_guest.spec) |
| TS028 | Tạo booking thành công khi khách đã cọc hoặc chưa cọc | Khi khách đã cọc hoặc chưa cọc | Pass | [create_booking_success.spec](../specs/create_booking/create_booking_success.spec) |
| TS029 | Tạo booking thất bại khi thiếu thông tin đặt cọc | Khi thiếu thông tin đặt cọc | Fail (BUG-06) | [validation_request_body.spec](../specs/create_booking/validation_request_body.spec) |
| TS030 | Tạo booking thất bại khi thông tin đặt cọc không hợp lệ | Khi thông tin đặt cọc không hợp lệ | Fail (BUG-06) | [validation_request_body.spec](../specs/create_booking/validation_request_body.spec) |
| TS031 | Tạo booking thành công khi khách ở 1 đêm | Khi khách ở 1 đêm | Pass | [create_booking_success.spec](../specs/create_booking/create_booking_success.spec) |
| TS032 | Tạo booking thành công khi khách ở nhiều đêm | Khi khách ở nhiều đêm | Pass | [create_booking_success.spec](../specs/create_booking/create_booking_success.spec) |
| TS033 | Tạo booking thất bại khi thiếu ngày nhận | Khi thiếu ngày nhận phòng | Pass | [create_booking_failed_with_invalid_dates.spec](../specs/create_booking/create_booking_failed_with_invalid_dates.spec) |
| TS034 | Tạo booking thất bại khi thiếu ngày trả | Khi thiếu ngày trả phòng | Pass | [create_booking_failed_with_invalid_dates.spec](../specs/create_booking/create_booking_failed_with_invalid_dates.spec) |
| TS035 | Tạo booking thất bại khi ngày sai định dạng | Khi ngày sai định dạng | Pass | [create_booking_failed_with_invalid_dates.spec](../specs/create_booking/create_booking_failed_with_invalid_dates.spec) |
| TS036 | Tạo booking thất bại khi ngày trả trùng ngày nhận | Khi ngày trả phòng trùng ngày nhận phòng | Pass | [create_booking_failed_with_invalid_dates.spec](../specs/create_booking/create_booking_failed_with_invalid_dates.spec) |
| TS037 | Tạo booking thất bại khi ngày trả trước ngày nhận | Khi ngày trả phòng trước ngày nhận phòng | Pass | [create_booking_failed_with_invalid_dates.spec](../specs/create_booking/create_booking_failed_with_invalid_dates.spec) |
| TS038 | Tạo booking thất bại khi ngày nhận phòng đã qua | Khi ngày nhận phòng đã qua | Fail (BUG-13) | [create_booking_failed_with_invalid_dates.spec](../specs/create_booking/create_booking_failed_with_invalid_dates.spec) |
| TS039 | Tạo booking thất bại khi phòng không tồn tại | Khi phòng không tồn tại | Fail (BUG-02) | [create_booking_failed_with_room_not_found.spec](../specs/create_booking/create_booking_failed_with_room_not_found.spec) |
| TS040 | Tạo booking thất bại khi thiếu mã phòng | Khi thiếu mã phòng | Pass | [validation_request_body.spec](../specs/create_booking/validation_request_body.spec) |
| TS041 | Tạo booking thất bại khi mã phòng không hợp lệ | Khi mã phòng không hợp lệ | Pass | [validation_request_body.spec](../specs/create_booking/validation_request_body.spec) |
| TS042 | Tạo booking thành công khi nhận phòng đúng ngày booking cũ trả phòng | Khi nhận phòng đúng ngày booking cũ trả phòng | Pass | [create_booking_success_beside_old_booking.spec](../specs/create_booking/create_booking_success_beside_old_booking.spec) |
| TS043 | Tạo booking thành công khi trả phòng đúng ngày booking cũ nhận phòng | Khi trả phòng đúng ngày booking cũ nhận phòng | Fail (BUG-04) | [create_booking_success_beside_old_booking.spec](../specs/create_booking/create_booking_success_beside_old_booking.spec) |
| TS044 | Tạo booking thành công khi trùng ngày với booking cũ nhưng khác phòng | Khi ngày đặt trùng với booking cũ nhưng khác phòng | Pass | [create_booking_success_beside_old_booking.spec](../specs/create_booking/create_booking_success_beside_old_booking.spec) |
| TS045 | Tạo booking thất bại khi trùng hoàn toàn với booking cũ | Khi ngày đặt trùng hoàn toàn với booking cũ | Pass | [create_booking_failed_with_date_conflict.spec](../specs/create_booking/create_booking_failed_with_date_conflict.spec) |
| TS046 | Tạo booking thất bại khi trùng những đêm đầu của booking cũ | Khi ngày đặt trùng những đêm đầu của booking cũ | Pass | [create_booking_failed_with_date_conflict.spec](../specs/create_booking/create_booking_failed_with_date_conflict.spec) |
| TS047 | Tạo booking thất bại khi trùng những đêm cuối của booking cũ | Khi ngày đặt trùng những đêm cuối của booking cũ | Pass | [create_booking_failed_with_date_conflict.spec](../specs/create_booking/create_booking_failed_with_date_conflict.spec) |
| TS048 | Tạo booking thất bại khi ngày đặt nằm trong thời gian của booking cũ | Khi ngày đặt nằm trong thời gian của booking cũ | Pass | [create_booking_failed_with_date_conflict.spec](../specs/create_booking/create_booking_failed_with_date_conflict.spec) |
| TS049 | Tạo booking thất bại khi ngày đặt bao gồm toàn bộ thời gian của booking cũ | Khi ngày đặt bao gồm toàn bộ thời gian của booking cũ | Pass | [create_booking_failed_with_date_conflict.spec](../specs/create_booking/create_booking_failed_with_date_conflict.spec) |
| TS050 | Tạo booking thất bại khi body trống | Khi body trống | Pass | [validation_request_body.spec](../specs/create_booking/validation_request_body.spec) |
| TS051 | Tạo booking thất bại khi body không đúng định dạng JSON | Khi body không đúng định dạng JSON | Pass | [validation_request_body.spec](../specs/create_booking/validation_request_body.spec) |
| TS052 | Tạo booking thất bại khi gửi sai Content-Type | Khi gửi sai Content-Type | Pass | [validation_request_header.spec](../specs/create_booking/validation_request_header.spec) |
| TS053 | Tạo booking thất bại khi gửi sai method | Khi gửi sai method | Pass | [validation_request_header.spec](../specs/create_booking/validation_request_header.spec) |
| TS085 | Tạo booking thành công khi tên, họ có dấu tiếng Việt | Khi tên, họ có dấu tiếng Việt | Pass | [create_booking_success.spec](../specs/create_booking/create_booking_success.spec) |
| TS086 | Tạo booking thất bại khi tên hoặc họ chỉ có khoảng trắng | Khi tên hoặc họ chỉ có khoảng trắng | Pass | [create_booking_failed_with_invalid_guest.spec](../specs/create_booking/create_booking_failed_with_invalid_guest.spec) |
| TS087 | Tạo booking thất bại khi thông tin khách hoặc ngày lưu trú sai kiểu dữ liệu | Khi thông tin khách hoặc ngày lưu trú sai kiểu dữ liệu | Fail (BUG-07) | [validation_request_body.spec](../specs/create_booking/validation_request_body.spec) |
| TS088 | Tạo booking thất bại khi thiếu cả ngày nhận và ngày trả | Khi thiếu cả ngày nhận phòng và ngày trả phòng | Fail (BUG-11) | [create_booking_failed_with_invalid_dates.spec](../specs/create_booking/create_booking_failed_with_invalid_dates.spec) |
| TS089 | Tạo booking thất bại khi chỉ trùng 1 đêm với booking cũ | Khi ngày đặt chỉ trùng 1 đêm với booking cũ | Pass | [create_booking_failed_with_date_conflict.spec](../specs/create_booking/create_booking_failed_with_date_conflict.spec) |
| TS090 | Tạo booking thất bại khi trùng lịch và gửi kèm mã booking cũ | Khi ngày đặt trùng với booking cũ và request có mã booking cũ | Fail (BUG-01) | [create_booking_failed_with_date_conflict.spec](../specs/create_booking/create_booking_failed_with_date_conflict.spec) |

## Xem booking (6/6)

| Mã | Test Scenario | Tên trong spec | Kết quả | File spec, hoặc lý do chưa tự động hóa |
|---|---|---|---|---|
| TS054 | Xem booking thành công khi có token admin và booking tồn tại | Khi có token admin và booking tồn tại | Pass | [get_booking_by_id_success.spec](../specs/get_booking_by_id/get_booking_by_id_success.spec) |
| TS055 | Xem booking thất bại khi không gửi token | Khi không gửi token | Pass | [get_booking_by_id_failed.spec](../specs/get_booking_by_id/get_booking_by_id_failed.spec) |
| TS056 | Xem booking thất bại khi token không hợp lệ | Khi token không hợp lệ | Pass | [get_booking_by_id_failed.spec](../specs/get_booking_by_id/get_booking_by_id_failed.spec) |
| TS057 | Xem booking thất bại khi booking không tồn tại | Khi booking không tồn tại | Pass | [get_booking_by_id_failed.spec](../specs/get_booking_by_id/get_booking_by_id_failed.spec) |
| TS091 | Xem booking thất bại khi mã booking không hợp lệ | Khi mã booking không hợp lệ | Pass | [get_booking_by_id_failed.spec](../specs/get_booking_by_id/get_booking_by_id_failed.spec) |
| TS092 | Xem booking thất bại khi gửi sai method | Khi gửi sai method | Pass | [get_booking_by_id_failed.spec](../specs/get_booking_by_id/get_booking_by_id_failed.spec) |

## Xem booking của phòng (4/7)

| Mã | Test Scenario | Tên trong spec | Kết quả | File spec, hoặc lý do chưa tự động hóa |
|---|---|---|---|---|
| TS058 | Xem booking của phòng thành công khi có token admin và phòng đã có người đặt | Khi có token admin và phòng đã có người đặt | Pass | [get_booking_by_room_success.spec](../specs/get_booking_by_room/get_booking_by_room_success.spec) |
| TS059 | Xem booking của phòng thành công khi có token admin và phòng chưa có ai đặt | | Chưa làm | Phòng 1, 2, 3 trên trang đều đã có booking của người khác. Muốn chạy phải tạo thêm phòng trên trang dùng chung |
| TS060 | Xem booking của phòng thất bại khi không gửi token | Khi không gửi token | Pass | [get_booking_by_room_failed.spec](../specs/get_booking_by_room/get_booking_by_room_failed.spec) |
| TS061 | Xem booking của phòng thất bại khi token không hợp lệ | Khi token không hợp lệ | Pass | [get_booking_by_room_failed.spec](../specs/get_booking_by_room/get_booking_by_room_failed.spec) |
| TS093 | Xem booking của tất cả phòng thành công khi có token admin và không gửi mã phòng | Khi có token admin và không gửi mã phòng | Pass | [get_booking_all_rooms_success.spec](../specs/get_booking_by_room/get_booking_all_rooms_success.spec) |
| TS094 | Xem booking của phòng không thấy booking nào khi phòng không tồn tại | | Chưa làm | Đề và Swagger chưa quy định kết quả khi phòng không tồn tại |
| TS095 | Xem booking của phòng thất bại khi mã phòng không hợp lệ | | Chưa làm | Swagger chưa quy định kết quả khi mã phòng là abc, 0, -1 |

## Integration test (7/11)

| Mã | Test Scenario | Tên trong spec | Kết quả | File spec, hoặc lý do chưa tự động hóa |
|---|---|---|---|---|
| TS068 | Xem booking thành công khi dùng mã booking vừa nhận được | Xem booking thành công khi dùng mã booking vừa nhận được | Pass | [booking_flow.spec](../specs/integration/booking_flow.spec) |
| TS069 | Xem booking của phòng thành công khi phòng vừa có người đặt | Xem booking của phòng thành công khi phòng vừa có người đặt | Pass | [booking_flow.spec](../specs/integration/booking_flow.spec) |
| TS070 | Tra cứu lịch phòng thành công khi phòng vừa có người đặt | Tra cứu lịch phòng thành công khi phòng vừa có người đặt | Pass | [booking_flow.spec](../specs/integration/booking_flow.spec) |
| TS071 | Tra cứu danh sách phòng đã được đặt thấy phòng vừa đặt khi khách vừa đặt phòng thành công | Tra cứu danh sách phòng đã được đặt thấy phòng vừa đặt khi khách vừa đặt phòng thành công | Pass | [booking_flow.spec](../specs/integration/booking_flow.spec) |
| TS072 | Tạo booking thất bại khi phòng vừa được khách khác đặt trong những ngày đó | Khi phòng vừa được khách khác đặt trong những ngày đó | Pass | [booking_flow_failed_room_taken.spec](../specs/integration/booking_flow_failed_room_taken.spec) |
| TS073 | Tạo booking thất bại và lịch phòng giữ nguyên khi thông tin khách không hợp lệ | | Chưa làm | Phần gọi API giống TS027. Phần khác là kiểm database, em không có quyền truy cập |
| TS074 | Tạo booking thất bại và lịch phòng giữ nguyên khi ngày nhận, ngày trả không hợp lệ | | Chưa làm | Phần gọi API giống TS037. Phần khác là kiểm database, em không có quyền truy cập |
| TS075 | Tạo booking thất bại và lịch phòng giữ nguyên khi phòng bị trùng lịch | | Chưa làm | Phần gọi API giống TS045. Phần khác là kiểm database, em không có quyền truy cập |
| TS076 | Tạo booking chỉ thành công cho một khách khi hai khách cùng đặt một phòng cùng lúc | | Chưa làm | Hai request có thể tới lệch nhau, nên Pass vẫn chưa chứng minh được hệ thống xử lý đúng |
| TS097 | Tạo booking thành công khi đặt phòng vừa tra cứu vào những ngày còn trống | Tạo booking thành công khi đặt phòng vừa tra cứu vào những ngày còn trống | Pass | [booking_flow.spec](../specs/integration/booking_flow.spec) |
| TS098 | Tạo booking thất bại và không lưu booking nào khi phòng không tồn tại | Khi phòng không tồn tại | Fail (BUG-02) | [booking_flow_failed.spec](../specs/integration/booking_flow_failed.spec) |
