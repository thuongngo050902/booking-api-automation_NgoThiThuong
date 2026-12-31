# Kết quả test chi tiết

## Kết quả

**Kết luận: chưa nên release.**

**86 scenario** tự động. Chạy đủ ngày 31/12/2026: **66 Pass (76.7%), 20 Fail (23.3%), 0 Skipped**. Tìm thấy **12 bug**, trong đó 5 bug sai yêu cầu của đề.

| API | Scenario | Pass | Fail | % Pass | Spec |
|---|---|---|---|---|---|
| Tra cứu phòng: `GET /api/room/{roomid}` | 4 | 2 | 2 | 50% | [get_room](../specs/get_room) |
| Tra cứu lịch phòng: `GET /api/booking/summary` | 5 | 4 | 1 | 80% | [get_booking_summary](../specs/get_booking_summary) |
| Tra cứu phòng đã được đặt: `GET /api/booking/unavailable` | 15 | 10 | 5 | 67% | [get_booking_unavailable](../specs/get_booking_unavailable) |
| Tạo booking: `POST /api/booking/` | 42 | 32 | 10 | 76% | [create_booking](../specs/create_booking) |
| Xem booking theo mã: `GET /api/booking/{bookingid}` | 6 | 6 | 0 | 100% | [get_booking_by_id](../specs/get_booking_by_id) |
| Xem booking của phòng: `GET /api/booking/?roomid=` | 6 | 5 | 1 | 83% | [get_booking_by_room](../specs/get_booking_by_room) |
| Dữ liệu khớp giữa các API | 8 | 7 | 1 | 88% | [integration](../specs/integration) |

| | |
|---|---|
| **Lý do** | Còn 5 bug sai yêu cầu của đề về ngày nhận và trả phòng (R1), phòng và trùng lịch (R2), thông tin khách (R3):<br>- BUG-01: đặt trùng lịch được khi gửi kèm mã booking cũ<br>- BUG-02: đặt được phòng không tồn tại<br>- BUG-03: tra cứu bị sót phòng đã được đặt<br>- BUG-04: không đặt được phòng khi trả phòng đúng ngày khách khác nhận phòng<br>- BUG-05: không gửi email hoặc số điện thoại vẫn đặt được |
| **Đề xuất** | 1. Sửa trước khi release: BUG-01 đến BUG-05, vì sai yêu cầu của đề.<br>2. Dev kiểm tra trước khi release: BUG-09, vì có nguy cơ SQL injection.<br>3. Sửa sau: BUG-06, BUG-07, BUG-08, BUG-10, BUG-11, BUG-12.<br>Sửa xong chạy lại đủ 86 scenario. |

## Danh sách bug

