# Automation test API đặt phòng khách sạn

Bài tập tuần 4, Automation Testing bằng Gauge và Java. Phạm vi: API.
Hệ thống được test: https://automationintesting.online

**Báo cáo kết quả test: [xem PDF](docs/BaoCao_KetQuaTest_Tuan4.pdf) hoặc [tải bản Word](docs/BaoCao_KetQuaTest_Tuan4.docx)**

## Kết quả

**Kết luận: chưa nên release**, vì còn 5 bug sai yêu cầu đặt phòng của đề (BUG-01 đến BUG-05).

Tự động hóa **83/91** Test Scenario của tuần 3. Chạy đủ ngày 31/12/2026: **63 Pass (75.9%), 20 Fail (24.1%), 0 Skipped**.

Phần chưa kiểm tra: [scenario chưa tự động hóa](docs/test-report.md#scenario-chưa-tự-động-hóa) và [giới hạn](docs/notes.md#giới-hạn).

| API | Scenario | Pass | Fail | % Pass | Thư mục trong `specs/` |
|---|---|---|---|---|---|
| Tra cứu phòng: `GET /api/room/{roomid}` | 4 | 2 | 2 | 50% | `get_room` |
| Tra cứu lịch phòng: `GET /api/booking/summary` | 5 | 4 | 1 | 80% | `get_booking_summary` |
| Tra cứu phòng đã được đặt: `GET /api/booking/unavailable` | 13 | 8 | 5 | 62% | `get_booking_unavailable` |
| Tạo booking: `POST /api/booking/` | 42 | 32 | 10 | 76% | `create_booking` |
| Xem booking theo mã: `GET /api/booking/{bookingid}` | 6 | 6 | 0 | 100% | `get_booking_by_id` |
| Xem booking của phòng: `GET /api/booking/?roomid=` | 6 | 5 | 1 | 83% | `get_booking_by_room` |
| Dữ liệu khớp giữa các API | 7 | 6 | 1 | 86% | `integration` |

| Báo cáo | Dùng để |
|---|---|
| [docs/BaoCao_KetQuaTest_Tuan4.pdf](docs/BaoCao_KetQuaTest_Tuan4.pdf) | **Đọc file này trước.** Kết luận, danh sách bug, kết quả từng scenario, chi tiết bug kèm ảnh evidence |
| [docs/test-report.md](docs/test-report.md) | Cùng kết quả, đọc ngay trên GitHub. Có thêm request để chép và cách chạy lại test cho từng bug |
| `reports/html-report/index.html` | Báo cáo do Gauge sinh ra, làm bằng chứng cho lần chạy. Tải repo về rồi mở |

Trong báo cáo Gauge, màu đỏ là Fail và màu xanh là Pass. Scenario tên "… thất bại" màu xanh nghĩa là hệ thống từ chối đúng. "Success Rate" ở trang đầu tính theo số file spec, không theo số scenario. Ảnh evidence chụp từ báo cáo này, đã ẩn các bước con không gửi request và không lỗi.

## Bug tìm thấy

20 scenario Fail do 12 bug của hệ thống. Em giữ nguyên kết quả mong đợi, không sửa để test Pass.

| Bug | Hệ thống đang làm sai | Đúng ra |
|---|---|---|
| [BUG-01](docs/test-report.md#bug-01) | Đặt trùng lịch được khi gửi kèm mã booking của booking cũ | 409, không tạo booking |
| [BUG-02](docs/test-report.md#bug-02) | Đặt được phòng không tồn tại | 404, không tạo booking |
| [BUG-03](docs/test-report.md#bug-03) | Tra cứu bị sót phòng đã được đặt khi ngày tra cứu chỉ trùng một phần booking | 200, danh sách có phòng đã được đặt |
| [BUG-04](docs/test-report.md#bug-04) | Không đặt được phòng khi ngày trả phòng trùng ngày nhận phòng của booking đã có | 201, tạo được booking |
| [BUG-05](docs/test-report.md#bug-05) | Không gửi email hoặc số điện thoại vẫn đặt được phòng | 400, không tạo booking |

Còn 7 bug khác: dữ liệu khác Swagger vẫn đặt được phòng ([BUG-06](docs/test-report.md#bug-06), [BUG-07](docs/test-report.md#bug-07)), hệ thống trả lỗi 500 thay vì 400 hoặc 404 ([BUG-08](docs/test-report.md#bug-08), [BUG-09](docs/test-report.md#bug-09), [BUG-10](docs/test-report.md#bug-10), [BUG-11](docs/test-report.md#bug-11)), và đặt được phòng cho ngày đã qua ([BUG-13](docs/test-report.md#bug-13), đề không ghi rõ, cần xác nhận). Riêng BUG-09 còn có nguy cơ SQL injection, cần dev xác nhận trước khi release. Chi tiết ở [docs/test-report.md](docs/test-report.md#danh-sách-bug).

## Cách đọc spec

Ví dụ trong [create_booking_failed_with_date_conflict.spec](specs/create_booking/create_booking_failed_with_date_conflict.spec):

```text
# Tạo booking thất bại (trùng lịch)

* phòng "1" đã có booking từ "2029-05-10" đến "2029-05-15"
* ghi lại lịch phòng "1"

## Khi ngày đặt trùng hoàn toàn với booking cũ

* tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-15"
* kiểm tra bị từ chối với status "409", không nhận được mã booking
* kiểm tra lịch phòng "1" giữ nguyên
```

- `#` ghép với `##` thành một Test Scenario, ở đây là "Tạo booking thất bại khi ngày đặt trùng hoàn toàn với booking cũ". Phần trong ngoặc chỉ để phân biệt các file.
- `*` nằm trước dòng `##` đầu tiên là precondition, chạy trước mỗi scenario trong file.
- `//` là ghi chú, không chạy. `// BUG-…` cho biết scenario đang Fail vì bug nào.
- Ngày trong spec là ngày mẫu, được dời sang ngày khác nếu đã có người đặt. Booking do test tạo được xóa sau mỗi scenario.
- `R1` đến `R4`: quy tắc của đề. R1 là ngày nhận và trả phòng, R2 là phòng và trùng lịch, R3 là thông tin khách, R4 là lưu đúng khi thành công và không lưu gì khi bị từ chối.

<details>
<summary>Giải thích thuật ngữ</summary>

- `ghi lại lịch phòng`: nhớ lịch hiện tại để cuối scenario so lại, không thay đổi gì trên hệ thống.
- `status`: mã hệ thống trả về. Mã 2xx là thành công, 4xx là bị từ chối, 500 là hệ thống gặp lỗi khi xử lý. Nghĩa từng mã ở [docs/notes.md](docs/notes.md#căn-cứ-của-kết-quả-mong-đợi).
- `method`: loại request, GET là xem, POST là tạo mới. `body`: phần thông tin gửi lên khi đặt phòng.
- `field`: một ô thông tin, như tên hoặc email. `token`: mã nhận được khi đăng nhập admin.
- Mã `abc` nằm trong URL, như `/api/room/abc`, thì mong đợi 404. Mã `abc` gửi kèm để lọc, như `?roomid=abc`, thì mong đợi 400.
- `booking_flow.spec`: mỗi dòng `##` đã là một câu đầy đủ, không cần ghép với dòng `#`.

</details>

| Muốn xem | Mở |
|---|---|
| Kiểm tra trường hợp nào | `specs/` |
| Gọi API nào, gửi gì, kiểm tra field nào | `concepts/`. Lịch phòng và danh sách phòng đã được đặt nằm ở `room_calendar.cpt` |
| Code gửi request và so kết quả | `src/test/java/booking/steps/`: `ApiSteps` gửi request, `CheckSteps` so response, `CalendarSteps` so lịch phòng |
| Request đã gửi và response thật | `reports/html-report/specs/`, file cùng tên với spec. Bấm vào từng bước để mở. Response đăng nhập và xem booking được che, vì có token hoặc thông tin khách |

## Chạy test

Cần JDK 17 trở lên và [Gauge](https://docs.gauge.org/getting_started/installing-gauge.html). Không cần cài Maven.

```shell
gauge install java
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
