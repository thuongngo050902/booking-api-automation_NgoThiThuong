# Kiểm thử tự động API đặt phòng khách sạn

Bài tập tuần 4, Automation Testing bằng Gauge và Java.
Hệ thống được kiểm thử: https://automationintesting.online

## Phạm vi kiểm thử

Em chọn API Automation Testing. Từ 91 Test Scenario của tuần 3, em tự động hóa 79 scenario:

| Nhóm | Scenario | Số lượng |
|---|---|---|
| Tra cứu phòng | TS001, TS002, TS003, TS077 | 4 |
| Tra cứu lịch phòng | TS004, TS006, TS080 | 3 |
| Tra cứu phòng đã được đặt | TS007 đến TS015, TS081 đến TS084 | 13 |
| Tạo booking thành công | TS018, TS019, TS020, TS028, TS031, TS032, TS042, TS043, TS044, TS085 | 10 |
| Tạo booking thất bại vì thông tin khách | TS021 đến TS027, TS086 | 8 |
| Tạo booking thất bại vì ngày nhận phòng, ngày trả phòng | TS033 đến TS038, TS088 | 7 |
| Tạo booking thất bại vì trùng với booking cũ | TS045 đến TS049, TS089, TS090 | 7 |
| Tạo booking thất bại vì phòng không tồn tại | TS039 | 1 |
| Tạo booking thất bại vì body, Content-Type hoặc method | TS029, TS030, TS040, TS041, TS050 đến TS053, TS087 | 9 |
| Xem booking theo mã booking | TS054 đến TS057, TS091, TS092 | 6 |
| Xem booking của phòng | TS058, TS060, TS061, TS093 | 4 |
| Dữ liệu khớp giữa các API | TS068 đến TS072, TS097, TS098 | 7 |

Em chọn scenario có kết quả mong đợi rõ ràng, tự chuẩn bị được dữ liệu và chạy lại được nhiều lần. 79 scenario này phủ đủ 6 API và 4 quy tắc đặt phòng bên dưới.

12 scenario chưa tự động hóa:

| Scenario | Lý do |
|---|---|
| TS016, TS017, TS078, TS079, TS094, TS095 | Đề và Swagger chưa quy định kết quả mong đợi |
| TS005, TS059 | Cần phòng chưa có ai đặt, nhưng cả 3 phòng trên trang đều đã có booking của người khác |
| TS073, TS074, TS075 | Phần gọi API giống TS027, TS037, TS045. Phần khác là kiểm database, em không có quyền truy cập |
| TS076 | Hai khách đặt cùng lúc: hai request có thể tới lệch nhau, nên Pass vẫn chưa chứng minh được hệ thống xử lý đúng |

TS001, TS002... là mã scenario ở bài tuần 3. Spec không ghi mã này, muốn biết mã nào là scenario nào thì xem [docs/test-scenarios.md](docs/test-scenarios.md): đủ 91 scenario, kết quả và file spec của từng cái.

Quy tắc đặt phòng:

- R1: ngày nhận phòng và ngày trả phòng bắt buộc, ngày trả phòng phải sau ngày nhận phòng và không tính là một đêm
- R2: phòng phải tồn tại, và không nhận hai booking có chung đêm ở
- R3: tên, họ, email và số điện thoại bắt buộc và phải hợp lệ
- R4: đặt thành công thì thông tin được lưu đúng, lịch phòng có thêm những ngày vừa đặt; bị từ chối thì không có booking mới, lịch phòng giữ nguyên

Status dùng trong các spec. Swagger chỉ mô tả mã 200. Các mã còn lại lấy theo source code của hệ thống như bài tuần 3. Chỗ nào source code không xử lý, như TS038, TS039, TS098, thì chọn theo nghĩa của mã trong chuẩn HTTP:

- 200, 201: thành công, 201 là đã tạo booking
- 400: thông tin gửi lên thiếu hoặc sai
- 403: không có quyền xem
- 404: không tìm thấy phòng hoặc booking
- 405: gửi sai method
- 409: trùng lịch, hoặc ngày trả phòng không sau ngày nhận phòng, hoặc ngày nhận phòng đã qua
- 415: gửi sai Content-Type

