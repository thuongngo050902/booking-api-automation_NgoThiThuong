# Automation test API đặt phòng khách sạn

Bài tập tuần 4: kiểm thử tự động API của trang đặt phòng https://automationintesting.online bằng Gauge và Java.

Báo cáo kết quả test kèm ảnh evidence: [PDF](docs/BaoCao_KetQuaTest_Tuan4.pdf) · [Word](docs/BaoCao_KetQuaTest_Tuan4.docx)

**Mục lục:** [Kết quả](#kết-quả) · [Danh sách bug](#danh-sách-bug) · [Cấu trúc thư mục](#cấu-trúc-thư-mục) · [Chi tiết bug](#chi-tiết-bug) · [Chạy test](#chạy-test)

## Kết quả

**Kết luận: chưa nên release.**

**86 scenario** tự động. Chạy đủ ngày 31/12/2026: **66 Pass (76.7%), 20 Fail (23.3%), 0 Skipped**. Tìm thấy **12 bug**, trong đó 5 bug sai yêu cầu của đề.

| API | Scenario | Pass | Fail | % Pass | Spec |
|---|---|---|---|---|---|
| Tra cứu phòng: `GET /api/room/{roomid}` | 4 | 2 | 2 | 50% | [get_room](specs/get_room) |
| Tra cứu lịch phòng: `GET /api/booking/summary` | 5 | 4 | 1 | 80% | [get_booking_summary](specs/get_booking_summary) |
| Tra cứu phòng đã được đặt: `GET /api/booking/unavailable` | 15 | 10 | 5 | 67% | [get_booking_unavailable](specs/get_booking_unavailable) |
| Tạo booking: `POST /api/booking/` | 42 | 32 | 10 | 76% | [create_booking](specs/create_booking) |
| Xem booking theo mã: `GET /api/booking/{bookingid}` | 6 | 6 | 0 | 100% | [get_booking_by_id](specs/get_booking_by_id) |
| Xem booking của phòng: `GET /api/booking/?roomid=` | 6 | 5 | 1 | 83% | [get_booking_by_room](specs/get_booking_by_room) |
| Dữ liệu khớp giữa các API | 8 | 7 | 1 | 88% | [integration](specs/integration) |

| | |
|---|---|
| **Lý do** | Còn 5 bug sai yêu cầu của đề về ngày nhận và trả phòng (R1), phòng và trùng lịch (R2), thông tin khách (R3):<br>- BUG-01: đặt trùng lịch được khi gửi kèm mã booking cũ<br>- BUG-02: đặt được phòng không tồn tại<br>- BUG-03: tra cứu bị sót phòng đã được đặt<br>- BUG-04: không đặt được phòng khi trả phòng đúng ngày khách khác nhận phòng<br>- BUG-05: không gửi email hoặc số điện thoại vẫn đặt được |
| **Đề xuất** | 1. Sửa trước khi release: BUG-01 đến BUG-05, vì sai yêu cầu của đề.<br>2. Dev kiểm tra trước khi release: BUG-09, vì có nguy cơ SQL injection.<br>3. Sửa sau: BUG-06, BUG-07, BUG-08, BUG-10, BUG-11, BUG-12.<br>Sửa xong chạy lại đủ 86 scenario. |

Kết quả chi tiết (% Pass, Fail, bug, từng scenario, ảnh evidence): [docs/ket-qua-test.md](docs/ket-qua-test.md)

## Danh sách bug

| Bug | Lỗi | Mong đợi | Thực tế | Ảnh hưởng | Scenario |
|---|---|---|---|---|---|
| [BUG-01](#bug-01) | Đặt trùng lịch được khi gửi kèm mã booking cũ | 409, không tạo booking | **201, tạo thêm booking trùng ngày** | Hai khách cùng giữ một phòng trong cùng một đêm | [TS090](specs/create_booking/create_booking_failed_with_date_conflict.spec#L73) |
| [BUG-02](#bug-02) | Đặt được phòng không tồn tại | 404, không tạo booking | **201, vẫn tạo booking** | Khách nhận được booking cho phòng không có thật | [TS039](specs/create_booking/create_booking_failed_with_room_not_found.spec#L7), [TS098](specs/integration/booking_flow_failed.spec#L10) |
| [BUG-03](#bug-03) | Tra cứu bị sót phòng đã được đặt khi ngày tra cứu chỉ trùng một phần booking | 200, danh sách có phòng đã được đặt | **200, danh sách trống** | Người tra cứu tưởng phòng còn trống, đến lúc đặt mới bị từ chối | [TS008](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L18), [TS009](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L26), [TS010](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L34), [TS081](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L50) |
| [BUG-04](#bug-04) | Không đặt được phòng khi trả phòng đúng ngày khách khác nhận phòng | 201, tạo được booking | **409, bị từ chối** | Phòng còn trống nhưng khách không đặt được | [TS043](specs/create_booking/create_booking_success_beside_old_booking.spec#L16) |
| [BUG-05](#bug-05) | Không gửi email hoặc số điện thoại vẫn đặt được phòng | 400, không tạo booking | **201, vẫn tạo booking** | Có booking mà không liên hệ được với khách | [TS023](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L36), [TS024](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L49) |
| [BUG-06](#bug-06) | Không gửi thông tin đặt cọc, hoặc gửi kiểu số, vẫn đặt được phòng | 400, không tạo booking | **201, vẫn tạo booking** | Thông tin đặt cọc được lưu sai: không gửi thì lưu là chưa cọc (false), gửi 123 thì lưu là đã cọc (true) | [TS029](specs/create_booking/validation_request_body.spec#L11), [TS030](specs/create_booking/validation_request_body.spec#L48) |
| [BUG-07](#bug-07) | Tên, họ, số điện thoại gửi kiểu số vẫn đặt được phòng | 400, không tạo booking | **201, vẫn tạo booking** | Tên, họ gửi số 12345 được tự đổi thành chữ, người gọi API không biết mình gửi sai kiểu | [TS087](specs/create_booking/validation_request_body.spec#L33) |
| [BUG-08](#bug-08) | Tra cứu phòng không tồn tại (999999, 0) bị lỗi 500 | 404 | **500** | Người gọi API tưởng hệ thống bị lỗi, không biết là phòng không tồn tại | [TS002](specs/get_room/get_room_failed.spec#L8), [TS003](specs/get_room/get_room_failed.spec#L14) |
| [BUG-09](#bug-09) | Mã phòng `abc` bị lỗi 500 | 400, có thông báo lỗi | **500** | Có nguy cơ SQL injection. Người gọi API không biết mã phòng bị sai | [TS078](specs/get_booking_summary/get_booking_summary_failed.spec#L11), [TS095](specs/get_booking_by_room/get_booking_by_room_failed.spec#L11) |
| [BUG-10](#bug-10) | Tra cứu với ngày sai định dạng bị lỗi 500 | 400, có thông báo lỗi | **500** | Người gọi API không biết ngày bị sai | [TS015](specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L22) |
| [BUG-11](#bug-11) | Đặt phòng không gửi phần ngày bị lỗi 500 | 400, có thông báo lỗi | **500, không tạo booking** | Người gọi API không biết mình gửi thiếu ngày | [TS088](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L69) |
| [BUG-12](#bug-12) | Đặt được phòng cho ngày đã qua | 409, không tạo booking | **201, vẫn tạo booking** | Khách có booking nhưng không ở được, vì ngày đã qua | [TS038](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L43) |

## Cấu trúc thư mục

| Thư mục | Nội dung |
|---|---|
| [specs/](specs) | 86 scenario, chia theo API |
| [concepts/](concepts) | 67 concept dùng chung: gọi API nào, gửi gì, kiểm tra field nào |
| [src/test/java/booking/](src/test/java/booking) | 39 step Java dùng chung: gửi request, so response, so lịch phòng |
| [reports/html-report/](reports/html-report) | Báo cáo Gauge, có request và response thật. Tải repo về rồi mở `index.html` |
| [docs/](docs) | Báo cáo PDF và Word, [kết quả chi tiết](docs/ket-qua-test.md), ảnh evidence, [ghi chú](docs/notes.md) |

## Chi tiết bug

Gửi lại request bằng tay: [notes.md](docs/notes.md#gửi-request-bằng-tay).

### BUG-01

**Đặt trùng lịch được khi gửi kèm mã booking cũ**

| | |
|---|---|
| **API** | `POST /api/booking/` |
| **Yêu cầu bị sai** | R2: không được đặt trùng lịch cho cùng một phòng |
| **Ảnh hưởng** | Hai khách cùng giữ một phòng trong cùng một đêm |
| **Mong đợi** | 409, không tạo booking |
| **Thực tế** | Vẫn trả 201, tạo booking mã 63. Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-15, trùng với booking mã 62 đã có |
| **Scenario** | [TS090](specs/create_booking/create_booking_failed_with_date_conflict.spec#L73) |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, từ 2029-05-10 đến 2029-05-15 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}, "bookingid": 62, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 62}` | Bước chuẩn bị |
| 2. Đặt lại y hệt, gửi kèm `bookingid` nhận ở bước 1, từ 2029-05-10 đến 2029-05-15 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}, "bookingid": 62}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}, "bookingid": 63, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 63}` | **Fail** |
| 3. Xem lịch phòng 1 sau khi gửi | `GET /api/booking/summary?roomid=1` | 200 OK<br>Lịch có hai khoảng ngày giống nhau: 2029-05-10 đến 2029-05-15; 2029-05-10 đến 2029-05-15 (booking ở bước 1 và bước 2) | **Fail** |

### BUG-02

**Đặt được phòng không tồn tại**

| | |
|---|---|
| **API** | `POST /api/booking/` |
| **Yêu cầu bị sai** | R2: phòng được chọn phải tồn tại |
| **Ảnh hưởng** | Khách nhận được booking cho phòng không có thật |
| **Mong đợi** | 404, không tạo booking |
| **Thực tế** | **TS039**: Vẫn trả 201, tạo booking mã 87. Lịch phòng 999999 có thêm 2029-05-10 đến 2029-05-13<br>**TS098**: Vẫn trả 201, tạo booking mã 135. Lịch phòng 999999 có thêm 2029-05-10 đến 2029-05-13 |
| **Scenario** | [TS039](specs/create_booking/create_booking_failed_with_room_not_found.spec#L7), [TS098](specs/integration/booking_flow_failed.spec#L10) |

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
| **Yêu cầu bị sai** | R2: không nhận hai booking có chung đêm. Tra cứu sót phòng thì khách tưởng phòng đã có người đặt vẫn còn trống |
| **Ảnh hưởng** | Người tra cứu tưởng phòng còn trống, đến lúc đặt mới bị từ chối |
| **Mong đợi** | 200, danh sách có phòng đã được đặt |
| **Thực tế** | **TS008**: Trả 200 nhưng danh sách trống, thiếu phòng 1<br>**TS009**: Trả 200 nhưng danh sách trống, thiếu phòng 1<br>**TS010**: Trả 200 nhưng danh sách trống, thiếu phòng 1<br>**TS081**: Cả 2 lần đều trả 200 nhưng danh sách trống, thiếu phòng 1 |
| **Scenario** | [TS008](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L18), [TS009](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L26), [TS010](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L34), [TS081](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L50) |
| **Nguyên nhân** | Tra cứu trùng hoàn toàn (TS007) hoặc bao gồm toàn bộ booking (TS011) thì đúng. Theo source code, câu lệnh SQL chỉ lấy booking nằm trọn trong khoảng tra cứu: [BookingDB.java dòng 201](https://github.com/mwinteringham/restful-booker-platform/blob/2069ba1c622c7327395d329eccdbe4e8ea90349f/booking/src/main/java/com/automationintesting/db/BookingDB.java#L201) |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, từ 2029-05-10 đến 2029-05-15 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2029-05-10", "checkout": "2029-05-15"}, "bookingid": 118, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 118}` | Bước chuẩn bị |
| 2. Tra cứu phòng đã được đặt từ 2029-05-08 đến 2029-05-12, trùng những đêm đầu của booking | `GET /api/booking/unavailable?checkin=2029-05-08&checkout=2029-05-12` | 200 OK<br>`[]` | **Fail** |

Các lần tra cứu khác cũng bị lỗi này: booking từ 2029-05-10 đến 2029-05-15, tra cứu từ 2029-05-13 đến 2029-05-17, từ 2029-05-11 đến 2029-05-14, từ 2029-05-08 đến 2029-05-11, từ 2029-05-14 đến 2029-05-17.

### BUG-04

**Không đặt được phòng khi trả phòng đúng ngày khách khác nhận phòng**

| | |
|---|---|
| **API** | `POST /api/booking/` |
| **Yêu cầu bị sai** | R1: ngày trả phòng không tính là một đêm |
| **Ảnh hưởng** | Phòng còn trống nhưng khách không đặt được |
| **Mong đợi** | 201, tạo được booking |
| **Thực tế** | Trả 409, không nhận được mã booking |
| **Scenario** | [TS043](specs/create_booking/create_booking_success_beside_old_booking.spec#L16) |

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
| **Yêu cầu bị sai** | R3: email và số điện thoại là bắt buộc |
| **Ảnh hưởng** | Có booking mà không liên hệ được với khách |
| **Mong đợi** | 400, không tạo booking |
| **Thực tế** | **TS023**: <br>- email bị thiếu: vẫn trả 201, tạo booking mã 78<br>- email để trống: trả 400, không nhận được mã booking<br>- email không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13<br>**TS024**: <br>- số điện thoại bị thiếu: vẫn trả 201, tạo booking mã 79<br>- số điện thoại để trống: trả 400, không nhận được mã booking<br>- số điện thoại không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13 |
| **Scenario** | [TS023](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L36), [TS024](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L49) |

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
| **Yêu cầu bị sai** | Swagger: `depositpaid` là bắt buộc, kiểu boolean |
| **Ảnh hưởng** | Thông tin đặt cọc được lưu sai: không gửi thì lưu là chưa cọc (false), gửi 123 thì lưu là đã cọc (true) |
| **Mong đợi** | 400, không tạo booking |
| **Thực tế** | **TS029**: Vẫn trả 201, tạo booking mã 104. Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13<br>**TS030**: <br>- đặt cọc là chữ: trả 400, không nhận được mã booking<br>- đặt cọc là số: vẫn trả 201, tạo booking mã 108<br>- đặt cọc không có giá trị: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-24 đến 2029-05-27 |
| **Scenario** | [TS029](specs/create_booking/validation_request_body.spec#L11), [TS030](specs/create_booking/validation_request_body.spec#L48) |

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
| **Yêu cầu bị sai** | Swagger: `firstname`, `lastname`, `phone` là string |
| **Ảnh hưởng** | Tên, họ gửi số 12345 được tự đổi thành chữ, người gọi API không biết mình gửi sai kiểu |
| **Mong đợi** | 400, không tạo booking |
| **Thực tế** | - tên là số: vẫn trả 201, tạo booking mã 105<br>- họ là số: vẫn trả 201, tạo booking mã 106<br>- email là số: trả 400, không nhận được mã booking<br>- số điện thoại kiểu số: vẫn trả 201, tạo booking mã 107<br>- phần ngày là chữ: trả 400, không nhận được mã booking<br>Lịch phòng 1 có thêm 2029-05-10 đến 2029-05-13; 2029-05-24 đến 2029-05-27; 2029-06-21 đến 2029-06-24 |
| **Scenario** | [TS087](specs/create_booking/validation_request_body.spec#L33) |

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
| **Yêu cầu bị sai** | Source code: không tìm thấy phòng thì trả 404 |
| **Ảnh hưởng** | Người gọi API tưởng hệ thống bị lỗi, không biết là phòng không tồn tại |
| **Mong đợi** | 404 |
| **Thực tế** | **TS002**: Trả 500<br>**TS003**: <br>- Mã phòng abc: trả 404, có thông báo lỗi<br>- Mã phòng 0: trả 500<br>- Mã phòng -1: trả 404, có thông báo lỗi |
| **Scenario** | [TS002](specs/get_room/get_room_failed.spec#L8), [TS003](specs/get_room/get_room_failed.spec#L14) |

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
| **Yêu cầu bị sai** | Swagger, phần tạo booking: `roomid` là số nguyên |
| **Ảnh hưởng** | Có nguy cơ SQL injection. Người gọi API không biết mã phòng bị sai |
| **Mong đợi** | 400, có thông báo lỗi |
| **Thực tế** | **TS078**: Mã phòng abc: trả 500<br>**TS095**: Mã phòng abc: trả 500 |
| **Scenario** | [TS078](specs/get_booking_summary/get_booking_summary_failed.spec#L11), [TS095](specs/get_booking_by_room/get_booking_by_room_failed.spec#L11) |
| **Nguyên nhân** | Source code ghép thẳng mã phòng vào câu lệnh SQL, nên có nguy cơ SQL injection: [BookingDB.java dòng 85](https://github.com/mwinteringham/restful-booker-platform/blob/2069ba1c622c7327395d329eccdbe4e8ea90349f/booking/src/main/java/com/automationintesting/db/BookingDB.java#L85) và [dòng 189](https://github.com/mwinteringham/restful-booker-platform/blob/2069ba1c622c7327395d329eccdbe4e8ea90349f/booking/src/main/java/com/automationintesting/db/BookingDB.java#L189). Sửa xong khi cả hai câu lệnh SQL truyền mã phòng bằng tham số (PreparedStatement) và TS078, TS095 Pass |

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
| **Yêu cầu bị sai** | Swagger, phần tạo booking: ngày có dạng YYYY-MM-DD |
| **Ảnh hưởng** | Người gọi API không biết ngày bị sai |
| **Mong đợi** | 400, có thông báo lỗi |
| **Thực tế** | Cả 6 lần đều trả 500 |
| **Scenario** | [TS015](specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L22) |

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
| **Căn cứ** | Chuẩn HTTP: gửi thiếu ngày thì trả 400, không phải 500 |
| **Ảnh hưởng** | Người gọi API không biết mình gửi thiếu ngày |
| **Mong đợi** | 400, có thông báo lỗi |
| **Thực tế** | - không gửi phần ngày: trả 500, không nhận được mã booking<br>- có phần ngày nhưng để trống: trả 400, không nhận được mã booking<br>Lịch phòng 1 không đổi |
| **Scenario** | [TS088](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L69) |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, không gửi `bookingdates` | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false}` | 500 Internal Server Error<br>`{"status": 500, "error": "Internal Server Error", "path": "/booking/"}` | **Fail** |

### BUG-12

**Đặt được phòng cho ngày đã qua**

| | |
|---|---|
| **API** | `POST /api/booking/` |
| **Căn cứ** | Ngày đã qua thì không ở được nữa, nên hệ thống phải từ chối |
| **Ảnh hưởng** | Khách có booking nhưng không ở được, vì ngày đã qua |
| **Mong đợi** | 409, không tạo booking |
| **Thực tế** | Vẫn trả 201, tạo booking mã 68. Lịch phòng 1 có thêm 2024-11-01 đến 2024-11-03 |
| **Scenario** | [TS038](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L43) |

Cách tái hiện:

| Bước | Request | Response | Kết quả |
|---|---|---|---|
| 1. Đặt phòng 1, từ 2024-11-01 đến 2024-11-03 | `POST /api/booking/`<br>`{"roomid": 1, "firstname": "Testan", "lastname": "Nguyenqc", "email": "qc.test@example.com", "phone": "01234567890", "depositpaid": false, "bookingdates": {"checkin": "2024-11-01", "checkout": "2024-11-03"}}` | 201 Created<br>`{"booking": {"bookingdates": {"checkin": "2024-11-01", "checkout": "2024-11-03"}, "bookingid": 68, "depositpaid": false, "firstname": "Testan", "lastname": "Nguyenqc", "roomid": 1}, "bookingid": 68}` | **Fail** |
| 2. Xem lịch phòng 1 sau khi gửi | `GET /api/booking/summary?roomid=1` | 200 OK<br>Lịch có thêm: 2024-11-01 đến 2024-11-03 | **Fail** |

## Chạy test

Cần JDK 17 trở lên và [Gauge](https://docs.gauge.org/getting_started/installing-gauge.html). Không cần cài Maven.

```shell
git clone https://github.com/thuongngo050902/booking-api-automation.git
cd booking-api-automation
gauge install java --version 1.0.5
gauge install html-report
```

Trên Windows:

```powershell
powershell -ExecutionPolicy Bypass -File .\run-tests.ps1
```

- Chạy đủ mất khoảng 4 phút. Có scenario Fail thì lệnh kết thúc bằng lỗi build, đây là bình thường.
- Script hỏi tài khoản admin và không lưu lại. Đây là tài khoản demo công khai, ghi trong README của [source code hệ thống](https://github.com/mwinteringham/restful-booker-platform). Không có tài khoản thì thêm `-NoAdmin`: 11 scenario xem booking bị bỏ qua, và booking do test tạo không được xóa khỏi trang.
- Chạy một phần, chạy trên macOS và Linux, đổi địa chỉ hệ thống: [docs/notes.md](docs/notes.md#tùy-chọn-khi-chạy).

![Trang đầu báo cáo Gauge của lần chạy 31/12/2026](docs/images/gauge-report.png)

"Success Rate 57%" tính theo file spec: 16 trên 28 file không có scenario Fail. Tính theo scenario là 66 trên 86.
