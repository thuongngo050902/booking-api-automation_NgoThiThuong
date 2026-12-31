# Báo cáo test API đặt phòng

Người test: Ngô Thị Thương. Ngày chạy: 31/12/2026. Hệ thống: https://automationintesting.online

## Tổng quan

**Kết luận: chưa nên release.**

83 scenario: **63 Pass (75.9%), 20 Fail (24.1%), 0 Skipped**. Các scenario Fail do 12 bug của hệ thống.

| | |
|---|---|
| **Lý do** | Còn 5 bug sai yêu cầu của đề về ngày ở (R1), phòng và trùng lịch (R2), thông tin khách (R3):<br>- BUG-01: đặt trùng lịch được khi gửi kèm mã booking của booking cũ<br>- BUG-02: đặt được phòng không tồn tại<br>- BUG-03: tra cứu bị sót phòng đã được đặt<br>- BUG-04: ngày trả phòng trùng ngày nhận phòng của booking đã có thì không đặt được<br>- BUG-05: không gửi email hoặc số điện thoại vẫn đặt được |
| **Đề xuất** | Sửa BUG-01 đến BUG-05 trước, rồi chạy lại đủ 83 scenario, vì sửa có thể ảnh hưởng cả scenario đang Pass |
| **Cần xác nhận** | - BUG-13: có cho đặt phòng cho ngày đã qua không? Đề không ghi rõ, em đang hiểu là không<br>- BUG-12: tra cứu với ngày trả phòng trùng hoặc trước ngày nhận phòng thì báo lỗi, hay trả danh sách trống như hiện nay?<br>- TS078, TS095: tra cứu lịch hoặc xem booking với mã phòng 0, -1 thì báo lỗi 400 như em ghi ở tuần 3, hay trả 200 như source code? |
| **Cần dev xem sớm** | BUG-09 có nguy cơ SQL injection, tức là người ngoài có thể đọc hoặc sửa dữ liệu. Em thấy từ source code, chưa thử trên trang, nên cần dev xác nhận trước khi release |
| **Chưa tự động hóa** | 8 scenario, trong đó có hai khách đặt cùng một phòng cùng lúc (TS076). Tuần 3 em gửi gần như cùng lúc bằng script 3 lần, lần nào cũng chỉ một booking được nhận, nhưng 3 lần chưa đủ để kết luận. Lý do ở [Scenario chưa tự động hóa](#scenario-chưa-tự-động-hóa) |

![83 scenario: 63 Pass, 20 Fail, 12 bug. Tỷ lệ Pass theo từng API](images/test-result.png)

Request và response của từng scenario nằm trong báo cáo Gauge: tải repo về rồi mở `reports/html-report/index.html`. Response đăng nhập và xem booking được che, vì có token hoặc thông tin khách.

## Danh sách bug

| Bug | Lỗi | Cách tái hiện | Mong đợi | Thực tế | Ảnh hưởng | Scenario |
|---|---|---|---|---|---|---|
| **Sai yêu cầu nghiệp vụ** | | | | | | |
| [BUG-01](#bug-01) | Đặt trùng lịch được khi gửi kèm mã booking của booking cũ | 1. Đặt phòng 1 từ 2029-05-10 đến 2029-05-15<br>2. Gửi lại y hệt, thêm `bookingid` vừa nhận | 409, không tạo booking | **201, tạo thêm booking trùng ngày** | Hai khách cùng giữ một phòng trong cùng một đêm | [TS090](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L92) |
| [BUG-02](#bug-02) | Đặt được phòng không tồn tại | Đặt phòng với `roomid` là 999999 | 404, không tạo booking | **201, vẫn tạo booking** | Khách nhận được booking cho phòng không có thật | [TS039](../specs/create_booking/create_booking_failed_with_room_not_found.spec#L11), [TS098](../specs/integration/booking_flow_failed.spec#L14) |
| [BUG-03](#bug-03) | Tra cứu bị sót phòng đã được đặt khi ngày tra cứu chỉ trùng một phần booking | 1. Đặt phòng 1 từ 2029-05-10 đến 2029-05-15<br>2. Tra cứu phòng đã được đặt từ 2029-05-08 đến 2029-05-12 | 200, danh sách có phòng đã được đặt | **200, danh sách trống** | Người tra cứu tưởng phòng còn trống | [TS008](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L20), [TS009](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L31), [TS010](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L42), [TS081](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L63) |
| [BUG-04](#bug-04) | Không đặt được phòng khi ngày trả phòng trùng ngày nhận phòng của booking đã có | 1. Đặt phòng 1 từ 2029-05-10 đến 2029-05-15<br>2. Đặt phòng 1 từ 2029-05-08 đến 2029-05-10 | 201, tạo được booking | **409, bị từ chối** | Phòng còn trống nhưng khách không đặt được | [TS043](../specs/create_booking/create_booking_success_beside_old_booking.spec#L22) |
| [BUG-05](#bug-05) | Không gửi email hoặc số điện thoại vẫn đặt được phòng | Đặt phòng, không gửi `email` hoặc không gửi `phone` | 400, không tạo booking | **201, vẫn tạo booking** | Có booking mà không liên hệ được với khách | [TS023](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L45), [TS024](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L60) |
| **Khác Swagger** | | | | | | |
| [BUG-06](#bug-06) | Không gửi thông tin đặt cọc, hoặc gửi kiểu số, vẫn đặt được phòng | Đặt phòng, không gửi `depositpaid` hoặc gửi 123 | 400, không tạo booking | **201, vẫn tạo booking** | Thông tin đặt cọc được lưu sai: không gửi thì lưu false, gửi 123 thì lưu true | [TS029](../specs/create_booking/validation_request_body.spec#L21), [TS030](../specs/create_booking/validation_request_body.spec#L62) |
| [BUG-07](#bug-07) | Tên, họ, số điện thoại gửi kiểu số vẫn đặt được phòng | Đặt phòng, gửi `firstname`, `lastname` hoặc `phone` là số | 400, không tạo booking | **201, vẫn tạo booking** | Tên, họ gửi số 12345 được tự đổi thành chữ, người gọi API không biết mình gửi sai kiểu | [TS087](../specs/create_booking/validation_request_body.spec#L45) |
| **Trả sai status code** | | | | | | |
| [BUG-08](#bug-08) | Tra cứu phòng không tồn tại (999999, 0) bị lỗi 500 | Tra cứu phòng 999999 hoặc phòng 0 | 404 | **500** | Dễ nhầm phòng không tồn tại với lỗi hệ thống | [TS002](../specs/get_room/get_room_failed.spec#L10), [TS003](../specs/get_room/get_room_failed.spec#L18) |
| [BUG-09](#bug-09) | Mã phòng `abc` bị lỗi 500 | Tra cứu lịch hoặc xem booking của phòng `abc` | 400, có thông báo lỗi | **500** | Người gọi API không biết mã phòng bị sai. Có nguy cơ SQL injection, chưa thử | [TS078](../specs/get_booking_summary/get_booking_summary_failed.spec#L14), [TS095](../specs/get_booking_by_room/get_booking_by_room_failed.spec#L15) |
| [BUG-10](#bug-10) | Tra cứu với ngày sai định dạng bị lỗi 500 | Tra cứu phòng đã được đặt với ngày sai định dạng, ví dụ `checkin=abc` | 400, có thông báo lỗi | **500** | Người gọi API không biết ngày bị sai | [TS015](../specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L25) |
| [BUG-11](#bug-11) | Đặt phòng không gửi phần ngày bị lỗi 500 | Đặt phòng, không gửi `bookingdates` | 400, có thông báo lỗi | **500, không tạo booking** | Người gọi API không biết mình gửi thiếu ngày | [TS088](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L77) |
| **Đề không ghi rõ, em hiểu là phải từ chối** | | | | | | |
| [BUG-13](#bug-13) | Đặt được phòng cho ngày đã qua | Đặt phòng từ 2024-11-01 đến 2024-11-03 | 409, không tạo booking | **201, vẫn tạo booking** | Có booking cho ngày đã qua | [TS038](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L51) |

Mã bug giữ theo tuần 3. BUG-12 (tra cứu phòng đã được đặt với ngày trả phòng trùng hoặc trước ngày nhận phòng vẫn trả 200) chưa tính là bug: đề chỉ quy định ngày trả phòng phải sau ngày nhận phòng khi đặt phòng, không nói tra cứu thì phải báo lỗi. Vì sao mong đợi mã lỗi đó: xem [notes.md](notes.md#căn-cứ-của-kết-quả-mong-đợi).

## Kết quả scenario

Mã và tên lấy từ bài tuần 3.

- "Không nhận được mã booking": response không có mã booking. Booking có bị lưu hay không thì xem phần lịch phòng.
- "Có thông báo lỗi": response có field `error` không để trống. Chưa kiểm tra nội dung lỗi.
- "Thông tin trả về đúng như đã gửi": không gồm email và số điện thoại, vì hệ thống không trả về hai thông tin này.
- Tên trong spec có thể khác vài chữ so với tên tuần 3.

### Tra cứu phòng

| Mã | Test Scenario | Kết quả thực tế | Kết quả |
|---|---|---|---|
| [TS001](../specs/get_room/get_room_success.spec#L8) | Tra cứu phòng thành công khi phòng tồn tại | Trả 200, có đủ thông tin của phòng 1 | ✅ Pass |
| [TS002](../specs/get_room/get_room_failed.spec#L10) | Tra cứu phòng thất bại khi phòng không tồn tại | Trả 500 | ❌ **Fail** [BUG-08](#bug-08) |
| [TS003](../specs/get_room/get_room_failed.spec#L18) | Tra cứu phòng thất bại khi mã phòng không hợp lệ | - Mã phòng abc: trả 404, có thông báo lỗi<br>- Mã phòng 0: trả 500<br>- Mã phòng -1: trả 404, có thông báo lỗi | ❌ **Fail** [BUG-08](#bug-08) |
| [TS077](../specs/get_room/get_room_failed.spec#L34) | Tra cứu phòng thất bại khi gửi sai method | - Tra cứu phòng 1: trả 200<br>- Tra cứu phòng 1, gửi sai method POST: trả 405, có thông báo lỗi, thông tin phòng 1 không đổi | ✅ Pass |

### Tra cứu lịch phòng

| Mã | Test Scenario | Kết quả thực tế | Kết quả |
|---|---|---|---|
| [TS004](../specs/get_booking_summary/get_booking_summary_success.spec#L9) | Tra cứu lịch phòng thành công khi phòng đã có người đặt | Trả 200, lịch có khoảng ngày 2029-05-10 đến 2029-05-13, không lộ thông tin khách | ✅ Pass |
| [TS006](../specs/get_booking_summary/get_booking_summary_failed.spec#L8) | Tra cứu lịch phòng thất bại khi thiếu mã phòng | Trả 400, có thông báo lỗi | ✅ Pass |
| [TS078](../specs/get_booking_summary/get_booking_summary_failed.spec#L14) | Tra cứu lịch phòng thất bại khi mã phòng không hợp lệ | Mã phòng abc: trả 500. Tuần 3 còn thử mã 0 và -1, tuần này chưa đưa vào vì chưa chốt kết quả mong đợi | ❌ **Fail** [BUG-09](#bug-09) |
| [TS079](../specs/get_booking_summary/get_booking_summary_success_no_booking.spec#L8) | Tra cứu lịch phòng không thấy ngày nào được đặt khi phòng không tồn tại | Trả 200, lịch không có ngày nào được đặt | ✅ Pass |
| [TS080](../specs/get_booking_summary/get_booking_summary_failed.spec#L22) | Tra cứu lịch phòng thất bại khi gửi sai method | Trả 405, có thông báo lỗi, lịch phòng 1 không đổi | ✅ Pass |

### Tra cứu phòng đã được đặt

| Mã | Test Scenario | Kết quả thực tế | Kết quả |
|---|---|---|---|
| [TS007](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L9) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu trùng hoàn toàn với booking | Trả 200, danh sách có phòng 1, mã phòng trong danh sách đều là số | ✅ Pass |
| [TS008](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L20) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu trùng những đêm đầu của booking | Trả 200 nhưng danh sách trống, thiếu phòng 1 | ❌ **Fail** [BUG-03](#bug-03) |
| [TS009](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L31) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu trùng những đêm cuối của booking | Trả 200 nhưng danh sách trống, thiếu phòng 1 | ❌ **Fail** [BUG-03](#bug-03) |
| [TS010](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L42) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu nằm trong thời gian của booking | Trả 200 nhưng danh sách trống, thiếu phòng 1 | ❌ **Fail** [BUG-03](#bug-03) |
| [TS011](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L53) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu bao gồm toàn bộ thời gian của booking | Trả 200, danh sách có phòng 1 | ✅ Pass |
| [TS012](../specs/get_booking_unavailable/get_booking_unavailable_success_beside_old_booking.spec#L10) | Tra cứu danh sách phòng đã được đặt không thấy phòng 1 khi ngày trả trùng ngày nhận của booking | Trả 200, danh sách không có phòng 1 | ✅ Pass |
| [TS013](../specs/get_booking_unavailable/get_booking_unavailable_success_beside_old_booking.spec#L20) | Tra cứu danh sách phòng đã được đặt không thấy phòng 1 khi ngày nhận trùng ngày trả của booking | Trả 200, danh sách không có phòng 1 | ✅ Pass |
| [TS014](../specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L8) | Tra cứu danh sách phòng đã được đặt thất bại khi thiếu ngày nhận hoặc ngày trả | Cả 2 lần đều trả 400, có thông báo lỗi | ✅ Pass |
| [TS015](../specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L25) | Tra cứu danh sách phòng đã được đặt thất bại khi ngày sai định dạng | Cả 6 lần đều trả 500 | ❌ **Fail** [BUG-10](#bug-10) |
| [TS081](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L63) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu chỉ trùng 1 đêm với booking | Cả 2 lần đều trả 200 nhưng danh sách trống, thiếu phòng 1 | ❌ **Fail** [BUG-03](#bug-03) |
| [TS082](../specs/get_booking_unavailable/get_booking_unavailable_success_no_room.spec#L7) | Tra cứu danh sách phòng đã được đặt không thấy phòng nào khi chưa có ai đặt phòng trong những ngày đó | Trả 200, danh sách không có phòng nào | ✅ Pass |
| [TS083](../specs/get_booking_unavailable/get_booking_unavailable_success_many_rooms.spec#L12) | Tra cứu danh sách phòng đã được đặt thấy đủ các phòng khi có nhiều phòng được đặt trong những ngày đó | Trả 200, danh sách có phòng 1 đúng một lần, danh sách có phòng 2 đúng một lần, danh sách không có phòng 3 | ✅ Pass |
| [TS084](../specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L17) | Tra cứu danh sách phòng đã được đặt thất bại khi gửi sai method | Trả 405, có thông báo lỗi, lịch phòng 1 không đổi | ✅ Pass |

### Tạo booking

| Mã | Test Scenario | Kết quả thực tế | Kết quả |
|---|---|---|---|
| [TS018](../specs/create_booking/create_booking_success.spec#L16) | Tạo booking thành công khi thông tin đặt phòng đầy đủ và hợp lệ | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, đủ thông tin, đúng kiểu dữ liệu, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13 | ✅ Pass |
| [TS019](../specs/create_booking/create_booking_success.spec#L37) | Tạo booking thành công khi tên, họ, số điện thoại ngắn nhất được phép | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13 | ✅ Pass |
| [TS020](../specs/create_booking/create_booking_success.spec#L50) | Tạo booking thành công khi tên, họ, số điện thoại dài nhất được phép | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13 | ✅ Pass |
| [TS021](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L19) | Tạo booking thất bại khi thiếu hoặc để trống tên | Cả 3 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS022](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L32) | Tạo booking thất bại khi thiếu hoặc để trống họ | Cả 3 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS023](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L45) | Tạo booking thất bại khi thiếu hoặc để trống email | - email bị thiếu: vẫn trả 201, tạo booking mã 17<br>- email để trống: trả 400, không nhận được mã booking<br>- email không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13 | ❌ **Fail** [BUG-05](#bug-05) |
| [TS024](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L60) | Tạo booking thất bại khi thiếu hoặc để trống số điện thoại | - số điện thoại bị thiếu: vẫn trả 201, tạo booking mã 18<br>- số điện thoại để trống: trả 400, không nhận được mã booking<br>- số điện thoại không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13 | ❌ **Fail** [BUG-05](#bug-05) |
| [TS025](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L75) | Tạo booking thất bại khi tên, họ hoặc số điện thoại quá ngắn | Cả 3 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS026](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L88) | Tạo booking thất bại khi tên, họ hoặc số điện thoại quá dài | Cả 3 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS027](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L101) | Tạo booking thất bại khi email sai định dạng | Cả 4 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS028](../specs/create_booking/create_booking_success.spec#L63) | Tạo booking thành công khi khách đã cọc hoặc chưa cọc | Cả 2 lần đều trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13 và 2029-05-14 đến 2029-05-17 | ✅ Pass |
| [TS029](../specs/create_booking/validation_request_body.spec#L21) | Tạo booking thất bại khi thiếu thông tin đặt cọc | Vẫn trả 201, tạo booking mã 33. Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13 | ❌ **Fail** [BUG-06](#bug-06) |
| [TS030](../specs/create_booking/validation_request_body.spec#L62) | Tạo booking thất bại khi thông tin đặt cọc không hợp lệ | - đặt cọc là chữ: trả 400, không nhận được mã booking<br>- đặt cọc là số: vẫn trả 201, tạo booking mã 37<br>- đặt cọc không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-24 đến 2029-05-27 | ❌ **Fail** [BUG-06](#bug-06) |
| [TS031](../specs/create_booking/create_booking_success.spec#L80) | Tạo booking thành công khi khách ở 1 đêm | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-11 | ✅ Pass |
| [TS032](../specs/create_booking/create_booking_success.spec#L86) | Tạo booking thành công khi khách ở nhiều đêm | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-17 | ✅ Pass |
| [TS033](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L17) | Tạo booking thất bại khi thiếu ngày nhận | Trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS034](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L28) | Tạo booking thất bại khi thiếu ngày trả | Trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS035](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L61) | Tạo booking thất bại khi ngày sai định dạng | Cả 6 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS036](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L39) | Tạo booking thất bại khi ngày trả trùng ngày nhận | Trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS037](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L45) | Tạo booking thất bại khi ngày trả trước ngày nhận | Trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS038](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L51) | Tạo booking thất bại khi ngày nhận phòng đã qua | Vẫn trả 201, tạo booking mã 16. Lịch phòng 1 có thêm 2024-11-01 đến 2024-11-03 | ❌ **Fail** [BUG-13](#bug-13) |
| [TS039](../specs/create_booking/create_booking_failed_with_room_not_found.spec#L11) | Tạo booking thất bại khi phòng không tồn tại | Vẫn trả 201, tạo booking mã 19. Lịch phòng 999999 có thêm 2029-05-10 đến 2029-05-13 | ❌ **Fail** [BUG-02](#bug-02) |
| [TS040](../specs/create_booking/validation_request_body.spec#L34) | Tạo booking thất bại khi thiếu mã phòng | Trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS041](../specs/create_booking/validation_request_body.spec#L77) | Tạo booking thất bại khi mã phòng không hợp lệ | Cả 3 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS042](../specs/create_booking/create_booking_success_beside_old_booking.spec#L12) | Tạo booking thành công khi nhận phòng đúng ngày booking cũ trả phòng | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-15 đến 2029-05-17 | ✅ Pass |
| [TS043](../specs/create_booking/create_booking_success_beside_old_booking.spec#L22) | Tạo booking thành công khi trả phòng đúng ngày booking cũ nhận phòng | Trả 409, không nhận được mã booking. Chưa so lịch sau khi gửi, vì scenario dừng khi thấy không đặt được phòng | ❌ **Fail** [BUG-04](#bug-04) |
| [TS044](../specs/create_booking/create_booking_success_beside_old_booking.spec#L33) | Tạo booking thành công khi trùng ngày với booking cũ nhưng khác phòng | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 2 chỉ thêm 2029-05-10 đến 2029-05-15, lịch phòng 1 không đổi | ✅ Pass |
| [TS045](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L15) | Tạo booking thất bại khi trùng hoàn toàn với booking cũ | Trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS046](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L25) | Tạo booking thất bại khi trùng những đêm đầu của booking cũ | Trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS047](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L35) | Tạo booking thất bại khi trùng những đêm cuối của booking cũ | Trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS048](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L45) | Tạo booking thất bại khi ngày đặt nằm trong thời gian của booking cũ | Cả 3 lần đều trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS049](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L61) | Tạo booking thất bại khi ngày đặt bao gồm toàn bộ thời gian của booking cũ | Cả 3 lần đều trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS050](../specs/create_booking/validation_request_body.spec#L90) | Tạo booking thất bại khi body trống | Cả 2 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS051](../specs/create_booking/validation_request_body.spec#L102) | Tạo booking thất bại khi body không đúng định dạng JSON | Trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS052](../specs/create_booking/validation_request_header.spec#L14) | Tạo booking thất bại khi gửi sai Content-Type | Trả 415, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS053](../specs/create_booking/validation_request_header.spec#L20) | Tạo booking thất bại khi gửi sai method | Trả 405, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS085](../specs/create_booking/create_booking_success.spec#L92) | Tạo booking thành công khi tên, họ có dấu tiếng Việt | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13 | ✅ Pass |
| [TS086](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L115) | Tạo booking thất bại khi tên hoặc họ chỉ có khoảng trắng | Cả 2 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS087](../specs/create_booking/validation_request_body.spec#L45) | Tạo booking thất bại khi thông tin khách hoặc ngày lưu trú sai kiểu dữ liệu | - tên là số: vẫn trả 201, tạo booking mã 34<br>- họ là số: vẫn trả 201, tạo booking mã 35<br>- email là số: trả 400, không nhận được mã booking<br>- số điện thoại kiểu số: vẫn trả 201, tạo booking mã 36<br>- phần ngày là chữ: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13; 2029-05-24 đến 2029-05-27; 2029-06-21 đến 2029-06-24 | ❌ **Fail** [BUG-07](#bug-07) |
| [TS088](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L77) | Tạo booking thất bại khi thiếu cả ngày nhận và ngày trả | - không gửi phần ngày: trả 500, không nhận được mã booking<br>- có phần ngày nhưng để trống: trả 400, không nhận được mã booking<br>Lịch phòng 1 không đổi | ❌ **Fail** [BUG-11](#bug-11) |
| [TS089](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L77) | Tạo booking thất bại khi chỉ trùng 1 đêm với booking cũ | Cả 2 lần đều trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS090](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L92) | Tạo booking thất bại khi trùng lịch và gửi kèm mã booking cũ | Vẫn trả 201, tạo booking mã 15. Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-15, trùng với booking mã 14 đã có | ❌ **Fail** [BUG-01](#bug-01) |

### Xem booking theo mã

| Mã | Test Scenario | Kết quả thực tế | Kết quả |
|---|---|---|---|
| [TS054](../specs/get_booking_by_id/get_booking_by_id_success.spec#L14) | Xem booking thành công khi có token admin và booking tồn tại | Trả 200, thông tin booking giống lúc tạo, đủ thông tin, đúng kiểu dữ liệu | ✅ Pass |
| [TS055](../specs/get_booking_by_id/get_booking_by_id_failed.spec#L12) | Xem booking thất bại khi không gửi token | Trả 403, không lộ thông tin khách | ✅ Pass |
| [TS056](../specs/get_booking_by_id/get_booking_by_id_failed.spec#L56) | Xem booking thất bại khi token không hợp lệ | Cả 2 lần đều trả 403, không lộ thông tin khách | ✅ Pass |
| [TS057](../specs/get_booking_by_id/get_booking_by_id_failed.spec#L21) | Xem booking thất bại khi booking không tồn tại | Trả 404, không lộ thông tin khách | ✅ Pass |
| [TS091](../specs/get_booking_by_id/get_booking_by_id_failed.spec#L28) | Xem booking thất bại khi mã booking không hợp lệ | - Xem booking có mã abc: trả 404, có thông báo lỗi, không lộ thông tin khách<br>- Xem booking có mã 0: trả 404, không lộ thông tin khách<br>- Xem booking có mã -1: trả 404, có thông báo lỗi, không lộ thông tin khách | ✅ Pass |
| [TS092](../specs/get_booking_by_id/get_booking_by_id_failed.spec#L43) | Xem booking thất bại khi gửi sai method | Trả 405, có thông báo lỗi, lịch phòng 1 chỉ có thêm booking tạo để thử (2029-05-10 đến 2029-05-13) | ✅ Pass |

### Xem booking của phòng

| Mã | Test Scenario | Kết quả thực tế | Kết quả |
|---|---|---|---|
| [TS058](../specs/get_booking_by_room/get_booking_by_room_success.spec#L16) | Xem booking của phòng thành công khi có token admin và phòng đã có người đặt | Trả 200, danh sách có đúng một booking với mã vừa nhận, thông tin giống lúc tạo, mọi booking trong danh sách đều của phòng 1, đủ thông tin, đúng kiểu dữ liệu, số booking trong danh sách bằng số khoảng ngày trong lịch phòng 1 | ✅ Pass |
| [TS060](../specs/get_booking_by_room/get_booking_by_room_failed.spec#L9) | Xem booking của phòng thất bại khi không gửi token | Trả 403, không lộ thông tin khách | ✅ Pass |
| [TS061](../specs/get_booking_by_room/get_booking_by_room_failed.spec#L26) | Xem booking của phòng thất bại khi token không hợp lệ | Cả 2 lần đều trả 403, không lộ thông tin khách | ✅ Pass |
| [TS093](../specs/get_booking_by_room/get_booking_all_rooms_success.spec#L14) | Xem booking của tất cả phòng thành công khi có token admin và không gửi mã phòng | Trả 200, danh sách có đủ các booking vừa tạo, thông tin giống lúc tạo | ✅ Pass |
| [TS094](../specs/get_booking_by_room/get_booking_by_room_success_no_booking.spec#L11) | Xem booking của phòng không thấy booking nào khi phòng không tồn tại | Trả 200, danh sách không có booking nào | ✅ Pass |
| [TS095](../specs/get_booking_by_room/get_booking_by_room_failed.spec#L15) | Xem booking của phòng thất bại khi mã phòng không hợp lệ | Mã phòng abc: trả 500. Tuần 3 còn thử mã 0 và -1, tuần này chưa đưa vào vì chưa chốt kết quả mong đợi | ❌ **Fail** [BUG-09](#bug-09) |

### Dữ liệu khớp giữa các API

| Mã | Test Scenario | Kết quả thực tế | Kết quả |
|---|---|---|---|
| [TS068](../specs/integration/booking_flow.spec#L8) | Xem booking thành công khi dùng mã booking vừa nhận được | - Tạo booking cho phòng 1 từ 2029-05-10 đến 2029-05-13: trả 201, có mã booking, thông tin trả về đúng như đã gửi<br>- Xem booking theo mã booking vừa nhận: trả 200, thông tin booking giống lúc tạo | ✅ Pass |
| [TS069](../specs/integration/booking_flow.spec#L18) | Xem booking của phòng thành công khi phòng vừa có người đặt | - Tạo booking cho phòng 1 từ 2029-05-10 đến 2029-05-13: trả 201, có mã booking, thông tin trả về đúng như đã gửi<br>- Xem các booking của phòng 1: trả 200, danh sách có đúng một booking với mã vừa nhận, thông tin giống lúc tạo<br>- Xem booking theo mã booking vừa nhận: trả 200, thông tin booking giống lúc tạo | ✅ Pass |
| [TS070](../specs/integration/booking_flow.spec#L31) | Tra cứu lịch phòng thành công khi phòng vừa có người đặt | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13, lịch phòng 2 không đổi | ✅ Pass |
| [TS071](../specs/integration/booking_flow.spec#L44) | Tra cứu danh sách phòng đã được đặt thấy phòng vừa đặt khi khách vừa đặt phòng thành công | - Tra cứu danh sách phòng đã được đặt từ 2029-05-10 đến 2029-05-13: trả 200, danh sách không có phòng 1<br>- Tạo booking cho phòng 1 từ 2029-05-10 đến 2029-05-13: trả 201, có mã booking, thông tin trả về đúng như đã gửi<br>- Tra cứu danh sách phòng đã được đặt từ 2029-05-10 đến 2029-05-13: trả 200, danh sách có phòng 1 | ✅ Pass |
| [TS072](../specs/integration/booking_flow_failed_room_taken.spec#L8) | Tạo booking thất bại khi phòng vừa được khách khác đặt trong những ngày đó | - Tra cứu danh sách phòng đã được đặt từ 2029-05-10 đến 2029-05-13: trả 200, danh sách không có phòng 1<br>- Tạo booking cho phòng 1 từ 2029-05-10 đến 2029-05-13: trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass |
| [TS097](../specs/integration/booking_flow.spec#L55) | Tạo booking thành công khi đặt phòng vừa tra cứu vào những ngày còn trống | - Tra cứu phòng 1: trả 200<br>- Tra cứu danh sách phòng đã được đặt từ 2029-05-10 đến 2029-05-13: trả 200, danh sách không có phòng 1<br>- Tạo booking cho phòng 1 từ 2029-05-10 đến 2029-05-13: trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13, thông tin phòng 1 không đổi | ✅ Pass |
| [TS098](../specs/integration/booking_flow_failed.spec#L14) | Tạo booking thất bại và không lưu booking nào khi phòng không tồn tại | Vẫn trả 201, tạo booking mã 65. Lịch phòng 999999 có thêm 2029-05-10 đến 2029-05-13 | ❌ **Fail** [BUG-02](#bug-02) |

### Scenario chưa tự động hóa

| Mã | Test Scenario | Lý do |
|---|---|---|
| TS005 | Tra cứu lịch phòng thành công khi phòng chưa có ai đặt | Phòng 1, 2, 3 luôn có sẵn booking mẫu của trang. Muốn chạy phải tạo thêm phòng trên trang dùng chung |
| TS016 | Tra cứu danh sách phòng đã được đặt thất bại khi ngày trả trùng ngày nhận | Tuần 3 em mong đợi 400 và báo BUG-12, còn source code trả 200 với danh sách trống. Đề chỉ quy định ngày cho đặt phòng, không nói tới tra cứu, nên chưa chốt được bên nào đúng |
| TS017 | Tra cứu danh sách phòng đã được đặt thất bại khi ngày trả trước ngày nhận | Tuần 3 em mong đợi 400 và báo BUG-12, còn source code trả 200 với danh sách trống. Đề chỉ quy định ngày cho đặt phòng, không nói tới tra cứu, nên chưa chốt được bên nào đúng |
| TS059 | Xem booking của phòng thành công khi có token admin và phòng chưa có ai đặt | Phòng 1, 2, 3 luôn có sẵn booking mẫu của trang. Muốn chạy phải tạo thêm phòng trên trang dùng chung |
| TS073 | Tạo booking thất bại và lịch phòng giữ nguyên khi thông tin khách không hợp lệ | Phần gọi API giống TS027. Phần khác là kiểm tra database, em không có quyền truy cập |
| TS074 | Tạo booking thất bại và lịch phòng giữ nguyên khi ngày nhận, ngày trả không hợp lệ | Phần gọi API giống TS037. Phần khác là kiểm tra database, em không có quyền truy cập |
| TS075 | Tạo booking thất bại và lịch phòng giữ nguyên khi phòng bị trùng lịch | Phần gọi API giống TS045. Phần khác là kiểm tra database, em không có quyền truy cập |
| TS076 | Tạo booking chỉ thành công cho một khách khi hai khách cùng đặt một phòng cùng lúc | Hai request có thể tới lệch nhau, nên Pass vẫn chưa chứng minh được hệ thống xử lý đúng |

## Chi tiết bug

Request và response dưới đây lấy từ lần chạy thật, đã bỏ field `timestamp`. Cách gửi lại một request bằng Git Bash hoặc Terminal của macOS, Linux:

```shell
curl -i -L "https://automationintesting.online/api/booking/" \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"roomid":1,"firstname":"Testan","lastname":"Nguyenqc","email":"qc.test@example.com","phone":"01234567890","depositpaid":false,"bookingdates":{"checkin":"2029-05-10","checkout":"2029-05-13"}}'
```

Gửi request GET:

```shell
curl -i -L "https://automationintesting.online/api/room/999999" -H "Accept: application/json"
```

- Path `/api/booking/` bị redirect nên phải có `-L`. URL có `&` phải đặt trong ngoặc kép.
- Ngày trong request đã có người đặt thì đổi sang ngày khác. Mỗi lần đặt dùng những ngày khác nhau, trừ BUG-01, BUG-03, BUG-04.
- Bản đã sửa chạy ở URL khác thì đổi `base_url` trong `env/default/default.properties` trước khi chạy lại test.
- Mục "Chạy lại sau khi sửa": phần chạy nhanh cho từng bug. Sửa xong hết thì chạy đủ 83 scenario. Nhiều thư mục thì cách nhau bằng dấu phẩy, ví dụ `.\run-tests.ps1 -Spec "specs/create_booking,specs/integration"`.
- Bug mong đợi 400: response phải là JSON và có field `error` không để trống thì test mới Pass.

Trang này nhiều người dùng chung, nên xong thì xóa booking vừa tạo. Tài khoản demo: xem [README](../README.md#chạy-test). Token nằm trong header `Set-Cookie` của lệnh đầu.

```shell
curl -i "https://automationintesting.online/api/auth/login" -H "Content-Type: application/json" -d '{"username":"<tài khoản>","password":"<mật khẩu>"}'
curl -i -X DELETE "https://automationintesting.online/api/booking/<bookingid>" -H "Cookie: token=<token>"
```

### BUG-01

**Đặt trùng lịch được khi gửi kèm mã booking của booking cũ**

| | |
|---|---|
| **API** | `POST /api/booking/` |
| **Loại** | Sai yêu cầu nghiệp vụ |
| **Yêu cầu bị sai** | R2: không được đặt trùng lịch cho cùng một phòng |
| **Ảnh hưởng** | Hai khách cùng giữ một phòng trong cùng một đêm |
| **Mong đợi** | 409, không tạo booking |
| **Thực tế** | Vẫn trả 201, tạo booking mã 15. Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-15, trùng với booking mã 14 đã có |
| **Scenario** | [TS090](../specs/create_booking/create_booking_failed_with_date_conflict.spec#L92) |
| **Chạy lại sau khi sửa** | Thư mục `create_booking`, `integration` |
| **Lưu ý khi sửa** | Test mong đợi status 409. Dùng mã khác thì báo em để thống nhất |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, từ 2029-05-10 đến 2029-05-15 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}, "bookingid": 14, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 14}` | Bước chuẩn bị |
| 2. Đặt lại y hệt, gửi kèm `bookingid` nhận ở bước 1, từ 2029-05-10 đến 2029-05-15 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}, "bookingid": 14}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}, "bookingid": 15, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 15}` | **Fail** |
| 3. Xem lịch phòng 1 sau khi gửi | `GET /api/booking/summary?roomid=1` | 200 OK<br>Lịch có thêm: 2029-05-10 đến 2029-05-15; 2029-05-10 đến 2029-05-15. Gồm cả booking ở bước 1 | **Fail** |

### BUG-02

**Đặt được phòng không tồn tại**

| | |
|---|---|
| **API** | `POST /api/booking/` |
| **Loại** | Sai yêu cầu nghiệp vụ |
| **Yêu cầu bị sai** | R2: phòng được chọn phải tồn tại |
| **Ảnh hưởng** | Khách nhận được booking cho phòng không có thật |
| **Mong đợi** | 404, không tạo booking |
| **Thực tế** | **TS039**: Vẫn trả 201, tạo booking mã 19. Lịch phòng 999999 có thêm 2029-05-10 đến 2029-05-13<br>**TS098**: Vẫn trả 201, tạo booking mã 65. Lịch phòng 999999 có thêm 2029-05-10 đến 2029-05-13 |
| **Scenario** | [TS039](../specs/create_booking/create_booking_failed_with_room_not_found.spec#L11), [TS098](../specs/integration/booking_flow_failed.spec#L14) |
| **Chạy lại sau khi sửa** | Thư mục `create_booking`, `get_booking_summary`, `get_booking_by_room`, `integration` |
| **Lưu ý khi sửa** | Chỉ sửa API đặt phòng thì không phải đổi test. Nếu đổi cả API lịch phòng sang trả 404 cho phòng không tồn tại thì báo em sửa test trước, vì test đang đọc lịch phòng 999999. Status 404 do em chọn theo chuẩn HTTP, dùng mã khác thì báo em để thống nhất |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 999999, từ 2029-05-10 đến 2029-05-13 | `POST /api/booking/`<br>`{"roomid": 999999, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}, "bookingid": 19, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 999999}, "bookingid": 19}` | **Fail** |
| 2. Xem lịch phòng 999999 sau khi gửi | `GET /api/booking/summary?roomid=999999` | 200 OK<br>Lịch có thêm: 2029-05-10 đến 2029-05-13 | **Fail** |

### BUG-03

**Tra cứu bị sót phòng đã được đặt khi ngày tra cứu chỉ trùng một phần booking**

| | |
|---|---|
| **API** | `GET /api/booking/unavailable` |
| **Loại** | Sai yêu cầu nghiệp vụ |
| **Yêu cầu bị sai** | R2: phòng phải còn trống trong toàn bộ thời gian ở |
| **Ảnh hưởng** | Người tra cứu tưởng phòng còn trống |
| **Mong đợi** | 200, danh sách có phòng đã được đặt |
| **Thực tế** | **TS008**: Trả 200 nhưng danh sách trống, thiếu phòng 1<br>**TS009**: Trả 200 nhưng danh sách trống, thiếu phòng 1<br>**TS010**: Trả 200 nhưng danh sách trống, thiếu phòng 1<br>**TS081**: Cả 2 lần đều trả 200 nhưng danh sách trống, thiếu phòng 1 |
| **Scenario** | [TS008](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L20), [TS009](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L31), [TS010](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L42), [TS081](../specs/get_booking_unavailable/get_booking_unavailable_success.spec#L63) |
| **Chạy lại sau khi sửa** | Thư mục `get_booking_unavailable`, `integration` |
| **Lưu ý khi sửa** | Tra cứu trùng hoàn toàn (TS007) hoặc bao gồm toàn bộ booking (TS011) thì đúng. Theo source code, câu lệnh SQL chỉ lấy booking nằm trọn trong khoảng tra cứu: [BookingDB.java dòng 201](https://github.com/mwinteringham/restful-booker-platform/blob/2069ba1c622c7327395d329eccdbe4e8ea90349f/booking/src/main/java/com/automationintesting/db/BookingDB.java#L201) |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, từ 2029-05-10 đến 2029-05-15 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}, "bookingid": 47, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 47}` | Bước chuẩn bị |
| 2. Tra cứu phòng đã được đặt từ 2029-05-08 đến 2029-05-12, trùng những đêm đầu của booking | `GET /api/booking/unavailable?checkin=2029-05-08&checkout=2029-05-12` | 200 OK<br>`[]` | **Fail** |

Các lần tra cứu khác cũng bị lỗi này: booking từ 2029-05-10 đến 2029-05-15, tra cứu từ 2029-05-13 đến 2029-05-17, từ 2029-05-11 đến 2029-05-14, từ 2029-05-08 đến 2029-05-11, từ 2029-05-14 đến 2029-05-17.

### BUG-04

**Không đặt được phòng khi ngày trả phòng trùng ngày nhận phòng của booking đã có**

| | |
|---|---|
| **API** | `POST /api/booking/` |
| **Loại** | Sai yêu cầu nghiệp vụ |
| **Yêu cầu bị sai** | R1: ngày trả phòng không tính là một đêm |
| **Ảnh hưởng** | Phòng còn trống nhưng khách không đặt được |
| **Mong đợi** | 201, tạo được booking |
| **Thực tế** | Trả 409, không nhận được mã booking. Chưa so lịch sau khi gửi, vì scenario dừng khi thấy không đặt được phòng |
| **Scenario** | [TS043](../specs/create_booking/create_booking_success_beside_old_booking.spec#L22) |
| **Chạy lại sau khi sửa** | Thư mục `create_booking`, `integration` |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, từ 2029-05-10 đến 2029-05-15 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}, "bookingid": 30, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 30}` | Bước chuẩn bị |
| 2. Đặt phòng 1, trả phòng đúng ngày booking trên nhận phòng, từ 2029-05-08 đến 2029-05-10 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-08", "checkout": "2029-05-10"}}` | 409 Conflict<br>Không có body | **Fail** |

### BUG-05

**Không gửi email hoặc số điện thoại vẫn đặt được phòng**

| | |
|---|---|
| **API** | `POST /api/booking/` |
| **Loại** | Sai yêu cầu nghiệp vụ |
| **Yêu cầu bị sai** | R3: email và số điện thoại là bắt buộc |
| **Ảnh hưởng** | Có booking mà không liên hệ được với khách |
| **Mong đợi** | 400, không tạo booking |
| **Thực tế** | **TS023**: <br>- email bị thiếu: vẫn trả 201, tạo booking mã 17<br>- email để trống: trả 400, không nhận được mã booking<br>- email không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13<br>**TS024**: <br>- số điện thoại bị thiếu: vẫn trả 201, tạo booking mã 18<br>- số điện thoại để trống: trả 400, không nhận được mã booking<br>- số điện thoại không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13 |
| **Scenario** | [TS023](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L45), [TS024](../specs/create_booking/create_booking_failed_with_invalid_guest.spec#L60) |
| **Chạy lại sau khi sửa** | Thư mục `create_booking` |

Cách tái hiện:

Bước 3 dùng cùng ngày với bước 1, nên phải xóa booking của bước 1 hoặc đổi sang ngày khác rồi mới gửi.

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, không gửi `email`, từ 2029-05-10 đến 2029-05-13 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}, "bookingid": 17, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 17}` | **Fail** |
| 2. Xem lịch phòng 1 sau khi gửi | `GET /api/booking/summary?roomid=1` | 200 OK<br>Lịch có thêm: 2029-05-10 đến 2029-05-13 | **Fail** |
| 3. Đặt phòng 1, không gửi `phone`, từ 2029-05-10 đến 2029-05-13 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}, "bookingid": 18, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 18}` | **Fail** |

Field có gửi nhưng để trống hoặc là null thì hệ thống đã từ chối đúng với status 400.

### BUG-06

**Không gửi thông tin đặt cọc, hoặc gửi kiểu số, vẫn đặt được phòng**

| | |
|---|---|
| **API** | `POST /api/booking/` |
| **Loại** | Khác Swagger |
| **Yêu cầu bị sai** | Swagger: `depositpaid` là bắt buộc, kiểu boolean |
| **Ảnh hưởng** | Thông tin đặt cọc được lưu sai: không gửi thì lưu false, gửi 123 thì lưu true |
| **Mong đợi** | 400, không tạo booking |
| **Thực tế** | **TS029**: Vẫn trả 201, tạo booking mã 33. Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13<br>**TS030**: <br>- đặt cọc là chữ: trả 400, không nhận được mã booking<br>- đặt cọc là số: vẫn trả 201, tạo booking mã 37<br>- đặt cọc không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-24 đến 2029-05-27 |
| **Scenario** | [TS029](../specs/create_booking/validation_request_body.spec#L21), [TS030](../specs/create_booking/validation_request_body.spec#L62) |
| **Chạy lại sau khi sửa** | Thư mục `create_booking` |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, không gửi `depositpaid`, từ 2029-05-10 đến 2029-05-13 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}, "bookingid": 33, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 33}` | **Fail** |
| 2. Đặt phòng 1, `depositpaid` là 123, từ 2029-05-24 đến 2029-05-27 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": 123, "bookingdates": {"checkin": "2029-05-24", "checkout": "2029-05-27"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-24", "checkout": "2029-05-27"}, "bookingid": 37, "depositpaid": true, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 37}` | **Fail** |

### BUG-07

**Tên, họ, số điện thoại gửi kiểu số vẫn đặt được phòng**

| | |
|---|---|
| **API** | `POST /api/booking/` |
| **Loại** | Khác Swagger |
| **Yêu cầu bị sai** | Swagger: `firstname`, `lastname`, `phone` là string |
| **Ảnh hưởng** | Tên, họ gửi số 12345 được tự đổi thành chữ, người gọi API không biết mình gửi sai kiểu |
| **Mong đợi** | 400, không tạo booking |
| **Thực tế** | - tên là số: vẫn trả 201, tạo booking mã 34<br>- họ là số: vẫn trả 201, tạo booking mã 35<br>- email là số: trả 400, không nhận được mã booking<br>- số điện thoại kiểu số: vẫn trả 201, tạo booking mã 36<br>- phần ngày là chữ: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13; 2029-05-24 đến 2029-05-27; 2029-06-21 đến 2029-06-24 |
| **Scenario** | [TS087](../specs/create_booking/validation_request_body.spec#L45) |
| **Chạy lại sau khi sửa** | Thư mục `create_booking` |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, `firstname` là số, từ 2029-05-10 đến 2029-05-13 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": 12345, "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}, "bookingid": 34, "depositpaid": false, "firstname": "12345", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 34}` | **Fail** |
| 2. Đặt phòng 1, `lastname` là số, từ 2029-05-24 đến 2029-05-27 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": 12345, "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-24", "checkout": "2029-05-27"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-24", "checkout": "2029-05-27"}, "bookingid": 35, "depositpaid": false, "firstname": "Testan", "lastname": "12345", "roomid": 1}, "bookingid": 35}` | **Fail** |
| 3. Đặt phòng 1, `phone` là số, từ 2029-06-21 đến 2029-06-24 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": 12345678901, "depositpaid": false, "bookingdates": {"checkin": "2029-06-21", "checkout": "2029-06-24"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-06-21", "checkout": "2029-06-24"}, "bookingid": 36, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 36}` | **Fail** |

### BUG-08

**Tra cứu phòng không tồn tại (999999, 0) bị lỗi 500**

| | |
|---|---|
| **API** | `GET /api/room/{roomid}` |
| **Loại** | Trả sai status code |
| **Yêu cầu bị sai** | Source code: không tìm thấy phòng thì trả 404 |
| **Ảnh hưởng** | Dễ nhầm phòng không tồn tại với lỗi hệ thống |
| **Mong đợi** | 404 |
| **Thực tế** | **TS002**: Trả 500<br>**TS003**: <br>- Mã phòng abc: trả 404, có thông báo lỗi<br>- Mã phòng 0: trả 500<br>- Mã phòng -1: trả 404, có thông báo lỗi |
| **Scenario** | [TS002](../specs/get_room/get_room_failed.spec#L10), [TS003](../specs/get_room/get_room_failed.spec#L18) |
| **Chạy lại sau khi sửa** | Thư mục `get_room`, `integration` |
| **Lưu ý khi sửa** | Mã `abc` và `-1` đang trả 404 kèm thông báo lỗi. Sửa mà hai mã này trả 404 không có body thì TS003 vẫn Fail |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Tra cứu phòng 999999 | `GET /api/room/999999` | 500 Internal Server Error<br>`{"status": 500, "error": "Internal Server Error", "path": "/room/999999"}` | **Fail** |
| 2. Tra cứu phòng 0 | `GET /api/room/0` | 500 Internal Server Error<br>`{"status": 500, "error": "Internal Server Error", "path": "/room/0"}` | **Fail** |

### BUG-09

**Mã phòng `abc` bị lỗi 500**

| | |
|---|---|
| **API** | `GET /api/booking/summary`, `GET /api/booking/` |
| **Loại** | Trả sai status code |
| **Yêu cầu bị sai** | Swagger, phần tạo booking: `roomid` là số nguyên |
| **Ảnh hưởng** | Người gọi API không biết mã phòng bị sai. Có nguy cơ SQL injection, chưa thử |
| **Mong đợi** | 400, có thông báo lỗi |
| **Thực tế** | **TS078**: Mã phòng abc: trả 500. Tuần 3 còn thử mã 0 và -1, tuần này chưa đưa vào vì chưa chốt kết quả mong đợi<br>**TS095**: Mã phòng abc: trả 500. Tuần 3 còn thử mã 0 và -1, tuần này chưa đưa vào vì chưa chốt kết quả mong đợi |
| **Scenario** | [TS078](../specs/get_booking_summary/get_booking_summary_failed.spec#L14), [TS095](../specs/get_booking_by_room/get_booking_by_room_failed.spec#L15) |
| **Chạy lại sau khi sửa** | Thư mục `get_booking_summary`, `get_booking_by_room`, `integration` |
| **Lưu ý khi sửa** | Source code ghép thẳng mã phòng vào câu lệnh SQL, nên có nguy cơ SQL injection: [BookingDB.java dòng 85](https://github.com/mwinteringham/restful-booker-platform/blob/2069ba1c622c7327395d329eccdbe4e8ea90349f/booking/src/main/java/com/automationintesting/db/BookingDB.java#L85) và [dòng 189](https://github.com/mwinteringham/restful-booker-platform/blob/2069ba1c622c7327395d329eccdbe4e8ea90349f/booking/src/main/java/com/automationintesting/db/BookingDB.java#L189). Chưa thử trên trang |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Tra cứu lịch phòng `abc` | `GET /api/booking/summary?roomid=abc` | 500 Internal Server Error<br>`{"status": 500, "error": "Internal Server Error", "path": "/booking/summary"}` | **Fail** |
| 2. Xem booking của phòng `abc`, gửi kèm header `Cookie: token=<token admin>` | `GET /api/booking/?roomid=abc` | 500 Internal Server Error<br>`{"status": 500, "error": "Internal Server Error", "path": "/booking/"}` | **Fail** |

### BUG-10

**Tra cứu với ngày sai định dạng bị lỗi 500**

| | |
|---|---|
| **API** | `GET /api/booking/unavailable` |
| **Loại** | Trả sai status code |
| **Yêu cầu bị sai** | Swagger, phần tạo booking: ngày có dạng YYYY-MM-DD |
| **Ảnh hưởng** | Người gọi API không biết ngày bị sai |
| **Mong đợi** | 400, có thông báo lỗi |
| **Thực tế** | Cả 6 lần đều trả 500 |
| **Scenario** | [TS015](../specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L25) |
| **Chạy lại sau khi sửa** | Thư mục `get_booking_unavailable`, `integration` |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Tra cứu với ngày nhận phòng là chữ | `GET /api/booking/unavailable?checkin=abc&checkout=2029-05-15` | 500 Internal Server Error<br>`{"status": 500, "error": "Internal Server Error", "path": "/booking/unavailable"}` | **Fail** |
| 2. Tra cứu với ngày nhận phòng không có thật | `GET /api/booking/unavailable?checkin=2029-13-45&checkout=2029-05-15` | 500 Internal Server Error<br>`{"status": 500, "error": "Internal Server Error", "path": "/booking/unavailable"}` | **Fail** |
| 3. Tra cứu với ngày nhận phòng dạng DD/MM/YYYY | `GET /api/booking/unavailable?checkin=10/05/2029&checkout=2029-05-15` | 500 Internal Server Error<br>`{"status": 500, "error": "Internal Server Error", "path": "/booking/unavailable"}` | **Fail** |

Ngày trả phòng sai định dạng cũng bị lỗi 500: `GET /api/booking/unavailable?checkin=2029-05-10&checkout=abc`, `GET /api/booking/unavailable?checkin=2029-05-10&checkout=2029-13-45`, `GET /api/booking/unavailable?checkin=2029-05-10&checkout=15/05/2029`.

### BUG-11

**Đặt phòng không gửi phần ngày bị lỗi 500**

| | |
|---|---|
| **API** | `POST /api/booking/` |
| **Loại** | Trả sai status code |
| **Yêu cầu bị sai** | R1: ngày nhận phòng và ngày trả phòng là bắt buộc |
| **Ảnh hưởng** | Người gọi API không biết mình gửi thiếu ngày |
| **Mong đợi** | 400, có thông báo lỗi |
| **Thực tế** | - không gửi phần ngày: trả 500, không nhận được mã booking<br>- có phần ngày nhưng để trống: trả 400, không nhận được mã booking<br>Lịch phòng 1 không đổi |
| **Scenario** | [TS088](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L77) |
| **Chạy lại sau khi sửa** | Thư mục `create_booking` |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, không gửi `bookingdates` | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false}` | 500 Internal Server Error<br>`{"status": 500, "error": "Internal Server Error", "path": "/booking/"}` | **Fail** |

### BUG-13

**Đặt được phòng cho ngày đã qua**

| | |
|---|---|
| **API** | `POST /api/booking/` |
| **Loại** | Đề không ghi rõ, em hiểu là phải từ chối |
| **Căn cứ** | Đề không ghi rõ. Em suy ra từ thực tế: ngày đã qua thì không ở được nữa |
| **Ảnh hưởng** | Có booking cho ngày đã qua |
| **Mong đợi** | 409, không tạo booking |
| **Thực tế** | Vẫn trả 201, tạo booking mã 16. Lịch phòng 1 có thêm 2024-11-01 đến 2024-11-03 |
| **Scenario** | [TS038](../specs/create_booking/create_booking_failed_with_invalid_dates.spec#L51) |
| **Chạy lại sau khi sửa** | Thư mục `create_booking` |
| **Lưu ý khi sửa** | Status 409 do em chọn, vì source code trả 409 cho các cặp ngày không hợp lệ khác. Dùng mã khác thì báo em để thống nhất |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, từ 2024-11-01 đến 2024-11-03 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2024-11-01", "checkout": "2024-11-03"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2024-11-01", "checkout": "2024-11-03"}, "bookingid": 16, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 16}` | **Fail** |
| 2. Xem lịch phòng 1 sau khi gửi | `GET /api/booking/summary?roomid=1` | 200 OK<br>Lịch có thêm: 2024-11-01 đến 2024-11-03 | **Fail** |
