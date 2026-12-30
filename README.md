# Kiểm thử tự động API đặt phòng khách sạn

Bài tập tuần 4, Automation Testing bằng Gauge và Java.
Hệ thống được kiểm thử: https://automationintesting.online

## Phạm vi kiểm thử

Em chọn API Automation Testing. Từ 91 Test Scenario của tuần 3, em tự động hóa 42 scenario:

| Nhóm | Scenario | Số lượng |
|---|---|---|
| Tra cứu phòng, lịch phòng | TS001, TS002, TS004 | 3 |
| Tra cứu phòng đã được đặt | TS008, TS009, TS010 | 3 |
| Tạo booking thành công | TS018, TS019, TS020, TS028, TS031, TS032, TS042, TS043, TS044 | 9 |
| Thất bại vì thông tin khách | TS021 đến TS027 | 7 |
| Thất bại vì thời gian lưu trú | TS033, TS034, TS036, TS037 | 4 |
| Thất bại vì trùng lịch với booking cũ | TS045 đến TS049, TS089, TS090 | 7 |
| Thất bại vì phòng không tồn tại | TS039 | 1 |
| Xem booking, có và không có token | TS054, TS055, TS060 | 3 |
| Dữ liệu khớp giữa các API | TS068 đến TS071, TS097 | 5 |

Danh sách đủ 91 scenario và lý do chưa tự động hóa từng cái: [docs/test-scenarios.md](docs/test-scenarios.md).

Em chọn theo các tiêu chí: phủ đủ 6 API và 4 quy tắc đặt phòng bên dưới, kết quả đúng sai rõ ràng, cần chạy lại nhiều lần.

- R1: ngày nhận và ngày trả bắt buộc, ngày trả phải sau ngày nhận và không tính là một đêm
- R2: phòng phải tồn tại, và không nhận hai booking có chung đêm ở
- R3: tên, họ, email và số điện thoại bắt buộc và phải hợp lệ
- R4: đặt thành công thì thông tin được lưu đúng, lịch phòng có thêm những ngày vừa đặt; bị từ chối thì không có booking mới, lịch phòng giữ nguyên

Bước đối chiếu database ở TS068 và TS097 chưa tự động hóa, vì em không có quyền truy cập database.

## Kết quả

Chạy đủ 42 scenario ngày 30/12/2026: **33 Pass, 9 Fail, 0 Skipped**.