| Bug | Lỗi | Mong đợi | Thực tế | Ảnh hưởng | Scenario |
|---|---|---|---|---|---|
| [BUG-01](../README.md#bug-01) | Đặt trùng lịch được khi gửi kèm mã booking cũ | 409, không tạo booking | **201, tạo thêm booking trùng ngày** | Hai khách cùng giữ một phòng trong cùng một đêm | [TS090](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L73) |
| [BUG-02](../README.md#bug-02) | Đặt được phòng không tồn tại | 404, không tạo booking | **201, vẫn tạo booking** | Khách nhận được booking cho phòng không có thật | [TS039](../specs/create_booking/create_booking_failed_with_room_not_found.spec#L7), [TS098](../specs/integration/booking_flow_failed.spec#L10) |
| [BUG-03](../README.md#bug-03) | Tra cứu bị sót phòng đã được đặt khi ngày tra cứu chỉ trùng một phần booking | 200, danh sách có phòng đã được đặt | **200, danh sách trống** | Người tra cứu tưởng phòng còn trống, đến lúc đặt mới bị từ chối | [TS008](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L18), [TS009](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L26), [TS010](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L34), [TS081](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L50) |
| [BUG-04](../README.md#bug-04) | Không đặt được phòng khi trả phòng đúng ngày khách khác nhận phòng | 201, tạo được booking | **409, bị từ chối** | Phòng còn trống nhưng khách không đặt được | [TS043](../specs/create_booking/create_booking_success_beside_old_booking.spec#L16) |
| [BUG-05](../README.md#bug-05) | Không gửi email hoặc số điện thoại vẫn đặt được phòng | 400, không tạo booking | **201, vẫn tạo booking** | Có booking mà không liên hệ được với khách | [TS023](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L36), [TS024](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L49) |
| [BUG-06](../README.md#bug-06) | Không gửi thông tin đặt cọc, hoặc gửi kiểu số, vẫn đặt được phòng | 400, không tạo booking | **201, vẫn tạo booking** | Thông tin đặt cọc được lưu sai: không gửi thì lưu là chưa cọc (false), gửi 123 thì lưu là đã cọc (true) | [TS029](../specs/create_booking/validation_request_body.spec#L11), [TS030](../specs/create_booking/validation_request_body.spec#L48) |
| [BUG-07](../README.md#bug-07) | Tên, họ, số điện thoại gửi kiểu số vẫn đặt được phòng | 400, không tạo booking | **201, vẫn tạo booking** | Tên, họ gửi số 12345 được tự đổi thành chữ, người gọi API không biết mình gửi sai kiểu | [TS087](../specs/create_booking/validation_request_body.spec#L33) |
| [BUG-08](../README.md#bug-08) | Tra cứu phòng không tồn tại (999999, 0) bị lỗi 500 | 404 | **500** | Người gọi API tưởng hệ thống bị lỗi, không biết là phòng không tồn tại | [TS002](../specs/get_room/get_room_failed.spec#L8), [TS003](../specs/get_room/get_room_failed.spec#L14) |
| [BUG-09](../README.md#bug-09) | Mã phòng `abc` bị lỗi 500 | 400, có thông báo lỗi | **500** | Có nguy cơ SQL injection. Người gọi API không biết mã phòng bị sai | [TS078](../specs/get_booking_summary/get_booking_summary_failed.spec#L11), [TS095](../specs/get_booking_by_room/get_booking_by_room_failed.spec#L11) |
| [BUG-10](../README.md#bug-10) | Tra cứu với ngày sai định dạng bị lỗi 500 | 400, có thông báo lỗi | **500** | Người gọi API không biết ngày bị sai | [TS015](../specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L22) |
| [BUG-11](../README.md#bug-11) | Đặt phòng không gửi phần ngày bị lỗi 500 | 400, có thông báo lỗi | **500, không tạo booking** | Người gọi API không biết mình gửi thiếu ngày | [TS088](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L69) |
| [BUG-12](../README.md#bug-12) | Đặt được phòng cho ngày đã qua | 409, không tạo booking | **201, vẫn tạo booking** | Khách có booking nhưng không ở được, vì ngày đã qua | [TS038](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L43) |

## Kết quả scenario

### Tra cứu phòng

| Mã | Test Scenario | Kết quả thực tế | Kết quả | Evidence |
|---|---|---|---|---|
| [TS001](../specs/get_room/get_room_success.spec#L7) | Tra cứu phòng thành công khi phòng tồn tại | Trả 200, có đủ thông tin của phòng 1 | ✅ Pass | [Ảnh](evidence/TS001.png) |
| [TS002](../specs/get_room/get_room_failed.spec#L8) | Tra cứu phòng thất bại khi phòng không tồn tại | Trả 500 | ❌ **Fail** [BUG-08](../README.md#bug-08) | [Ảnh](evidence/TS002.png) |
| [TS003](../specs/get_room/get_room_failed.spec#L14) | Tra cứu phòng thất bại khi mã phòng không hợp lệ | - Mã phòng abc: trả 404, có thông báo lỗi<br>- Mã phòng 0: trả 500<br>- Mã phòng -1: trả 404, có thông báo lỗi | ❌ **Fail** [BUG-08](../README.md#bug-08) | [Ảnh](evidence/TS003.png) |
| [TS077](../specs/get_room/get_room_failed.spec#L28) | Tra cứu phòng thất bại khi gửi sai method | - Tra cứu phòng 1: trả 200<br>- Tra cứu phòng 1, gửi sai method POST: trả 405, có thông báo lỗi, thông tin phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS077.png) |

### Tra cứu lịch phòng

| Mã | Test Scenario | Kết quả thực tế | Kết quả | Evidence |
|---|---|---|---|---|
| [TS004](../specs/get_booking_summary/get_booking_summary_success.spec#L9) | Tra cứu lịch phòng thành công khi phòng đã có người đặt | Trả 200, lịch có khoảng ngày 2029-05-10 đến 2029-05-13, không lộ thông tin khách | ✅ Pass | [Ảnh](evidence/TS004.png) |
| [TS006](../specs/get_booking_summary/get_booking_summary_failed.spec#L5) | Tra cứu lịch phòng thất bại khi thiếu mã phòng | Trả 400, có thông báo lỗi | ✅ Pass | [Ảnh](evidence/TS006.png) |
| [TS078](../specs/get_booking_summary/get_booking_summary_failed.spec#L11) | Tra cứu lịch phòng thất bại khi mã phòng không phải là số | Mã phòng abc: trả 500 | ❌ **Fail** [BUG-09](../README.md#bug-09) | [Ảnh](evidence/TS078.png) |
| [TS079](../specs/get_booking_summary/get_booking_summary_success_no_booking.spec#L7) | Tra cứu lịch phòng không thấy ngày nào được đặt khi phòng không tồn tại | Mã phòng 888888, 0, -1: cả 3 lần đều trả 200, lịch không có ngày nào được đặt | ✅ Pass | [Ảnh](evidence/TS079.png) |
| [TS080](../specs/get_booking_summary/get_booking_summary_failed.spec#L17) | Tra cứu lịch phòng thất bại khi gửi sai method | Trả 405, có thông báo lỗi, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS080.png) |

### Tra cứu phòng đã được đặt

| Mã | Test Scenario | Kết quả thực tế | Kết quả | Evidence |
|---|---|---|---|---|
| [TS007](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L9) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu trùng hoàn toàn với booking | Trả 200, danh sách có phòng 1, mã phòng trong danh sách đều là số | ✅ Pass | [Ảnh](evidence/TS007.png) |
| [TS008](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L18) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu trùng những đêm đầu của booking | Trả 200 nhưng danh sách trống, thiếu phòng 1 | ❌ **Fail** [BUG-03](../README.md#bug-03) | [Ảnh](evidence/TS008.png) |
| [TS009](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L26) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu trùng những đêm cuối của booking | Trả 200 nhưng danh sách trống, thiếu phòng 1 | ❌ **Fail** [BUG-03](../README.md#bug-03) | [Ảnh](evidence/TS009.png) |
| [TS010](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L34) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu nằm trong thời gian của booking | Trả 200 nhưng danh sách trống, thiếu phòng 1 | ❌ **Fail** [BUG-03](../README.md#bug-03) | [Ảnh](evidence/TS010.png) |
| [TS011](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L42) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu bao gồm toàn bộ thời gian của booking | Trả 200, danh sách có phòng 1 | ✅ Pass | [Ảnh](evidence/TS011.png) |
| [TS012](../specs/get_booking_unavailable/get_booking_unavailable_success_beside_old_booking.spec#L9) | Tra cứu danh sách phòng đã được đặt không thấy phòng 1 khi khoảng ngày tra cứu kết thúc đúng ngày booking nhận phòng | Trả 200, danh sách không có phòng 1. Chạy lại sau khi sửa [BUG-03](../README.md#bug-03) | ✅ Pass | [Ảnh](evidence/TS012.png) |
| [TS013](../specs/get_booking_unavailable/get_booking_unavailable_success_beside_old_booking.spec#L15) | Tra cứu danh sách phòng đã được đặt không thấy phòng 1 khi khoảng ngày tra cứu bắt đầu đúng ngày booking trả phòng | Trả 200, danh sách không có phòng 1. Chạy lại sau khi sửa [BUG-03](../README.md#bug-03) | ✅ Pass | [Ảnh](evidence/TS013.png) |
| [TS014](../specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L5) | Tra cứu danh sách phòng đã được đặt thất bại khi thiếu ngày nhận phòng hoặc ngày trả phòng | Cả 2 lần đều trả 400, có thông báo lỗi | ✅ Pass | [Ảnh](evidence/TS014.png) |
| [TS015](../specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L22) | Tra cứu danh sách phòng đã được đặt thất bại khi ngày sai định dạng | Cả 6 lần đều trả 500 | ❌ **Fail** [BUG-10](../README.md#bug-10) | [Ảnh](evidence/TS015.png) |
| [TS016](../specs/get_booking_unavailable/get_booking_unavailable_success_no_room.spec#L13) | Tra cứu danh sách phòng đã được đặt không thấy phòng nào khi ngày trả phòng trùng ngày nhận phòng | Trả 200, danh sách trống | ✅ Pass | [Ảnh](evidence/TS016.png) |
| [TS017](../specs/get_booking_unavailable/get_booking_unavailable_success_no_room.spec#L21) | Tra cứu danh sách phòng đã được đặt không thấy phòng nào khi ngày trả phòng trước ngày nhận phòng | Trả 200, danh sách trống | ✅ Pass | [Ảnh](evidence/TS017.png) |
| [TS081](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L50) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu chỉ trùng 1 đêm với booking | Cả 2 lần đều trả 200 nhưng danh sách trống, thiếu phòng 1 | ❌ **Fail** [BUG-03](../README.md#bug-03) | [Ảnh](evidence/TS081.png) |
| [TS082](../specs/get_booking_unavailable/get_booking_unavailable_success_no_room.spec#L7) | Tra cứu danh sách phòng đã được đặt không thấy phòng nào khi chưa có ai đặt phòng trong những ngày đó | Trả 200, danh sách không có phòng nào | ✅ Pass | [Ảnh](evidence/TS082.png) |
| [TS083](../specs/get_booking_unavailable/get_booking_unavailable_success_many_rooms.spec#L11) | Tra cứu danh sách phòng đã được đặt thấy đủ các phòng khi có nhiều phòng được đặt trong những ngày đó | Trả 200, danh sách có phòng 1 đúng một lần, danh sách có phòng 2 đúng một lần, danh sách không có phòng 3 | ✅ Pass | [Ảnh](evidence/TS083.png) |
| [TS084](../specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L14) | Tra cứu danh sách phòng đã được đặt thất bại khi gửi sai method | Trả 405, có thông báo lỗi, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS084.png) |

### Tạo booking

| Mã | Test Scenario | Kết quả thực tế | Kết quả | Evidence |
|---|---|---|---|---|
| [TS018](../specs/create_booking/create_booking_success.spec#L10) | Tạo booking thành công khi thông tin đặt phòng đầy đủ và hợp lệ | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, đủ thông tin, đúng kiểu dữ liệu, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13 | ✅ Pass | [Ảnh](evidence/TS018.png) |
| [TS019](../specs/create_booking/create_booking_success.spec#L31) | Tạo booking thành công khi tên, họ, số điện thoại ngắn nhất được phép | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13 | ✅ Pass | [Ảnh](evidence/TS019.png) |
| [TS020](../specs/create_booking/create_booking_success.spec#L44) | Tạo booking thành công khi tên, họ, số điện thoại dài nhất được phép | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13 | ✅ Pass | [Ảnh](evidence/TS020.png) |
| [TS021](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L10) | Tạo booking thất bại khi thiếu hoặc để trống tên | Cả 3 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS021.png) |
| [TS022](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L23) | Tạo booking thất bại khi thiếu hoặc để trống họ | Cả 3 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS022.png) |
| [TS023](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L36) | Tạo booking thất bại khi thiếu hoặc để trống email | - email bị thiếu: vẫn trả 201, tạo booking mã 78<br>- email để trống: trả 400, không nhận được mã booking<br>- email không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13 | ❌ **Fail** [BUG-05](../README.md#bug-05) | [Ảnh](evidence/TS023.png) |
| [TS024](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L49) | Tạo booking thất bại khi thiếu hoặc để trống số điện thoại | - số điện thoại bị thiếu: vẫn trả 201, tạo booking mã 79<br>- số điện thoại để trống: trả 400, không nhận được mã booking<br>- số điện thoại không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13 | ❌ **Fail** [BUG-05](../README.md#bug-05) | [Ảnh](evidence/TS024.png) |
| [TS025](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L62) | Tạo booking thất bại khi tên, họ hoặc số điện thoại quá ngắn | Cả 3 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS025.png) |
| [TS026](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L75) | Tạo booking thất bại khi tên, họ hoặc số điện thoại quá dài | Cả 3 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS026.png) |
| [TS027](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L88) | Tạo booking thất bại khi email sai định dạng | Cả 4 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS027.png) |
| [TS028](../specs/create_booking/create_booking_success.spec#L57) | Tạo booking thành công khi khách đã cọc hoặc chưa cọc | Cả 2 lần đều trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13 và 2029-05-14 đến 2029-05-17 | ✅ Pass | [Ảnh](evidence/TS028.png) |
| [TS029](../specs/create_booking/validation_request_body.spec#L11) | Tạo booking thất bại khi thiếu thông tin đặt cọc | Vẫn trả 201, tạo booking mã 104. Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13 | ❌ **Fail** [BUG-06](../README.md#bug-06) | [Ảnh](evidence/TS029.png) |
| [TS030](../specs/create_booking/validation_request_body.spec#L48) | Tạo booking thất bại khi thông tin đặt cọc không hợp lệ | - đặt cọc là chữ: trả 400, không nhận được mã booking<br>- đặt cọc là số: vẫn trả 201, tạo booking mã 108<br>- đặt cọc không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-24 đến 2029-05-27 | ❌ **Fail** [BUG-06](../README.md#bug-06) | [Ảnh](evidence/TS030.png) |
| [TS031](../specs/create_booking/create_booking_success.spec#L74) | Tạo booking thành công khi khách ở 1 đêm | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-11 | ✅ Pass | [Ảnh](evidence/TS031.png) |
| [TS032](../specs/create_booking/create_booking_success.spec#L80) | Tạo booking thành công khi khách ở nhiều đêm | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-17 | ✅ Pass | [Ảnh](evidence/TS032.png) |
| [TS033](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L9) | Tạo booking thất bại khi thiếu ngày nhận phòng | Trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS033.png) |
| [TS034](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L20) | Tạo booking thất bại khi thiếu ngày trả phòng | Trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS034.png) |
| [TS035](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L53) | Tạo booking thất bại khi ngày sai định dạng | Cả 6 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS035.png) |
| [TS036](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L31) | Tạo booking thất bại khi ngày trả phòng trùng ngày nhận phòng | Trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS036.png) |
| [TS037](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L37) | Tạo booking thất bại khi ngày trả phòng trước ngày nhận phòng | Trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS037.png) |
| [TS038](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L43) | Tạo booking thất bại khi ngày nhận phòng đã qua | Vẫn trả 201, tạo booking mã 68. Lịch phòng 1 có thêm 2024-11-01 đến 2024-11-03 | ❌ **Fail** [BUG-12](../README.md#bug-12) | [Ảnh](evidence/TS038.png) |
| [TS039](../specs/create_booking/create_booking_failed_with_room_not_found.spec#L7) | Tạo booking thất bại khi phòng không tồn tại | Vẫn trả 201, tạo booking mã 87. Lịch phòng 999999 có thêm 2029-05-10 đến 2029-05-13 | ❌ **Fail** [BUG-02](../README.md#bug-02) | [Ảnh](evidence/TS039.png) |
| [TS040](../specs/create_booking/validation_request_body.spec#L22) | Tạo booking thất bại khi thiếu mã phòng | Trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS040.png) |
| [TS041](../specs/create_booking/validation_request_body.spec#L61) | Tạo booking thất bại khi mã phòng không hợp lệ | Cả 3 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi, lịch phòng 0 không đổi, lịch phòng -1 không đổi | ✅ Pass | [Ảnh](evidence/TS041.png) |
| [TS042](../specs/create_booking/create_booking_success_beside_old_booking.spec#L10) | Tạo booking thành công khi nhận phòng đúng ngày booking cũ trả phòng | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-15 đến 2029-05-17 | ✅ Pass | [Ảnh](evidence/TS042.png) |
| [TS043](../specs/create_booking/create_booking_success_beside_old_booking.spec#L16) | Tạo booking thành công khi trả phòng đúng ngày booking cũ nhận phòng | Trả 409, không nhận được mã booking | ❌ **Fail** [BUG-04](../README.md#bug-04) | [Ảnh](evidence/TS043.png) |
| [TS044](../specs/create_booking/create_booking_success_beside_old_booking.spec#L22) | Tạo booking thành công khi ngày đặt trùng với booking cũ nhưng khác phòng | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 2 chỉ thêm 2029-05-10 đến 2029-05-15, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS044.png) |
| [TS045](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L11) | Tạo booking thất bại khi ngày đặt trùng hoàn toàn với booking cũ | Trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS045.png) |
| [TS046](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L19) | Tạo booking thất bại khi ngày đặt trùng những đêm đầu của booking cũ | Trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS046.png) |
| [TS047](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L27) | Tạo booking thất bại khi ngày đặt trùng những đêm cuối của booking cũ | Trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS047.png) |
| [TS048](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L35) | Tạo booking thất bại khi ngày đặt nằm trong thời gian của booking cũ | Cả 3 lần đều trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS048.png) |
| [TS049](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L48) | Tạo booking thất bại khi ngày đặt bao gồm toàn bộ thời gian của booking cũ | Cả 3 lần đều trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS049.png) |
| [TS050](../specs/create_booking/validation_request_body.spec#L78) | Tạo booking thất bại khi body trống | Cả 2 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS050.png) |
| [TS051](../specs/create_booking/validation_request_body.spec#L92) | Tạo booking thất bại khi body không đúng định dạng JSON | Trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS051.png) |
| [TS052](../specs/create_booking/validation_request_header.spec#L9) | Tạo booking thất bại khi gửi sai Content-Type | Trả 415, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS052.png) |
| [TS053](../specs/create_booking/validation_request_header.spec#L15) | Tạo booking thất bại khi gửi sai method | Trả 405, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS053.png) |
| [TS085](../specs/create_booking/create_booking_success.spec#L86) | Tạo booking thành công khi tên, họ có dấu tiếng Việt | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13 | ✅ Pass | [Ảnh](evidence/TS085.png) |
| [TS086](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L102) | Tạo booking thất bại khi tên hoặc họ chỉ có khoảng trắng | Cả 2 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS086.png) |
| [TS087](../specs/create_booking/validation_request_body.spec#L33) | Tạo booking thất bại khi thông tin khách hoặc ngày lưu trú sai kiểu dữ liệu | - tên là số: vẫn trả 201, tạo booking mã 105<br>- họ là số: vẫn trả 201, tạo booking mã 106<br>- email là số: trả 400, không nhận được mã booking<br>- số điện thoại kiểu số: vẫn trả 201, tạo booking mã 107<br>- phần ngày là chữ: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13; 2029-05-24 đến 2029-05-27; 2029-06-21 đến 2029-06-24 | ❌ **Fail** [BUG-07](../README.md#bug-07) | [Ảnh](evidence/TS087.png) |
| [TS088](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L69) | Tạo booking thất bại khi thiếu cả ngày nhận phòng và ngày trả phòng | - không gửi phần ngày: trả 500, không nhận được mã booking<br>- có phần ngày nhưng để trống: trả 400, không nhận được mã booking<br>Lịch phòng 1 không đổi | ❌ **Fail** [BUG-11](../README.md#bug-11) | [Ảnh](evidence/TS088.png) |
| [TS089](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L61) | Tạo booking thất bại khi ngày đặt chỉ trùng 1 đêm với booking cũ | Cả 2 lần đều trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS089.png) |
| [TS090](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L73) | Tạo booking thất bại khi ngày đặt trùng với booking cũ và có gửi kèm mã booking cũ | Vẫn trả 201, tạo booking mã 63. Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-15, trùng với booking mã 62 đã có | ❌ **Fail** [BUG-01](../README.md#bug-01) | [Ảnh](evidence/TS090.png) |

### Xem booking theo mã

| Mã | Test Scenario | Kết quả thực tế | Kết quả | Evidence |
|---|---|---|---|---|
| [TS054](../specs/get_booking_by_id/get_booking_by_id_success.spec#L12) | Xem booking thành công khi có token admin và booking tồn tại | Trả 200, thông tin booking giống lúc tạo, đủ thông tin, đúng kiểu dữ liệu | ✅ Pass | [Ảnh](evidence/TS054.png) |
| [TS055](../specs/get_booking_by_id/get_booking_by_id_failed.spec#L8) | Xem booking thất bại khi không gửi token | Trả 403, không lộ thông tin khách | ✅ Pass | [Ảnh](evidence/TS055.png) |
| [TS056](../specs/get_booking_by_id/get_booking_by_id_failed.spec#L52) | Xem booking thất bại khi token không hợp lệ | Cả 2 lần đều trả 403, không lộ thông tin khách | ✅ Pass | [Ảnh](evidence/TS056.png) |
| [TS057](../specs/get_booking_by_id/get_booking_by_id_failed.spec#L17) | Xem booking thất bại khi booking không tồn tại | Trả 404, không lộ thông tin khách | ✅ Pass | [Ảnh](evidence/TS057.png) |
| [TS091](../specs/get_booking_by_id/get_booking_by_id_failed.spec#L24) | Xem booking thất bại khi mã booking không hợp lệ | - Xem booking có mã abc: trả 404, có thông báo lỗi, không lộ thông tin khách<br>- Xem booking có mã 0: trả 404, không lộ thông tin khách<br>- Xem booking có mã -1: trả 404, có thông báo lỗi, không lộ thông tin khách | ✅ Pass | [Ảnh](evidence/TS091.png) |
| [TS092](../specs/get_booking_by_id/get_booking_by_id_failed.spec#L39) | Xem booking thất bại khi gửi sai method | Trả 405, có thông báo lỗi, lịch phòng 1 chỉ có thêm booking tạo để thử (2029-05-10 đến 2029-05-13) | ✅ Pass | [Ảnh](evidence/TS092.png) |

### Xem booking của phòng

| Mã | Test Scenario | Kết quả thực tế | Kết quả | Evidence |
|---|---|---|---|---|
| [TS058](../specs/get_booking_by_room/get_booking_by_room_success.spec#L13) | Xem booking của phòng thành công khi có token admin và phòng đã có người đặt | Trả 200, danh sách có đúng một booking với mã vừa nhận, thông tin giống lúc tạo, mọi booking trong danh sách đều của phòng 1, đủ thông tin, đúng kiểu dữ liệu, số booking trong danh sách bằng số khoảng ngày trong lịch phòng 1 | ✅ Pass | [Ảnh](evidence/TS058.png) |
| [TS060](../specs/get_booking_by_room/get_booking_by_room_failed.spec#L5) | Xem booking của phòng thất bại khi không gửi token | Trả 403, không lộ thông tin khách | ✅ Pass | [Ảnh](evidence/TS060.png) |
| [TS061](../specs/get_booking_by_room/get_booking_by_room_failed.spec#L21) | Xem booking của phòng thất bại khi token không hợp lệ | Cả 2 lần đều trả 403, không lộ thông tin khách | ✅ Pass | [Ảnh](evidence/TS061.png) |
| [TS093](../specs/get_booking_by_room/get_booking_all_rooms_success.spec#L11) | Xem booking của tất cả phòng thành công khi có token admin và không gửi mã phòng | Trả 200, danh sách có đủ các booking vừa tạo, thông tin giống lúc tạo | ✅ Pass | [Ảnh](evidence/TS093.png) |
| [TS094](../specs/get_booking_by_room/get_booking_by_room_success_no_booking.spec#L9) | Xem booking của phòng không thấy booking nào khi phòng không tồn tại | Mã phòng 888888, 0, -1: cả 3 lần đều trả 200, danh sách không có booking nào | ✅ Pass | [Ảnh](evidence/TS094.png) |
| [TS095](../specs/get_booking_by_room/get_booking_by_room_failed.spec#L11) | Xem booking của phòng thất bại khi mã phòng không phải là số | Mã phòng abc: trả 500 | ❌ **Fail** [BUG-09](../README.md#bug-09) | [Ảnh](evidence/TS095.png) |

### Dữ liệu khớp giữa các API

| Mã | Test Scenario | Kết quả thực tế | Kết quả | Evidence |
|---|---|---|---|---|
| [TS068](../specs/integration/booking_flow.spec#L8) | Xem booking thành công khi dùng mã booking vừa nhận được | - Tạo booking cho phòng 1 từ 2029-05-10 đến 2029-05-13: trả 201, có mã booking, thông tin trả về đúng như đã gửi<br>- Xem booking theo mã booking vừa nhận: trả 200, thông tin booking giống lúc tạo | ✅ Pass | [Ảnh](evidence/TS068.png) |
| [TS069](../specs/integration/booking_flow.spec#L18) | Xem booking của phòng thành công khi phòng vừa có người đặt | - Tạo booking cho phòng 1 từ 2029-05-10 đến 2029-05-13: trả 201, có mã booking, thông tin trả về đúng như đã gửi<br>- Xem các booking của phòng 1: trả 200, danh sách có đúng một booking với mã vừa nhận, thông tin giống lúc tạo<br>- Xem booking theo mã booking vừa nhận: trả 200, thông tin booking giống lúc tạo | ✅ Pass | [Ảnh](evidence/TS069.png) |
| [TS070](../specs/integration/booking_flow.spec#L31) | Tra cứu lịch phòng thành công khi phòng vừa có người đặt | Tạo booking phòng 1: trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13, lịch phòng 2 không đổi | ✅ Pass | [Ảnh](evidence/TS070.png) |
| [TS071](../specs/integration/booking_flow.spec#L42) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi khách vừa đặt phòng 1 | - Tra cứu danh sách phòng đã được đặt từ 2029-05-10 đến 2029-05-13: trả 200, danh sách không có phòng 1<br>- Tạo booking cho phòng 1 từ 2029-05-10 đến 2029-05-13: trả 201, có mã booking, thông tin trả về đúng như đã gửi<br>- Tra cứu danh sách phòng đã được đặt từ 2029-05-10 đến 2029-05-13: trả 200, danh sách có phòng 1 | ✅ Pass | [Ảnh](evidence/TS071.png) |
| [TS072](../specs/integration/booking_flow_failed_room_taken.spec#L7) | Tạo booking thất bại khi phòng vừa được khách khác đặt trong những ngày đó | - Tra cứu danh sách phòng đã được đặt từ 2029-05-10 đến 2029-05-13: trả 200, danh sách không có phòng 1<br>- Khách khác đặt phòng 1 trong những ngày đó: trả 201<br>- Tạo booking cho phòng 1 từ 2029-05-10 đến 2029-05-13: trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS072.png) |
| [TS076](../specs/integration/booking_flow_same_time.spec#L7) | Tạo booking chỉ thành công cho một khách khi hai khách cùng đặt một phòng cùng lúc | Cả 3 lần: một khách đặt được (201), khách còn lại bị từ chối (409), lịch phòng 1 chỉ thêm một khoảng ngày | ✅ Pass | [Ảnh](evidence/TS076.png) |
| [TS097](../specs/integration/booking_flow.spec#L53) | Tạo booking thành công khi khách tra cứu thấy phòng 1 còn trống rồi đặt phòng đó | - Tra cứu phòng 1: trả 200<br>- Tra cứu danh sách phòng đã được đặt từ 2029-05-10 đến 2029-05-13: trả 200, danh sách không có phòng 1<br>- Tạo booking cho phòng 1 từ 2029-05-10 đến 2029-05-13: trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13, thông tin phòng 1 không đổi | ✅ Pass | [Ảnh](evidence/TS097.png) |
| [TS098](../specs/integration/booking_flow_failed.spec#L10) | Tạo booking thất bại và không lưu booking nào khi phòng không tồn tại | Vẫn trả 201, tạo booking mã 135. Lịch phòng 999999 có thêm 2029-05-10 đến 2029-05-13 | ❌ **Fail** [BUG-02](../README.md#bug-02) | [Ảnh](evidence/TS098.png) |

### Scenario không đưa vào bài này

| Mã | Test Scenario | Lý do |
|---|---|---|
| TS005 | Tra cứu lịch phòng thành công khi phòng chưa có ai đặt | Mọi phòng trên trang đều có sẵn booking mẫu. Trường hợp danh sách trống đã kiểm tra ở TS079 |
| TS059 | Xem booking của phòng thành công khi có token admin và phòng chưa có ai đặt | Mọi phòng trên trang đều có sẵn booking mẫu. Trường hợp danh sách trống đã kiểm tra ở TS094 |
| TS073 | Tạo booking thất bại và lịch phòng giữ nguyên khi thông tin khách không hợp lệ | Gọi API và kiểm tra giống TS027. Phần khác là đối chiếu database, nằm ngoài phạm vi test API |
| TS074 | Tạo booking thất bại và lịch phòng giữ nguyên khi ngày nhận, ngày trả không hợp lệ | Gọi API và kiểm tra giống TS037. Phần khác là đối chiếu database, nằm ngoài phạm vi test API |
| TS075 | Tạo booking thất bại và lịch phòng giữ nguyên khi phòng bị trùng lịch | Gọi API và kiểm tra giống TS045. Phần khác là đối chiếu database, nằm ngoài phạm vi test API |
