# Automation test API đặt phòng khách sạn

Bài tập tuần 4, Automation Testing bằng Gauge và Java. Phạm vi: API.
Hệ thống được test: https://automationintesting.online

Báo cáo này có bản [PDF](docs/BaoCao_KetQuaTest_Tuan4.pdf) và [Word](docs/BaoCao_KetQuaTest_Tuan4.docx), kèm ảnh evidence của từng bug.

**Mục lục:** [Kết quả](#kết-quả) · [Danh sách bug](#danh-sách-bug) · [Kết quả scenario](#kết-quả-scenario) · [Chi tiết bug](#chi-tiết-bug) · [Cách đọc spec](#cách-đọc-spec) · [Chạy test](#chạy-test)

## Kết quả

**Kết luận: chưa nên release.**

**86 scenario** tự động. Chạy đủ ngày 31/12/2026: **66 Pass (76.7%), 20 Fail (23.3%), 0 Skipped**.

| | |
|---|---|
| **Lý do** | Còn 5 bug sai yêu cầu của đề về ngày nhận và trả phòng (R1), phòng và trùng lịch (R2), thông tin khách (R3):<br>- BUG-01: đặt trùng lịch được khi gửi kèm mã booking của booking cũ<br>- BUG-02: đặt được phòng không tồn tại<br>- BUG-03: tra cứu bị sót phòng đã được đặt<br>- BUG-04: ngày trả phòng trùng ngày nhận phòng của booking đã có thì không đặt được<br>- BUG-05: không gửi email hoặc số điện thoại vẫn đặt được |
| **Đề xuất** | Sửa BUG-01 đến BUG-05 trước, rồi chạy lại đủ 86 scenario, vì sửa có thể ảnh hưởng cả scenario đang Pass |
| **Cần xác nhận** | BUG-13: có cho đặt phòng cho ngày đã qua không? Đề không ghi rõ, em đang hiểu là không |
| **Cần dev xem sớm** | BUG-09 có nguy cơ SQL injection, tức là người ngoài có thể đọc hoặc sửa dữ liệu. Em thấy từ source code, chưa thử trên trang, nên cần dev xác nhận trước khi release |
| **Không đưa vào** | 5 scenario của tuần 3: 3 scenario giống scenario khác, 2 scenario không có phòng phù hợp để thử. Chi tiết ở [Scenario không đưa vào bài này](#scenario-không-đưa-vào-bài-này) |

![86 scenario: 66 Pass, 20 Fail, 12 bug. Tỷ lệ Pass theo từng API](docs/images/test-result.png)

| API | Scenario | Pass | Fail | % Pass | Thư mục trong `specs/` |
|---|---|---|---|---|---|
| Tra cứu phòng: `GET /api/room/{roomid}` | 4 | 2 | 2 | 50% | `get_room` |
| Tra cứu lịch phòng: `GET /api/booking/summary` | 5 | 4 | 1 | 80% | `get_booking_summary` |
| Tra cứu phòng đã được đặt: `GET /api/booking/unavailable` | 15 | 10 | 5 | 67% | `get_booking_unavailable` |
| Tạo booking: `POST /api/booking/` | 42 | 32 | 10 | 76% | `create_booking` |
| Xem booking theo mã: `GET /api/booking/{bookingid}` | 6 | 6 | 0 | 100% | `get_booking_by_id` |
| Xem booking của phòng: `GET /api/booking/?roomid=` | 6 | 5 | 1 | 83% | `get_booking_by_room` |
| Dữ liệu khớp giữa các API | 8 | 7 | 1 | 88% | `integration` |

Kết quả mong đợi không sửa theo kết quả chạy. So với tuần 3 có đổi ở TS016, TS017 và mã phòng 0, -1 khi tra cứu lịch hoặc booking: từ 400 thành 200 với danh sách trống, vì đề không quy định và source code trả như vậy. Những điểm khác với bài tuần 3 và phần chưa kiểm tra được ghi ở [giới hạn](docs/notes.md#giới-hạn).

TS050, TS051, TS058, TS080 Fail thì tự chạy lại, tổng cộng tối đa 3 lần, vì người khác có thể đặt phòng đúng lúc đó.

Request và response của từng scenario nằm trong báo cáo Gauge: tải repo về rồi mở `reports/html-report/index.html`. Response đăng nhập và xem booking được che, vì có token hoặc thông tin khách. Response dài hơn 1000 ký tự bị cắt bớt trong báo cáo, còn test vẫn so trên toàn bộ response. Trong báo cáo Gauge, màu đỏ là Fail và màu xanh là Pass. Scenario tên "… thất bại" màu xanh nghĩa là hệ thống từ chối đúng.

## Danh sách bug

| Bug | Lỗi | Cách tái hiện | Mong đợi | Thực tế | Ảnh hưởng | Scenario |
|---|---|---|---|---|---|---|
| **Sai yêu cầu nghiệp vụ** | | | | | | |
| [BUG-01](#bug-01) | Đặt trùng lịch được khi gửi kèm mã booking của booking cũ | 1. Đặt phòng 1 từ 2029-05-10 đến 2029-05-15<br>2. Gửi lại y hệt, thêm `bookingid` vừa nhận | 409, không tạo booking | **201, tạo thêm booking trùng ngày** | Hai khách cùng giữ một phòng trong cùng một đêm | [TS090](specs/create_booking/create_booking_failed_with_date_conflict.spec#L73) |
| [BUG-02](#bug-02) | Đặt được phòng không tồn tại | Đặt phòng với `roomid` là 999999 | 404, không tạo booking | **201, vẫn tạo booking** | Khách nhận được booking cho phòng không có thật | [TS039](specs/create_booking/create_booking_failed_with_room_not_found.spec#L9), [TS098](specs/integration/booking_flow_failed.spec#L12) |
| [BUG-03](#bug-03) | Tra cứu bị sót phòng đã được đặt khi ngày tra cứu chỉ trùng một phần booking | 1. Đặt phòng 1 từ 2029-05-10 đến 2029-05-15<br>2. Tra cứu phòng đã được đặt từ 2029-05-08 đến 2029-05-12 | 200, danh sách có phòng đã được đặt | **200, danh sách trống** | Người tra cứu tưởng phòng còn trống, đến lúc đặt mới bị từ chối | [TS008](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L18), [TS009](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L26), [TS010](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L34), [TS081](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L50) |
| [BUG-04](#bug-04) | Không đặt được phòng khi ngày trả phòng trùng ngày nhận phòng của booking đã có | 1. Đặt phòng 1 từ 2029-05-10 đến 2029-05-15<br>2. Đặt phòng 1 từ 2029-05-08 đến 2029-05-10 | 201, tạo được booking | **409, bị từ chối** | Phòng còn trống nhưng khách không đặt được | [TS043](specs/create_booking/create_booking_success_beside_old_booking.spec#L16) |
| [BUG-05](#bug-05) | Không gửi email hoặc số điện thoại vẫn đặt được phòng | Đặt phòng, không gửi `email` hoặc không gửi `phone` | 400, không tạo booking | **201, vẫn tạo booking** | Có booking mà không liên hệ được với khách | [TS023](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L37), [TS024](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L50) |
| **Khác Swagger** | | | | | | |
| [BUG-06](#bug-06) | Không gửi thông tin đặt cọc, hoặc gửi kiểu số, vẫn đặt được phòng | Đặt phòng, không gửi `depositpaid` hoặc gửi 123 | 400, không tạo booking | **201, vẫn tạo booking** | Thông tin đặt cọc được lưu sai: không gửi thì lưu là chưa cọc (false), gửi 123 thì lưu là đã cọc (true) | [TS029](specs/create_booking/validation_request_body.spec#L12), [TS030](specs/create_booking/validation_request_body.spec#L49) |
| [BUG-07](#bug-07) | Tên, họ, số điện thoại gửi kiểu số vẫn đặt được phòng | Đặt phòng, gửi `firstname`, `lastname` hoặc `phone` là số | 400, không tạo booking | **201, vẫn tạo booking** | Tên, họ gửi số 12345 được tự đổi thành chữ, người gọi API không biết mình gửi sai kiểu | [TS087](specs/create_booking/validation_request_body.spec#L34) |
| **Trả sai status code** | | | | | | |
| [BUG-08](#bug-08) | Tra cứu phòng không tồn tại (999999, 0) bị lỗi 500 | Tra cứu phòng 999999 hoặc phòng 0 | 404 | **500** | Người gọi API tưởng hệ thống bị lỗi, không biết là phòng không tồn tại | [TS002](specs/get_room/get_room_failed.spec#L9), [TS003](specs/get_room/get_room_failed.spec#L15) |
| [BUG-09](#bug-09) | Mã phòng `abc` bị lỗi 500 | Tra cứu lịch hoặc xem booking của phòng `abc` | 400, có thông báo lỗi | **500** | Có nguy cơ người ngoài đọc hoặc sửa được dữ liệu (SQL injection), chưa thử. Người gọi API cũng không biết mã phòng bị sai | [TS078](specs/get_booking_summary/get_booking_summary_failed.spec#L13), [TS095](specs/get_booking_by_room/get_booking_by_room_failed.spec#L13) |
| [BUG-10](#bug-10) | Tra cứu với ngày sai định dạng bị lỗi 500 | Tra cứu phòng đã được đặt với ngày sai định dạng, ví dụ `checkin=abc` | 400, có thông báo lỗi | **500** | Người gọi API không biết ngày bị sai | [TS015](specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L24) |
| [BUG-11](#bug-11) | Đặt phòng không gửi phần ngày bị lỗi 500 | Đặt phòng, không gửi `bookingdates` | 400, có thông báo lỗi | **500, không tạo booking** | Người gọi API không biết mình gửi thiếu ngày | [TS088](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L71) |
| **Đề không ghi rõ, em hiểu là phải từ chối** | | | | | | |
| [BUG-13](#bug-13) | Đặt được phòng cho ngày đã qua | Đặt phòng từ 2024-11-01 đến 2024-11-03 | 409, không tạo booking | **201, vẫn tạo booking** | Khách có booking nhưng không ở được, vì ngày đã qua | [TS038](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L45) |

"Người gọi API" là phần mềm gửi request, ví dụ trang đặt phòng. Bài này chỉ test API, chưa kiểm tra khách thấy gì trên trang.

Mã bug giữ theo tuần 3. BUG-12 (tra cứu phòng đã được đặt với ngày trả phòng trùng hoặc trước ngày nhận phòng vẫn trả 200) không tính là bug: đề không quy định cho phần tra cứu, còn source code trả danh sách trống. Vì sao mong đợi mã lỗi đó: xem [notes.md](docs/notes.md#căn-cứ-của-kết-quả-mong-đợi).

## Kết quả scenario

Mã và tên lấy từ bài tuần 3.

- "Không nhận được mã booking": response không có mã booking. Booking có bị lưu hay không thì xem phần lịch phòng.
- "Có thông báo lỗi": response có field `error` không để trống. Chưa kiểm tra nội dung lỗi.
- "Thông tin trả về đúng như đã gửi": không gồm email và số điện thoại, vì hệ thống không trả về hai thông tin này.
- Tên trong spec có thể khác vài chữ so với tên tuần 3.

### Tra cứu phòng

| Mã | Test Scenario | Kết quả thực tế | Kết quả | Evidence |
|---|---|---|---|---|
| [TS001](specs/get_room/get_room_success.spec#L7) | Tra cứu phòng thành công khi phòng tồn tại | Trả 200, có đủ thông tin của phòng 1 | ✅ Pass | [Ảnh](docs/evidence/TS001.png) |
| [TS002](specs/get_room/get_room_failed.spec#L9) | Tra cứu phòng thất bại khi phòng không tồn tại | Trả 500 | ❌ **Fail** [BUG-08](#bug-08) | [Ảnh](docs/evidence/TS002.png) |
| [TS003](specs/get_room/get_room_failed.spec#L15) | Tra cứu phòng thất bại khi mã phòng không hợp lệ | - Mã phòng abc: trả 404, có thông báo lỗi<br>- Mã phòng 0: trả 500<br>- Mã phòng -1: trả 404, có thông báo lỗi | ❌ **Fail** [BUG-08](#bug-08) | [Ảnh](docs/evidence/TS003.png) |
| [TS077](specs/get_room/get_room_failed.spec#L29) | Tra cứu phòng thất bại khi gửi sai method | - Tra cứu phòng 1: trả 200<br>- Tra cứu phòng 1, gửi sai method POST: trả 405, có thông báo lỗi, thông tin phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS077.png) |

### Tra cứu lịch phòng

| Mã | Test Scenario | Kết quả thực tế | Kết quả | Evidence |
|---|---|---|---|---|
| [TS004](specs/get_booking_summary/get_booking_summary_success.spec#L9) | Tra cứu lịch phòng thành công khi phòng đã có người đặt | Trả 200, lịch có khoảng ngày 2029-05-10 đến 2029-05-13, không lộ thông tin khách | ✅ Pass | [Ảnh](docs/evidence/TS004.png) |
| [TS006](specs/get_booking_summary/get_booking_summary_failed.spec#L7) | Tra cứu lịch phòng thất bại khi thiếu mã phòng | Trả 400, có thông báo lỗi | ✅ Pass | [Ảnh](docs/evidence/TS006.png) |
| [TS078](specs/get_booking_summary/get_booking_summary_failed.spec#L13) | Tra cứu lịch phòng thất bại khi mã phòng không hợp lệ | Mã phòng abc: trả 500 | ❌ **Fail** [BUG-09](#bug-09) | [Ảnh](docs/evidence/TS078.png) |
| [TS079](specs/get_booking_summary/get_booking_summary_success_no_booking.spec#L7) | Tra cứu lịch phòng không thấy ngày nào được đặt khi phòng không tồn tại | Mã phòng 888888, 0, -1: cả 3 lần đều trả 200, lịch không có ngày nào được đặt | ✅ Pass | [Ảnh](docs/evidence/TS079.png) |
| [TS080](specs/get_booking_summary/get_booking_summary_failed.spec#L19) | Tra cứu lịch phòng thất bại khi gửi sai method | Trả 405, có thông báo lỗi, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS080.png) |

### Tra cứu phòng đã được đặt

| Mã | Test Scenario | Kết quả thực tế | Kết quả | Evidence |
|---|---|---|---|---|
| [TS007](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L9) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu trùng hoàn toàn với booking | Trả 200, danh sách có phòng 1, mã phòng trong danh sách đều là số | ✅ Pass | [Ảnh](docs/evidence/TS007.png) |
| [TS008](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L18) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu trùng những đêm đầu của booking | Trả 200 nhưng danh sách trống, thiếu phòng 1 | ❌ **Fail** [BUG-03](#bug-03) | [Ảnh](docs/evidence/TS008.png) |
| [TS009](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L26) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu trùng những đêm cuối của booking | Trả 200 nhưng danh sách trống, thiếu phòng 1 | ❌ **Fail** [BUG-03](#bug-03) | [Ảnh](docs/evidence/TS009.png) |
| [TS010](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L34) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu nằm trong thời gian của booking | Trả 200 nhưng danh sách trống, thiếu phòng 1 | ❌ **Fail** [BUG-03](#bug-03) | [Ảnh](docs/evidence/TS010.png) |
| [TS011](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L42) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu bao gồm toàn bộ thời gian của booking | Trả 200, danh sách có phòng 1 | ✅ Pass | [Ảnh](docs/evidence/TS011.png) |
| [TS012](specs/get_booking_unavailable/get_booking_unavailable_success_beside_old_booking.spec#L9) | Tra cứu danh sách phòng đã được đặt không thấy phòng 1 khi ngày trả trùng ngày nhận của booking | Trả 200, danh sách không có phòng 1. Cần chạy lại sau khi sửa [BUG-03](#bug-03), vì bug này cũng làm phòng bị sót | ✅ Pass | [Ảnh](docs/evidence/TS012.png) |
| [TS013](specs/get_booking_unavailable/get_booking_unavailable_success_beside_old_booking.spec#L15) | Tra cứu danh sách phòng đã được đặt không thấy phòng 1 khi ngày nhận trùng ngày trả của booking | Trả 200, danh sách không có phòng 1. Cần chạy lại sau khi sửa [BUG-03](#bug-03), vì bug này cũng làm phòng bị sót | ✅ Pass | [Ảnh](docs/evidence/TS013.png) |
| [TS014](specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L7) | Tra cứu danh sách phòng đã được đặt thất bại khi thiếu ngày nhận hoặc ngày trả | Cả 2 lần đều trả 400, có thông báo lỗi | ✅ Pass | [Ảnh](docs/evidence/TS014.png) |
| [TS015](specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L24) | Tra cứu danh sách phòng đã được đặt thất bại khi ngày sai định dạng | Cả 6 lần đều trả 500 | ❌ **Fail** [BUG-10](#bug-10) | [Ảnh](docs/evidence/TS015.png) |
| [TS016](specs/get_booking_unavailable/get_booking_unavailable_success_no_room.spec#L13) | Tra cứu danh sách phòng đã được đặt không thấy phòng nào khi ngày trả trùng ngày nhận | Trả 200, danh sách trống. Tuần 3 em mong đợi 400, nay đổi theo source code | ✅ Pass | [Ảnh](docs/evidence/TS016.png) |
| [TS017](specs/get_booking_unavailable/get_booking_unavailable_success_no_room.spec#L21) | Tra cứu danh sách phòng đã được đặt không thấy phòng nào khi ngày trả trước ngày nhận | Trả 200, danh sách trống. Tuần 3 em mong đợi 400, nay đổi theo source code | ✅ Pass | [Ảnh](docs/evidence/TS017.png) |
| [TS081](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L50) | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu chỉ trùng 1 đêm với booking | Cả 2 lần đều trả 200 nhưng danh sách trống, thiếu phòng 1 | ❌ **Fail** [BUG-03](#bug-03) | [Ảnh](docs/evidence/TS081.png) |
| [TS082](specs/get_booking_unavailable/get_booking_unavailable_success_no_room.spec#L7) | Tra cứu danh sách phòng đã được đặt không thấy phòng nào khi chưa có ai đặt phòng trong những ngày đó | Trả 200, danh sách không có phòng nào | ✅ Pass | [Ảnh](docs/evidence/TS082.png) |
| [TS083](specs/get_booking_unavailable/get_booking_unavailable_success_many_rooms.spec#L11) | Tra cứu danh sách phòng đã được đặt thấy đủ các phòng khi có nhiều phòng được đặt trong những ngày đó | Trả 200, danh sách có phòng 1 đúng một lần, danh sách có phòng 2 đúng một lần, danh sách không có phòng 3 | ✅ Pass | [Ảnh](docs/evidence/TS083.png) |
| [TS084](specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L16) | Tra cứu danh sách phòng đã được đặt thất bại khi gửi sai method | Trả 405, có thông báo lỗi, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS084.png) |

### Tạo booking

| Mã | Test Scenario | Kết quả thực tế | Kết quả | Evidence |
|---|---|---|---|---|
| [TS018](specs/create_booking/create_booking_success.spec#L10) | Tạo booking thành công khi thông tin đặt phòng đầy đủ và hợp lệ | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, đủ thông tin, đúng kiểu dữ liệu, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13 | ✅ Pass | [Ảnh](docs/evidence/TS018.png) |
| [TS019](specs/create_booking/create_booking_success.spec#L31) | Tạo booking thành công khi tên, họ, số điện thoại ngắn nhất được phép | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13 | ✅ Pass | [Ảnh](docs/evidence/TS019.png) |
| [TS020](specs/create_booking/create_booking_success.spec#L44) | Tạo booking thành công khi tên, họ, số điện thoại dài nhất được phép | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13 | ✅ Pass | [Ảnh](docs/evidence/TS020.png) |
| [TS021](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L11) | Tạo booking thất bại khi thiếu hoặc để trống tên | Cả 3 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS021.png) |
| [TS022](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L24) | Tạo booking thất bại khi thiếu hoặc để trống họ | Cả 3 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS022.png) |
| [TS023](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L37) | Tạo booking thất bại khi thiếu hoặc để trống email | - email bị thiếu: vẫn trả 201, tạo booking mã 78<br>- email để trống: trả 400, không nhận được mã booking<br>- email không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13 | ❌ **Fail** [BUG-05](#bug-05) | [Ảnh](docs/evidence/TS023.png) |
| [TS024](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L50) | Tạo booking thất bại khi thiếu hoặc để trống số điện thoại | - số điện thoại bị thiếu: vẫn trả 201, tạo booking mã 79<br>- số điện thoại để trống: trả 400, không nhận được mã booking<br>- số điện thoại không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13 | ❌ **Fail** [BUG-05](#bug-05) | [Ảnh](docs/evidence/TS024.png) |
| [TS025](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L63) | Tạo booking thất bại khi tên, họ hoặc số điện thoại quá ngắn | Cả 3 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS025.png) |
| [TS026](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L76) | Tạo booking thất bại khi tên, họ hoặc số điện thoại quá dài | Cả 3 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS026.png) |
| [TS027](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L89) | Tạo booking thất bại khi email sai định dạng | Cả 4 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS027.png) |
| [TS028](specs/create_booking/create_booking_success.spec#L57) | Tạo booking thành công khi khách đã cọc hoặc chưa cọc | Cả 2 lần đều trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13 và 2029-05-14 đến 2029-05-17 | ✅ Pass | [Ảnh](docs/evidence/TS028.png) |
| [TS029](specs/create_booking/validation_request_body.spec#L12) | Tạo booking thất bại khi thiếu thông tin đặt cọc | Vẫn trả 201, tạo booking mã 104. Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13 | ❌ **Fail** [BUG-06](#bug-06) | [Ảnh](docs/evidence/TS029.png) |
| [TS030](specs/create_booking/validation_request_body.spec#L49) | Tạo booking thất bại khi thông tin đặt cọc không hợp lệ | - đặt cọc là chữ: trả 400, không nhận được mã booking<br>- đặt cọc là số: vẫn trả 201, tạo booking mã 108<br>- đặt cọc không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-24 đến 2029-05-27 | ❌ **Fail** [BUG-06](#bug-06) | [Ảnh](docs/evidence/TS030.png) |
| [TS031](specs/create_booking/create_booking_success.spec#L74) | Tạo booking thành công khi khách ở 1 đêm | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-11 | ✅ Pass | [Ảnh](docs/evidence/TS031.png) |
| [TS032](specs/create_booking/create_booking_success.spec#L80) | Tạo booking thành công khi khách ở nhiều đêm | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-17 | ✅ Pass | [Ảnh](docs/evidence/TS032.png) |
| [TS033](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L11) | Tạo booking thất bại khi thiếu ngày nhận | Trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS033.png) |
| [TS034](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L22) | Tạo booking thất bại khi thiếu ngày trả | Trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS034.png) |
| [TS035](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L55) | Tạo booking thất bại khi ngày sai định dạng | Cả 6 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS035.png) |
| [TS036](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L33) | Tạo booking thất bại khi ngày trả trùng ngày nhận | Trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS036.png) |
| [TS037](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L39) | Tạo booking thất bại khi ngày trả trước ngày nhận | Trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS037.png) |
| [TS038](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L45) | Tạo booking thất bại khi ngày nhận phòng đã qua | Vẫn trả 201, tạo booking mã 68. Lịch phòng 1 có thêm 2024-11-01 đến 2024-11-03 | ❌ **Fail** [BUG-13](#bug-13) | [Ảnh](docs/evidence/TS038.png) |
| [TS039](specs/create_booking/create_booking_failed_with_room_not_found.spec#L9) | Tạo booking thất bại khi phòng không tồn tại | Vẫn trả 201, tạo booking mã 87. Lịch phòng 999999 có thêm 2029-05-10 đến 2029-05-13 | ❌ **Fail** [BUG-02](#bug-02) | [Ảnh](docs/evidence/TS039.png) |
| [TS040](specs/create_booking/validation_request_body.spec#L23) | Tạo booking thất bại khi thiếu mã phòng | Trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS040.png) |
| [TS041](specs/create_booking/validation_request_body.spec#L62) | Tạo booking thất bại khi mã phòng không hợp lệ | Cả 3 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi, lịch phòng 0 không đổi, lịch phòng -1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS041.png) |
| [TS042](specs/create_booking/create_booking_success_beside_old_booking.spec#L10) | Tạo booking thành công khi nhận phòng đúng ngày booking cũ trả phòng | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-15 đến 2029-05-17 | ✅ Pass | [Ảnh](docs/evidence/TS042.png) |
| [TS043](specs/create_booking/create_booking_success_beside_old_booking.spec#L16) | Tạo booking thành công khi trả phòng đúng ngày booking cũ nhận phòng | Trả 409, không nhận được mã booking. Chưa so lịch sau khi gửi, vì response 409 không có body nên scenario dừng ở bước kiểm tra Content-Type | ❌ **Fail** [BUG-04](#bug-04) | [Ảnh](docs/evidence/TS043.png) |
| [TS044](specs/create_booking/create_booking_success_beside_old_booking.spec#L22) | Tạo booking thành công khi trùng ngày với booking cũ nhưng khác phòng | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 2 chỉ thêm 2029-05-10 đến 2029-05-15, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS044.png) |
| [TS045](specs/create_booking/create_booking_failed_with_date_conflict.spec#L11) | Tạo booking thất bại khi trùng hoàn toàn với booking cũ | Trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS045.png) |
| [TS046](specs/create_booking/create_booking_failed_with_date_conflict.spec#L19) | Tạo booking thất bại khi trùng những đêm đầu của booking cũ | Trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS046.png) |
| [TS047](specs/create_booking/create_booking_failed_with_date_conflict.spec#L27) | Tạo booking thất bại khi trùng những đêm cuối của booking cũ | Trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS047.png) |
| [TS048](specs/create_booking/create_booking_failed_with_date_conflict.spec#L35) | Tạo booking thất bại khi ngày đặt nằm trong thời gian của booking cũ | Cả 3 lần đều trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS048.png) |
| [TS049](specs/create_booking/create_booking_failed_with_date_conflict.spec#L48) | Tạo booking thất bại khi ngày đặt bao gồm toàn bộ thời gian của booking cũ | Cả 3 lần đều trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS049.png) |
| [TS050](specs/create_booking/validation_request_body.spec#L79) | Tạo booking thất bại khi body trống | Cả 2 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS050.png) |
| [TS051](specs/create_booking/validation_request_body.spec#L93) | Tạo booking thất bại khi body không đúng định dạng JSON | Trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS051.png) |
| [TS052](specs/create_booking/validation_request_header.spec#L9) | Tạo booking thất bại khi gửi sai Content-Type | Trả 415, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS052.png) |
| [TS053](specs/create_booking/validation_request_header.spec#L15) | Tạo booking thất bại khi gửi sai method | Trả 405, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS053.png) |
| [TS085](specs/create_booking/create_booking_success.spec#L86) | Tạo booking thành công khi tên, họ có dấu tiếng Việt | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13 | ✅ Pass | [Ảnh](docs/evidence/TS085.png) |
| [TS086](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L103) | Tạo booking thất bại khi tên hoặc họ chỉ có khoảng trắng | Cả 2 lần đều trả 400, có thông báo lỗi, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS086.png) |
| [TS087](specs/create_booking/validation_request_body.spec#L34) | Tạo booking thất bại khi thông tin khách hoặc ngày lưu trú sai kiểu dữ liệu | - tên là số: vẫn trả 201, tạo booking mã 105<br>- họ là số: vẫn trả 201, tạo booking mã 106<br>- email là số: trả 400, không nhận được mã booking<br>- số điện thoại kiểu số: vẫn trả 201, tạo booking mã 107<br>- phần ngày là chữ: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13; 2029-05-24 đến 2029-05-27; 2029-06-21 đến 2029-06-24 | ❌ **Fail** [BUG-07](#bug-07) | [Ảnh](docs/evidence/TS087.png) |
| [TS088](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L71) | Tạo booking thất bại khi thiếu cả ngày nhận và ngày trả | - không gửi phần ngày: trả 500, không nhận được mã booking<br>- có phần ngày nhưng để trống: trả 400, không nhận được mã booking<br>Lịch phòng 1 không đổi | ❌ **Fail** [BUG-11](#bug-11) | [Ảnh](docs/evidence/TS088.png) |
| [TS089](specs/create_booking/create_booking_failed_with_date_conflict.spec#L61) | Tạo booking thất bại khi chỉ trùng 1 đêm với booking cũ | Cả 2 lần đều trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS089.png) |
| [TS090](specs/create_booking/create_booking_failed_with_date_conflict.spec#L73) | Tạo booking thất bại khi trùng lịch và gửi kèm mã booking cũ | Vẫn trả 201, tạo booking mã 63. Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-15, trùng với booking mã 62 đã có | ❌ **Fail** [BUG-01](#bug-01) | [Ảnh](docs/evidence/TS090.png) |

### Xem booking theo mã

| Mã | Test Scenario | Kết quả thực tế | Kết quả | Evidence |
|---|---|---|---|---|
| [TS054](specs/get_booking_by_id/get_booking_by_id_success.spec#L12) | Xem booking thành công khi có token admin và booking tồn tại | Trả 200, thông tin booking giống lúc tạo, đủ thông tin, đúng kiểu dữ liệu | ✅ Pass | [Ảnh](docs/evidence/TS054.png) |
| [TS055](specs/get_booking_by_id/get_booking_by_id_failed.spec#L9) | Xem booking thất bại khi không gửi token | Trả 403, không lộ thông tin khách | ✅ Pass | [Ảnh](docs/evidence/TS055.png) |
| [TS056](specs/get_booking_by_id/get_booking_by_id_failed.spec#L53) | Xem booking thất bại khi token không hợp lệ | Cả 2 lần đều trả 403, không lộ thông tin khách | ✅ Pass | [Ảnh](docs/evidence/TS056.png) |
| [TS057](specs/get_booking_by_id/get_booking_by_id_failed.spec#L18) | Xem booking thất bại khi booking không tồn tại | Trả 404, không lộ thông tin khách | ✅ Pass | [Ảnh](docs/evidence/TS057.png) |
| [TS091](specs/get_booking_by_id/get_booking_by_id_failed.spec#L25) | Xem booking thất bại khi mã booking không hợp lệ | - Xem booking có mã abc: trả 404, có thông báo lỗi, không lộ thông tin khách<br>- Xem booking có mã 0: trả 404, không lộ thông tin khách<br>- Xem booking có mã -1: trả 404, có thông báo lỗi, không lộ thông tin khách | ✅ Pass | [Ảnh](docs/evidence/TS091.png) |
| [TS092](specs/get_booking_by_id/get_booking_by_id_failed.spec#L40) | Xem booking thất bại khi gửi sai method | Trả 405, có thông báo lỗi, lịch phòng 1 chỉ có thêm booking tạo để thử (2029-05-10 đến 2029-05-13) | ✅ Pass | [Ảnh](docs/evidence/TS092.png) |

### Xem booking của phòng

| Mã | Test Scenario | Kết quả thực tế | Kết quả | Evidence |
|---|---|---|---|---|
| [TS058](specs/get_booking_by_room/get_booking_by_room_success.spec#L13) | Xem booking của phòng thành công khi có token admin và phòng đã có người đặt | Trả 200, danh sách có đúng một booking với mã vừa nhận, thông tin giống lúc tạo, mọi booking trong danh sách đều của phòng 1, đủ thông tin, đúng kiểu dữ liệu, số booking trong danh sách bằng số khoảng ngày trong lịch phòng 1 | ✅ Pass | [Ảnh](docs/evidence/TS058.png) |
| [TS060](specs/get_booking_by_room/get_booking_by_room_failed.spec#L7) | Xem booking của phòng thất bại khi không gửi token | Trả 403, không lộ thông tin khách | ✅ Pass | [Ảnh](docs/evidence/TS060.png) |
| [TS061](specs/get_booking_by_room/get_booking_by_room_failed.spec#L23) | Xem booking của phòng thất bại khi token không hợp lệ | Cả 2 lần đều trả 403, không lộ thông tin khách | ✅ Pass | [Ảnh](docs/evidence/TS061.png) |
| [TS093](specs/get_booking_by_room/get_booking_all_rooms_success.spec#L13) | Xem booking của tất cả phòng thành công khi có token admin và không gửi mã phòng | Trả 200, danh sách có đủ các booking vừa tạo, thông tin giống lúc tạo | ✅ Pass | [Ảnh](docs/evidence/TS093.png) |
| [TS094](specs/get_booking_by_room/get_booking_by_room_success_no_booking.spec#L9) | Xem booking của phòng không thấy booking nào khi phòng không tồn tại | Mã phòng 888888, 0, -1: cả 3 lần đều trả 200, danh sách không có booking nào | ✅ Pass | [Ảnh](docs/evidence/TS094.png) |
| [TS095](specs/get_booking_by_room/get_booking_by_room_failed.spec#L13) | Xem booking của phòng thất bại khi mã phòng không hợp lệ | Mã phòng abc: trả 500 | ❌ **Fail** [BUG-09](#bug-09) | [Ảnh](docs/evidence/TS095.png) |

### Dữ liệu khớp giữa các API

| Mã | Test Scenario | Kết quả thực tế | Kết quả | Evidence |
|---|---|---|---|---|
| [TS068](specs/integration/booking_flow.spec#L8) | Xem booking thành công khi dùng mã booking vừa nhận được | - Tạo booking cho phòng 1 từ 2029-05-10 đến 2029-05-13: trả 201, có mã booking, thông tin trả về đúng như đã gửi<br>- Xem booking theo mã booking vừa nhận: trả 200, thông tin booking giống lúc tạo | ✅ Pass | [Ảnh](docs/evidence/TS068.png) |
| [TS069](specs/integration/booking_flow.spec#L18) | Xem booking của phòng thành công khi phòng vừa có người đặt | - Tạo booking cho phòng 1 từ 2029-05-10 đến 2029-05-13: trả 201, có mã booking, thông tin trả về đúng như đã gửi<br>- Xem các booking của phòng 1: trả 200, danh sách có đúng một booking với mã vừa nhận, thông tin giống lúc tạo<br>- Xem booking theo mã booking vừa nhận: trả 200, thông tin booking giống lúc tạo | ✅ Pass | [Ảnh](docs/evidence/TS069.png) |
| [TS070](specs/integration/booking_flow.spec#L31) | Tra cứu lịch phòng thành công khi phòng vừa có người đặt | Trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13, lịch phòng 2 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS070.png) |
| [TS071](specs/integration/booking_flow.spec#L42) | Tra cứu danh sách phòng đã được đặt thấy phòng vừa đặt khi khách vừa đặt phòng thành công | - Tra cứu danh sách phòng đã được đặt từ 2029-05-10 đến 2029-05-13: trả 200, danh sách không có phòng 1<br>- Tạo booking cho phòng 1 từ 2029-05-10 đến 2029-05-13: trả 201, có mã booking, thông tin trả về đúng như đã gửi<br>- Tra cứu danh sách phòng đã được đặt từ 2029-05-10 đến 2029-05-13: trả 200, danh sách có phòng 1 | ✅ Pass | [Ảnh](docs/evidence/TS071.png) |
| [TS072](specs/integration/booking_flow_failed_room_taken.spec#L7) | Tạo booking thất bại khi phòng vừa được khách khác đặt trong những ngày đó | - Tra cứu danh sách phòng đã được đặt từ 2029-05-10 đến 2029-05-13: trả 200, danh sách không có phòng 1<br>- Khách khác đặt phòng 1 trong những ngày đó: trả 201<br>- Tạo booking cho phòng 1 từ 2029-05-10 đến 2029-05-13: trả 409, không nhận được mã booking, lịch phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS072.png) |
| [TS076](specs/integration/booking_flow_same_time.spec#L7) | Tạo booking chỉ thành công cho một khách khi hai khách cùng đặt một phòng cùng lúc | Cả 3 lần: một khách đặt được (201), khách còn lại bị từ chối (409), lịch phòng 1 chỉ thêm một khoảng ngày | ✅ Pass | [Ảnh](docs/evidence/TS076.png) |
| [TS097](specs/integration/booking_flow.spec#L53) | Tạo booking thành công khi đặt phòng vừa tra cứu vào những ngày còn trống | - Tra cứu phòng 1: trả 200<br>- Tra cứu danh sách phòng đã được đặt từ 2029-05-10 đến 2029-05-13: trả 200, danh sách không có phòng 1<br>- Tạo booking cho phòng 1 từ 2029-05-10 đến 2029-05-13: trả 201, có mã booking, thông tin trả về đúng như đã gửi, lịch phòng 1 chỉ thêm 2029-05-10 đến 2029-05-13, thông tin phòng 1 không đổi | ✅ Pass | [Ảnh](docs/evidence/TS097.png) |
| [TS098](specs/integration/booking_flow_failed.spec#L12) | Tạo booking thất bại và không lưu booking nào khi phòng không tồn tại | Vẫn trả 201, tạo booking mã 135. Lịch phòng 999999 có thêm 2029-05-10 đến 2029-05-13 | ❌ **Fail** [BUG-02](#bug-02) | [Ảnh](docs/evidence/TS098.png) |

### Scenario không đưa vào bài này

| Mã | Test Scenario | Lý do |
|---|---|---|
| TS005 | Tra cứu lịch phòng thành công khi phòng chưa có ai đặt | Phòng nào của trang cũng có sẵn booking mẫu, nên không có phòng để thử. Trường hợp trả danh sách trống đã có ở TS079 |
| TS059 | Xem booking của phòng thành công khi có token admin và phòng chưa có ai đặt | Phòng nào của trang cũng có sẵn booking mẫu, nên không có phòng để thử. Trường hợp trả danh sách trống đã có ở TS094 |
| TS073 | Tạo booking thất bại và lịch phòng giữ nguyên khi thông tin khách không hợp lệ | Gọi API và kiểm tra giống TS027. Phần khác là đối chiếu database, em không có quyền truy cập |
| TS074 | Tạo booking thất bại và lịch phòng giữ nguyên khi ngày nhận, ngày trả không hợp lệ | Gọi API và kiểm tra giống TS037. Phần khác là đối chiếu database, em không có quyền truy cập |
| TS075 | Tạo booking thất bại và lịch phòng giữ nguyên khi phòng bị trùng lịch | Gọi API và kiểm tra giống TS045. Phần khác là đối chiếu database, em không có quyền truy cập |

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
- Mục "Chạy lại sau khi sửa": phần chạy nhanh cho từng bug. Sửa xong hết thì chạy đủ 86 scenario. Nhiều thư mục thì cách nhau bằng dấu phẩy, ví dụ `.\run-tests.ps1 -Spec "specs/create_booking,specs/integration"`.
- Bug mong đợi 400: response phải là JSON và có field `error` không để trống thì test mới Pass.

Trang này nhiều người dùng chung, nên xong thì xóa booking vừa tạo. Tài khoản demo: xem mục [Chạy test](#chạy-test). Token nằm trong header `Set-Cookie` của lệnh đầu.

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
| **Thực tế** | Vẫn trả 201, tạo booking mã 63. Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-15, trùng với booking mã 62 đã có |
| **Scenario** | [TS090](specs/create_booking/create_booking_failed_with_date_conflict.spec#L73) |
| **Chạy lại sau khi sửa** | Thư mục `create_booking`, `integration` |
| **Lưu ý khi sửa** | Test mong đợi status 409. Dùng mã khác thì báo em để thống nhất |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, từ 2029-05-10 đến 2029-05-15 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}, "bookingid": 62, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 62}` | Bước chuẩn bị |
| 2. Đặt lại y hệt, gửi kèm `bookingid` nhận ở bước 1, từ 2029-05-10 đến 2029-05-15 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}, "bookingid": 62}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}, "bookingid": 63, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 63}` | **Fail** |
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
| **Thực tế** | **TS039**: Vẫn trả 201, tạo booking mã 87. Lịch phòng 999999 có thêm 2029-05-10 đến 2029-05-13<br>**TS098**: Vẫn trả 201, tạo booking mã 135. Lịch phòng 999999 có thêm 2029-05-10 đến 2029-05-13 |
| **Scenario** | [TS039](specs/create_booking/create_booking_failed_with_room_not_found.spec#L9), [TS098](specs/integration/booking_flow_failed.spec#L12) |
| **Chạy lại sau khi sửa** | Thư mục `create_booking`, `get_booking_summary`, `get_booking_by_room`, `integration` |
| **Lưu ý khi sửa** | Chỉ sửa API đặt phòng thì không phải đổi test. Nếu đổi cả API lịch phòng sang trả 404 cho phòng không tồn tại thì báo em sửa test trước. Test đọc lịch phòng 999999 để chọn ngày trống, nên không sửa thì hầu hết scenario đặt phòng sẽ Fail. Status 404 do em chọn theo chuẩn HTTP, dùng mã khác thì báo em để thống nhất |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 999999, từ 2029-05-10 đến 2029-05-13 | `POST /api/booking/`<br>`{"roomid": 999999, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}, "bookingid": 87, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 999999}, "bookingid": 87}` | **Fail** |
| 2. Xem lịch phòng 999999 sau khi gửi | `GET /api/booking/summary?roomid=999999` | 200 OK<br>Lịch có thêm: 2029-05-10 đến 2029-05-13 | **Fail** |

### BUG-03

**Tra cứu bị sót phòng đã được đặt khi ngày tra cứu chỉ trùng một phần booking**

| | |
|---|---|
| **API** | `GET /api/booking/unavailable` |
| **Loại** | Sai yêu cầu nghiệp vụ |
| **Yêu cầu bị sai** | R2: phòng phải còn trống trong toàn bộ thời gian ở |
| **Ảnh hưởng** | Người tra cứu tưởng phòng còn trống, đến lúc đặt mới bị từ chối |
| **Mong đợi** | 200, danh sách có phòng đã được đặt |
| **Thực tế** | **TS008**: Trả 200 nhưng danh sách trống, thiếu phòng 1<br>**TS009**: Trả 200 nhưng danh sách trống, thiếu phòng 1<br>**TS010**: Trả 200 nhưng danh sách trống, thiếu phòng 1<br>**TS081**: Cả 2 lần đều trả 200 nhưng danh sách trống, thiếu phòng 1 |
| **Scenario** | [TS008](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L18), [TS009](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L26), [TS010](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L34), [TS081](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L50) |
| **Chạy lại sau khi sửa** | Thư mục `get_booking_unavailable`, `integration` |
| **Lưu ý khi sửa** | Tra cứu trùng hoàn toàn (TS007) hoặc bao gồm toàn bộ booking (TS011) thì đúng. Theo source code, câu lệnh SQL chỉ lấy booking nằm trọn trong khoảng tra cứu: [BookingDB.java dòng 201](https://github.com/mwinteringham/restful-booker-platform/blob/2069ba1c622c7327395d329eccdbe4e8ea90349f/booking/src/main/java/com/automationintesting/db/BookingDB.java#L201) |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, từ 2029-05-10 đến 2029-05-15 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}, "bookingid": 118, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 118}` | Bước chuẩn bị |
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
| **Thực tế** | Trả 409, không nhận được mã booking. Chưa so lịch sau khi gửi, vì response 409 không có body nên scenario dừng ở bước kiểm tra Content-Type |
| **Scenario** | [TS043](specs/create_booking/create_booking_success_beside_old_booking.spec#L16) |
| **Chạy lại sau khi sửa** | Thư mục `create_booking`, `integration` |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, từ 2029-05-10 đến 2029-05-15 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}, "bookingid": 101, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 101}` | Bước chuẩn bị |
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
| **Thực tế** | **TS023**: <br>- email bị thiếu: vẫn trả 201, tạo booking mã 78<br>- email để trống: trả 400, không nhận được mã booking<br>- email không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13<br>**TS024**: <br>- số điện thoại bị thiếu: vẫn trả 201, tạo booking mã 79<br>- số điện thoại để trống: trả 400, không nhận được mã booking<br>- số điện thoại không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13 |
| **Scenario** | [TS023](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L37), [TS024](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L50) |
| **Chạy lại sau khi sửa** | Thư mục `create_booking` |

Cách tái hiện:

Bước 3 dùng cùng ngày với bước 1, nên phải xóa booking của bước 1 hoặc đổi sang ngày khác rồi mới gửi.

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, không gửi `email`, từ 2029-05-10 đến 2029-05-13 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}, "bookingid": 78, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 78}` | **Fail** |
| 2. Xem lịch phòng 1 sau khi gửi | `GET /api/booking/summary?roomid=1` | 200 OK<br>Lịch có thêm: 2029-05-10 đến 2029-05-13 | **Fail** |
| 3. Đặt phòng 1, không gửi `phone`, từ 2029-05-10 đến 2029-05-13 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}, "bookingid": 79, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 79}` | **Fail** |

Field có gửi nhưng để trống hoặc là null thì hệ thống đã từ chối đúng với status 400.

### BUG-06

**Không gửi thông tin đặt cọc, hoặc gửi kiểu số, vẫn đặt được phòng**

| | |
|---|---|
| **API** | `POST /api/booking/` |
| **Loại** | Khác Swagger |
| **Yêu cầu bị sai** | Swagger: `depositpaid` là bắt buộc, kiểu boolean |
| **Ảnh hưởng** | Thông tin đặt cọc được lưu sai: không gửi thì lưu là chưa cọc (false), gửi 123 thì lưu là đã cọc (true) |
| **Mong đợi** | 400, không tạo booking |
| **Thực tế** | **TS029**: Vẫn trả 201, tạo booking mã 104. Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13<br>**TS030**: <br>- đặt cọc là chữ: trả 400, không nhận được mã booking<br>- đặt cọc là số: vẫn trả 201, tạo booking mã 108<br>- đặt cọc không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-24 đến 2029-05-27 |
| **Scenario** | [TS029](specs/create_booking/validation_request_body.spec#L12), [TS030](specs/create_booking/validation_request_body.spec#L49) |
| **Chạy lại sau khi sửa** | Thư mục `create_booking` |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, không gửi `depositpaid`, từ 2029-05-10 đến 2029-05-13 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}, "bookingid": 104, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 104}` | **Fail** |
| 2. Đặt phòng 1, `depositpaid` là 123, từ 2029-05-24 đến 2029-05-27 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": 123, "bookingdates": {"checkin": "2029-05-24", "checkout": "2029-05-27"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-24", "checkout": "2029-05-27"}, "bookingid": 108, "depositpaid": true, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 108}` | **Fail** |

### BUG-07

**Tên, họ, số điện thoại gửi kiểu số vẫn đặt được phòng**

| | |
|---|---|
| **API** | `POST /api/booking/` |
| **Loại** | Khác Swagger |
| **Yêu cầu bị sai** | Swagger: `firstname`, `lastname`, `phone` là string |
| **Ảnh hưởng** | Tên, họ gửi số 12345 được tự đổi thành chữ, người gọi API không biết mình gửi sai kiểu |
| **Mong đợi** | 400, không tạo booking |
| **Thực tế** | - tên là số: vẫn trả 201, tạo booking mã 105<br>- họ là số: vẫn trả 201, tạo booking mã 106<br>- email là số: trả 400, không nhận được mã booking<br>- số điện thoại kiểu số: vẫn trả 201, tạo booking mã 107<br>- phần ngày là chữ: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13; 2029-05-24 đến 2029-05-27; 2029-06-21 đến 2029-06-24 |
| **Scenario** | [TS087](specs/create_booking/validation_request_body.spec#L34) |
| **Chạy lại sau khi sửa** | Thư mục `create_booking` |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, `firstname` là số, từ 2029-05-10 đến 2029-05-13 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": 12345, "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-13"}, "bookingid": 105, "depositpaid": false, "firstname": "12345", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 105}` | **Fail** |
| 2. Đặt phòng 1, `lastname` là số, từ 2029-05-24 đến 2029-05-27 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": 12345, "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-24", "checkout": "2029-05-27"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-24", "checkout": "2029-05-27"}, "bookingid": 106, "depositpaid": false, "firstname": "Testan", "lastname": "12345", "roomid": 1}, "bookingid": 106}` | **Fail** |
| 3. Đặt phòng 1, `phone` là số, từ 2029-06-21 đến 2029-06-24 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": 12345678901, "depositpaid": false, "bookingdates": {"checkin": "2029-06-21", "checkout": "2029-06-24"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-06-21", "checkout": "2029-06-24"}, "bookingid": 107, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 107}` | **Fail** |

### BUG-08

**Tra cứu phòng không tồn tại (999999, 0) bị lỗi 500**

| | |
|---|---|
| **API** | `GET /api/room/{roomid}` |
| **Loại** | Trả sai status code |
| **Yêu cầu bị sai** | Source code: không tìm thấy phòng thì trả 404 |
| **Ảnh hưởng** | Người gọi API tưởng hệ thống bị lỗi, không biết là phòng không tồn tại |
| **Mong đợi** | 404 |
| **Thực tế** | **TS002**: Trả 500<br>**TS003**: <br>- Mã phòng abc: trả 404, có thông báo lỗi<br>- Mã phòng 0: trả 500<br>- Mã phòng -1: trả 404, có thông báo lỗi |
| **Scenario** | [TS002](specs/get_room/get_room_failed.spec#L9), [TS003](specs/get_room/get_room_failed.spec#L15) |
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
| **Ảnh hưởng** | Có nguy cơ người ngoài đọc hoặc sửa được dữ liệu (SQL injection), chưa thử. Người gọi API cũng không biết mã phòng bị sai |
| **Mong đợi** | 400, có thông báo lỗi |
| **Thực tế** | **TS078**: Mã phòng abc: trả 500<br>**TS095**: Mã phòng abc: trả 500 |
| **Scenario** | [TS078](specs/get_booking_summary/get_booking_summary_failed.spec#L13), [TS095](specs/get_booking_by_room/get_booking_by_room_failed.spec#L13) |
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
| **Scenario** | [TS015](specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L24) |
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
| **Scenario** | [TS088](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L71) |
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
| **Ảnh hưởng** | Khách có booking nhưng không ở được, vì ngày đã qua |
| **Mong đợi** | 409, không tạo booking |
| **Thực tế** | Vẫn trả 201, tạo booking mã 68. Lịch phòng 1 có thêm 2024-11-01 đến 2024-11-03 |
| **Scenario** | [TS038](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L45) |
| **Chạy lại sau khi sửa** | Thư mục `create_booking` |
| **Lưu ý khi sửa** | Status 409 do em chọn, vì source code trả 409 cho các cặp ngày không hợp lệ khác. Dùng mã khác thì báo em để thống nhất. Xóa booking từ 2024-11-01 đến 2024-11-03 trước khi chạy lại, nếu không TS038 sẽ bị Skipped |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, từ 2024-11-01 đến 2024-11-03 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2024-11-01", "checkout": "2024-11-03"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2024-11-01", "checkout": "2024-11-03"}, "bookingid": 68, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 68}` | **Fail** |
| 2. Xem lịch phòng 1 sau khi gửi | `GET /api/booking/summary?roomid=1` | 200 OK<br>Lịch có thêm: 2024-11-01 đến 2024-11-03 | **Fail** |

## Cách đọc spec

Ví dụ trong [create_booking_failed_with_date_conflict.spec](specs/create_booking/create_booking_failed_with_date_conflict.spec):

```text
# Tạo booking thất bại

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"
* ghi lại lịch phòng "1"

## Khi ngày đặt trùng hoàn toàn với booking cũ

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-15"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
```

- `#` ghép với `##` thành một Test Scenario, ở đây là "Tạo booking thất bại khi ngày đặt trùng hoàn toàn với booking cũ".
- `*` nằm trước dòng `##` đầu tiên là precondition, chạy trước mỗi scenario trong file.
- `//` là ghi chú, không chạy.
- Ngày trong spec là ngày mẫu, được dời sang ngày khác nếu đã có người đặt. Bảng `field | value` gửi nhiều lần thì mỗi lần dùng một khoảng ngày khác. Booking do test tạo được xóa sau mỗi scenario.
- `R1` đến `R4`: quy tắc của đề. R1 là ngày nhận và trả phòng, R2 là phòng và trùng lịch, R3 là thông tin khách, R4 là lưu đúng khi thành công và không lưu gì khi bị từ chối.

<details>
<summary>Giải thích thuật ngữ</summary>

- `ghi lại lịch phòng`: nhớ lịch hiện tại để cuối scenario so lại, không thay đổi gì trên hệ thống.
- `status`: mã hệ thống trả về. Mã 2xx là thành công, 4xx là bị từ chối, 500 là hệ thống gặp lỗi khi xử lý. Nghĩa từng mã ở [docs/notes.md](docs/notes.md#căn-cứ-của-kết-quả-mong-đợi).
- `method`: loại request, GET là xem, POST là tạo mới. `body`: phần thông tin gửi lên khi đặt phòng.
- `field`: một ô thông tin, như tên hoặc email. `token`: mã nhận được khi đăng nhập admin.
- Mã `abc` nằm trong URL, như `/api/room/abc`, thì mong đợi 404. Mã `abc` gửi kèm để lọc, như `?roomid=abc`, thì mong đợi 400.
- "Success Rate" ở trang đầu báo cáo Gauge tính theo số file spec, không theo số scenario.
- Ảnh evidence chụp từ báo cáo Gauge, đã ẩn các bước con không gửi request và không lỗi.
- `booking_flow.spec`: mỗi dòng `##` đã là một câu đầy đủ, không cần ghép với dòng `#`.

</details>

| Muốn xem | Mở |
|---|---|
| Kiểm tra trường hợp nào | `specs/` |
| Gọi API nào, gửi gì, kiểm tra field nào | `concepts/`, tìm bằng đoạn chữ nằm ngoài dấu ngoặc kép, ví dụ `đã có booking từ`. Không thấy thì tìm trong `steps/`. Lịch phòng và danh sách phòng đã được đặt nằm ở `room_calendar.cpt` |
| Code gửi request và so kết quả | `src/test/java/booking/steps/`: `ApiSteps` gửi request, `CheckSteps` so response, `CalendarSteps` so lịch phòng |
| Request đã gửi và response thật | `reports/html-report/specs/`, file cùng tên với spec. Bấm vào từng bước để mở. Response đăng nhập và xem booking được che, vì có token hoặc thông tin khách |

## Chạy test

Cần JDK 17 trở lên và [Gauge](https://docs.gauge.org/getting_started/installing-gauge.html). Không cần cài Maven.

```shell
gauge install java --version 1.0.5
gauge install html-report
```

Trên Windows:

```powershell
powershell -ExecutionPolicy Bypass -File .\run-tests.ps1
```

Chạy đủ mất khoảng 4 phút và ghi đè báo cáo trong `reports/`. Lỡ ghi đè bằng một lần chạy hỏng thì lấy lại bằng `git checkout -- reports`. Có scenario Fail thì lệnh kết thúc bằng lỗi build, đây là bình thường. Xem kết quả trong báo cáo.

Script hỏi tài khoản admin, chỉ dùng trong lần chạy đó và không lưu lại. Đã khai báo sẵn biến `BOOKING_ADMIN_USERNAME`, `BOOKING_ADMIN_PASSWORD` thì không hỏi. Đây là tài khoản demo công khai, ghi trong README của [source code hệ thống](https://github.com/mwinteringham/restful-booker-platform). Thêm vào cuối lệnh:

- `-NoAdmin`: không cần tài khoản. 11 scenario xem booking bị bỏ qua, và booking do test tạo không được xóa khỏi trang.
- `-Spec specs/get_room`: chỉ chạy một thư mục hoặc một file. Nhiều thư mục thì viết `"specs/get_room,specs/integration"`. Thêm `:số dòng` sau tên file để chạy một scenario.
- `-Tags smoke`: chỉ chạy một nhóm. `smoke` gồm 2 scenario kiểm tra nhanh: tra cứu phòng và tạo booking.

Muốn chạy với hệ thống ở URL khác thì sửa `base_url` trong `env/default/default.properties`. Hệ thống đó phải có đủ API phòng, booking và đăng nhập ở `/api/...`, có phòng 1, 2, 3, không có phòng 888888 và 999999.

Căn cứ chọn mã lỗi, cách chuẩn bị và dọn dữ liệu, giới hạn, cách chạy trên macOS và Linux: [docs/notes.md](docs/notes.md).