9 scenario Fail do bug của hệ thống, xem [danh sách bug](#scenario-fail-do-bug-của-hệ-thống). Báo cáo Gauge: tải repo về rồi mở `reports/html-report/index.html`. Số "Success Rate" trong báo cáo tính theo file spec, một file có một scenario Fail thì cả file tính là Fail.

## Cấu trúc

```text
specs/       kịch bản, viết bằng lời thường
concepts/    mỗi câu trong kịch bản gọi API nào, gửi gì, kiểm gì
env/         địa chỉ hệ thống
docs/        danh sách 91 Test Scenario tuần 3
src/test/java/booking/
  api/       gửi request, đọc response
  steps/     code của từng step dùng trong concept và spec
  support/   trạng thái của scenario, lịch phòng, ngày, đăng nhập
reports/     báo cáo của Gauge
```

## Cách đọc concept

Đọc file trong `concepts/` là đủ thông tin để tự gửi lại request bằng Postman. Ví dụ câu `tạo booking cho phòng "1" từ "2029-05-10" đến "2029-05-13"` nằm trong [create_booking.cpt](concepts/create_booking.cpt).

| Trong concept | Nghĩa |
|---|---|
| `gửi request "POST" đến "/api/booking/"` | Gửi POST đến https://automationintesting.online/api/booking/ |
| `<mã phòng>` | Tham số, lấy giá trị từ câu gọi concept |
| `$.bookingdates.checkin` | Field `checkin` nằm trong `bookingdates` của JSON |
| `:SC_bookingId` | Giá trị đã lưu ở bước trước của cùng scenario |
| `:ENV_BOOKING_ADMIN_USERNAME` | Giá trị lấy từ biến môi trường |
| `not null`, `not empty`, `not exist` | Phải có giá trị, phải là chữ không rỗng, phải không có field này |

Mọi request đều gửi kèm header `Accept: application/json`. Đường dẫn có dấu `/` ở cuối bị chuyển hướng 308, khi gửi bằng tay cần giữ nguyên method và body.

## Cài đặt

1. Tải repo về và mở terminal trong thư mục project.
2. Cài JDK 17 trở lên, đặt biến môi trường `JAVA_HOME`.
3. Cài Gauge theo https://docs.gauge.org/getting_started/installing-gauge.html
4. Cài plugin:

```shell
gauge install java
gauge install html-report
```

Không cần cài Maven, project có sẵn `mvnw`. Dòng `"mvn": executable file not found` khi chạy không ảnh hưởng kết quả.

## Chạy test

Trên Windows, chạy tất cả:

```powershell
powershell -ExecutionPolicy Bypass -File .\run-tests.ps1
```

Thêm vào cuối lệnh:

- `-NoAdmin`: không dùng tài khoản admin.
- `-Scenario TS018`: chỉ chạy một scenario.
- `-Tags fail`: chỉ chạy một nhóm theo tag.

Ba cách này ghi báo cáo vào `target/report`, không ghi đè báo cáo đầy đủ trong `reports/`.

Script hỏi tài khoản admin của trang web và chỉ dùng trong lần chạy đó. TS054, TS068, TS069 và phần tự xóa booking cần tài khoản này. Không có thì ba scenario được bỏ qua (Skipped) và booking đã tạo không được xóa.

Trên macOS, Linux: khai báo biến môi trường `BOOKING_ADMIN_USERNAME`, `BOOKING_ADMIN_PASSWORD` rồi chạy `sh mvnw -q test-compile gauge:execute`. Chạy một nhóm: `gauge_reports_dir=target/report sh mvnw -q test-compile gauge:execute -Dtags=fail`.

Lệnh kết thúc bằng lỗi build khi có scenario Fail.

Tag nằm ở một dòng dưới tên mỗi file spec, áp dụng cho mọi scenario trong file:

| Tag | Nghĩa |
|---|---|
| `api` | Kiểm thử API |
| `create-booking`, `get-room`, `get-booking-summary`, `get-booking-unavailable`, `get-booking-by-id`, `get-booking-by-room` | API được kiểm |
| `integration` | Kiểm dữ liệu giữa nhiều API |
| `success`, `fail` | Kết quả mong đợi: thành công hoặc bị từ chối |
| `conflict`, `dates`, `guest`, `room` | Lý do bị từ chối: trùng lịch, thời gian lưu trú, thông tin khách, phòng không tồn tại |
| `R1` đến `R4` | Quy tắc đặt phòng |
| `smoke` | Scenario cơ bản, chạy trước để biết hệ thống còn hoạt động |

## Chạy lại nhiều lần

- Ngày trong spec là ngày mẫu. Nếu đã có người đặt, mọi ngày trong scenario được dời cùng một số ngày sang khoảng còn trống. Scenario gửi nhiều lần thì mỗi lần dùng một khoảng trống khác. Ngày thật được ghi trong báo cáo.
- Sau mỗi scenario, booking vừa tạo được xóa nếu có tài khoản admin.
- Trang web dùng chung, nên bước kiểm tra lịch phòng chỉ so những ngày scenario dùng. Ngày khác có booking bị mất thì báo cáo ghi lại, không tính là Fail, vì có thể do người khác hủy.
- Trang web có lúc bị xóa dữ liệu hoặc trả 500. Scenario Fail mà không nằm trong bảng bug bên dưới thì đọc báo cáo và chạy lại scenario đó trước khi kết luận.

## Scenario Fail do bug của hệ thống

Có 9 scenario Fail, đều do bug đã ghi ở tuần 3. Em giữ nguyên kết quả mong đợi, không sửa để test Pass.

| Bug | Mô tả | Scenario |
|---|---|---|
| BUG-01 | Gửi kèm mã booking cũ thì đặt trùng lịch được | TS090 |
| BUG-02 | Đặt được phòng không tồn tại | TS039 |
| BUG-03 | Tra cứu bị sót phòng khi ngày tra cứu chỉ trùng một phần booking | TS008, TS009, TS010 |
| BUG-04 | Không đặt được phòng khi trả phòng đúng ngày khách sau nhận phòng | TS043 |
| BUG-05 | Thiếu email hoặc số điện thoại vẫn đặt được phòng | TS023, TS024 |
| BUG-08 | Tra cứu phòng không tồn tại trả 500 thay vì 404 | TS002 |

Mã bug lấy theo danh sách bug tuần 3. BUG-06, BUG-07 và BUG-09 đến BUG-13 nằm ở các scenario chưa tự động hóa.
