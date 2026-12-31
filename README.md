# Automation test API đặt phòng khách sạn

Bài tập tuần 4: kiểm thử tự động API của trang đặt phòng https://automationintesting.online bằng Gauge và Java.

**Phạm vi kiểm thử:** 6 API đặt phòng trong bảng bên dưới và dữ liệu khớp giữa các API. Không test giao diện.

Báo cáo kết quả test kèm ảnh evidence: [PDF](docs/BaoCao_KetQuaTest_Tuan4.pdf) · [Word](docs/BaoCao_KetQuaTest_Tuan4.docx)

**Mục lục:** [Kết quả](#kết-quả) · [Danh sách bug](#danh-sách-bug) · [Cấu trúc thư mục](#cấu-trúc-thư-mục) · [Cài đặt và chạy test](#cài-đặt-và-chạy-test)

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

Kết quả chi tiết (từng scenario, ảnh evidence, request và response của từng bug): [docs/ket-qua-test.md](docs/ket-qua-test.md)

## Danh sách bug

| Bug | Lỗi | Mong đợi | Thực tế | Ảnh hưởng | Scenario |
|---|---|---|---|---|---|
| [BUG-01](docs/ket-qua-test.md#bug-01) | Đặt trùng lịch được khi gửi kèm mã booking cũ | 409, không tạo booking | **201, tạo thêm booking trùng ngày** | Hai khách cùng giữ một phòng trong cùng một đêm | [TS090](specs/create_booking/create_booking_failed_with_date_conflict.spec#L73) |
| [BUG-02](docs/ket-qua-test.md#bug-02) | Đặt được phòng không tồn tại | 404, không tạo booking | **201, vẫn tạo booking** | Khách nhận được booking cho phòng không có thật | [TS039](specs/create_booking/create_booking_failed_with_room_not_found.spec#L7), [TS098](specs/integration/booking_flow_failed.spec#L10) |
| [BUG-03](docs/ket-qua-test.md#bug-03) | Tra cứu bị sót phòng đã được đặt khi ngày tra cứu chỉ trùng một phần booking | 200, danh sách có phòng đã được đặt | **200, danh sách trống** | Người tra cứu tưởng phòng còn trống, đến lúc đặt mới bị từ chối | [TS008](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L18), [TS009](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L26), [TS010](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L34), [TS081](specs/get_booking_unavailable/get_booking_unavailable_success.spec#L50) |
| [BUG-04](docs/ket-qua-test.md#bug-04) | Không đặt được phòng khi trả phòng đúng ngày khách khác nhận phòng | 201, tạo được booking | **409, bị từ chối** | Phòng còn trống nhưng khách không đặt được | [TS043](specs/create_booking/create_booking_success_beside_old_booking.spec#L16) |
| [BUG-05](docs/ket-qua-test.md#bug-05) | Không gửi email hoặc số điện thoại vẫn đặt được phòng | 400, không tạo booking | **201, vẫn tạo booking** | Có booking mà không liên hệ được với khách | [TS023](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L36), [TS024](specs/create_booking/create_booking_failed_with_invalid_guest.spec#L49) |
| [BUG-06](docs/ket-qua-test.md#bug-06) | Không gửi thông tin đặt cọc, hoặc gửi kiểu số, vẫn đặt được phòng | 400, không tạo booking | **201, vẫn tạo booking** | Thông tin đặt cọc được lưu sai: không gửi thì lưu là chưa cọc (false), gửi 123 thì lưu là đã cọc (true) | [TS029](specs/create_booking/validation_request_body.spec#L11), [TS030](specs/create_booking/validation_request_body.spec#L48) |
| [BUG-07](docs/ket-qua-test.md#bug-07) | Tên, họ, số điện thoại gửi kiểu số vẫn đặt được phòng | 400, không tạo booking | **201, vẫn tạo booking** | Tên, họ gửi số 12345 được tự đổi thành chữ, người gọi API không biết mình gửi sai kiểu | [TS087](specs/create_booking/validation_request_body.spec#L33) |
| [BUG-08](docs/ket-qua-test.md#bug-08) | Tra cứu phòng không tồn tại (999999, 0) bị lỗi 500 | 404 | **500** | Người gọi API tưởng hệ thống bị lỗi, không biết là phòng không tồn tại | [TS002](specs/get_room/get_room_failed.spec#L8), [TS003](specs/get_room/get_room_failed.spec#L14) |
| [BUG-09](docs/ket-qua-test.md#bug-09) | Mã phòng `abc` bị lỗi 500 | 400, có thông báo lỗi | **500** | Có nguy cơ SQL injection. Người gọi API không biết mã phòng bị sai | [TS078](specs/get_booking_summary/get_booking_summary_failed.spec#L11), [TS095](specs/get_booking_by_room/get_booking_by_room_failed.spec#L11) |
| [BUG-10](docs/ket-qua-test.md#bug-10) | Tra cứu với ngày sai định dạng bị lỗi 500 | 400, có thông báo lỗi | **500** | Người gọi API không biết ngày bị sai | [TS015](specs/get_booking_unavailable/get_booking_unavailable_failed.spec#L22) |
| [BUG-11](docs/ket-qua-test.md#bug-11) | Đặt phòng không gửi phần ngày bị lỗi 500 | 400, có thông báo lỗi | **500, không tạo booking** | Người gọi API không biết mình gửi thiếu ngày | [TS088](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L69) |
| [BUG-12](docs/ket-qua-test.md#bug-12) | Đặt được phòng cho ngày đã qua | 409, không tạo booking | **201, vẫn tạo booking** | Khách có booking nhưng không ở được, vì ngày đã qua | [TS038](specs/create_booking/create_booking_failed_with_invalid_dates.spec#L43) |

## Cấu trúc thư mục

| Thư mục | Nội dung |
|---|---|
| [specs/](specs) | 86 scenario, chia theo API |
| [concepts/](concepts) | 67 concept dùng chung: gọi API nào, gửi gì, kiểm tra field nào |
| [src/test/java/booking/](src/test/java/booking) | 39 step Java dùng chung: gửi request, so response, so lịch phòng |
| [reports/html-report/](reports/html-report) | Báo cáo Gauge, có request và response thật. Tải repo về rồi mở `index.html` |
| [docs/](docs) | Báo cáo PDF và Word, [kết quả chi tiết](docs/ket-qua-test.md), ảnh evidence, [ghi chú](docs/notes.md) |

## Cài đặt và chạy test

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