## Giới hạn

- TS068, TS097, TS098: chưa đối chiếu database vì em không có quyền truy cập, chỉ kiểm qua API.
- TS056, TS061: tuần 3 dùng token đã hết hạn. Ở đây dùng token đã đăng xuất để không phải chờ hết hạn.
- TS015: chỉ kiểm mã lỗi thuộc nhóm 4xx, vì Swagger không ghi mã cụ thể khi ngày sai định dạng.
- TS038: đề không ghi rõ ngày nhận phòng đã qua thì xử lý thế nào. Em lấy theo thực tế là phải từ chối.
- API không trả về email và số điện thoại, nên hai thông tin này không so được sau khi đặt.

## Kết quả

Chạy đủ 79 scenario ngày 30/12/2026: **61 Pass, 18 Fail, 0 Skipped**.

18 scenario Fail do 11 bug của hệ thống, xem [danh sách bug](#scenario-fail-do-bug-của-hệ-thống). Báo cáo Gauge: tải repo về rồi mở `reports/html-report/index.html`. Số "Success Rate" trong báo cáo tính theo file spec, một file có một scenario Fail thì cả file tính là Fail.

## Cấu trúc

```text
specs/       kịch bản, viết bằng lời thường, mỗi API một thư mục
concepts/    mỗi câu trong kịch bản gọi API nào, gửi gì, kiểm gì
env/         địa chỉ hệ thống
docs/        danh sách 91 Test Scenario tuần 3 và file spec tương ứng
src/test/java/booking/
  api/       gửi request, đọc response
  steps/     code của từng step dùng trong concept và spec
  support/   trạng thái của scenario, lịch phòng, ngày, đăng nhập
reports/     báo cáo của Gauge
```

Mỗi thư mục trong `specs/` là một API, tên thư mục đặt theo API đó:

| Thư mục | API | Dùng để |
|---|---|---|
| `get_room` | `GET /api/room/{roomid}` | Tra cứu phòng |
| `get_booking_summary` | `GET /api/booking/summary?roomid=` | Tra cứu lịch phòng: ngày nào đã có người đặt |
| `get_booking_unavailable` | `GET /api/booking/unavailable` | Tra cứu danh sách phòng đã được đặt trong những ngày cần tìm |
| `create_booking` | `POST /api/booking/` | Tạo booking |
| `get_booking_by_id` | `GET /api/booking/{bookingid}` | Xem một booking theo mã booking |
| `get_booking_by_room` | `GET /api/booking/?roomid=` | Xem các booking của một phòng |
| `integration` | Nhiều API | Kiểm tra dữ liệu khớp giữa các API |

## Cách đọc spec

Dòng `#` ở đầu file ghép với từng dòng `##` thành một câu Test Scenario. Ví dụ "Tạo booking thất bại" và "Khi thiếu ngày nhận phòng" đọc là "Tạo booking thất bại khi thiếu ngày nhận phòng". Các bước nằm trước `##` đầu tiên được chạy trước mỗi scenario trong file.

Trong `specs/create_booking`, file có `failed_with_...` là bị từ chối vì lý do đó, `validation_request_body` và `validation_request_header` là gửi sai body, Content-Type hoặc method.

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
- `-Spec specs/get_room`: chỉ chạy một thư mục. Ghi đường dẫn file để chạy một file, thêm `:số dòng` của scenario để chạy một scenario, ví dụ `-Spec specs/get_room/get_room_failed.spec:7`.
- `-Tags fail`: chỉ chạy một nhóm theo tag.

Ba cách này ghi báo cáo vào `target/report`, không ghi đè báo cáo đầy đủ trong `reports/`.

Script hỏi tài khoản admin của trang web và chỉ dùng trong lần chạy đó. TS054, TS056, TS057, TS058, TS061, TS068, TS069, TS091, TS093 và phần tự xóa booking cần tài khoản này. Không có thì 9 scenario đó được bỏ qua (Skipped) và booking đã tạo không được xóa.

Trên macOS, Linux: khai báo biến môi trường `BOOKING_ADMIN_USERNAME`, `BOOKING_ADMIN_PASSWORD` rồi chạy `sh mvnw -q test-compile gauge:execute`. Chạy một nhóm: `gauge_reports_dir=target/report sh mvnw -q test-compile gauge:execute -Dtags=fail`.

Lệnh kết thúc bằng lỗi build khi có scenario Fail.

Tag nằm ở một dòng dưới tên mỗi file spec, áp dụng cho mọi scenario trong file:

| Tag | Nghĩa |
|---|---|
| `api` | Kiểm thử API |
| `create-booking`, `get-room`, `get-booking-summary`, `get-booking-unavailable`, `get-booking-by-id`, `get-booking-by-room` | API được kiểm |
| `integration` | Kiểm dữ liệu giữa nhiều API |
| `success`, `fail` | Kết quả mong đợi: thành công hoặc bị từ chối |
| `conflict`, `dates`, `guest`, `room` | Lý do bị từ chối: trùng với booking cũ, ngày nhận phòng và ngày trả phòng, thông tin khách, phòng không tồn tại |
| `request-body`, `request-header` | Lý do bị từ chối: body sai, hoặc Content-Type, method sai |
| `R1` đến `R4` | Quy tắc đặt phòng |
| `smoke` | Scenario cơ bản, chạy trước để biết hệ thống còn hoạt động |

## Chạy lại nhiều lần

- Ngày trong spec là ngày mẫu. Nếu đã có người đặt, mọi ngày trong scenario được dời cùng một số ngày sang khoảng còn trống. Scenario gửi nhiều lần thì mỗi lần dùng một khoảng trống khác. Ngày thật được ghi trong báo cáo.
- Sau mỗi scenario, booking vừa tạo được xóa nếu có tài khoản admin.
- Trang web dùng chung, nên bước kiểm tra lịch phòng chỉ so những ngày scenario dùng. Ngày khác có booking bị mất thì báo cáo ghi lại, không tính là Fail, vì có thể do người khác hủy.
- Trang web có lúc bị xóa dữ liệu hoặc trả 500. Scenario Fail mà không nằm trong bảng bug bên dưới thì đọc báo cáo và chạy lại scenario đó trước khi kết luận.

## Scenario Fail do bug của hệ thống

Có 18 scenario Fail, đều do bug đã ghi ở tuần 3. Em giữ nguyên kết quả mong đợi, không sửa để test Pass.

| Bug | Mô tả | Scenario |
|---|---|---|
| BUG-01 | Gửi kèm mã booking cũ thì đặt trùng lịch được | TS090 |
| BUG-02 | Đặt được phòng không tồn tại | TS039, TS098 |
| BUG-03 | Tra cứu bị sót phòng khi ngày tra cứu chỉ trùng một phần booking | TS008, TS009, TS010, TS081 |
| BUG-04 | Không đặt được phòng khi trả phòng đúng ngày khách sau nhận phòng | TS043 |
| BUG-05 | Thiếu email hoặc số điện thoại vẫn đặt được phòng | TS023, TS024 |
| BUG-06 | Thiếu thông tin đặt cọc, hoặc đặt cọc là số, vẫn đặt được phòng | TS029, TS030 |
| BUG-07 | Tên, họ, số điện thoại gửi kiểu số vẫn đặt được phòng | TS087 |
| BUG-08 | Tra cứu phòng không tồn tại trả 500 thay vì 404 | TS002, TS003 |
| BUG-10 | Tra cứu với ngày sai định dạng trả 500 thay vì mã lỗi 4xx | TS015 |
| BUG-11 | Không gửi phần ngày trả 500 thay vì 400 | TS088 |
| BUG-13 | Đặt được phòng cho ngày đã qua | TS038 |

Mã bug lấy theo danh sách bug tuần 3. BUG-09 và BUG-12 nằm ở các scenario chưa tự động hóa.
