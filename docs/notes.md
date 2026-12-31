# Ghi chú

## Quy tắc đặt phòng

- R1: phải có ngày nhận phòng và ngày trả phòng, ngày trả phòng sau ngày nhận phòng. Ngày trả phòng không tính là một đêm.
- R2: phòng phải tồn tại, và không nhận hai booking có chung đêm.
- R3: tên, họ, email và số điện thoại là bắt buộc và phải hợp lệ.
- R4: đặt thành công thì lưu đúng thông tin. Bị từ chối thì không có booking mới, lịch phòng giữ nguyên.

## Căn cứ của kết quả mong đợi

Kết quả mong đợi lấy theo đề trước. [Swagger](https://automationintesting.online/api/booking/swagger-ui/index.html) cho biết field bắt buộc, kiểu dữ liệu và độ dài. Swagger chỉ ghi mã 200, nên mã lỗi lấy theo [source code](https://github.com/mwinteringham/restful-booker-platform) của hệ thống. Source code không xử lý thì theo chuẩn HTTP.

| Mã | Dùng khi | Căn cứ |
|---|---|---|
| 200 | Tra cứu thành công | Swagger |
| 201 | Đã tạo booking | Source code |
| 400 | Thông tin thiếu hoặc sai | Source code. TS015, TS078, TS088, TS095: chuẩn HTTP. TS023, TS024: đề (R3). TS029, TS030, TS087: Swagger |
| 403 | Không có quyền xem | Source code |
| 404 | Không tìm thấy phòng hoặc booking | Source code. TS039, TS098: chuẩn HTTP |
| 405, 415 | Sai method, sai Content-Type | Spring, framework của hệ thống |
| 409 | Trùng lịch, ngày trả phòng trùng hoặc trước ngày nhận phòng | Source code. TS038 (ngày đã qua) dùng cùng mã với các cặp ngày không hợp lệ khác |

## Dữ liệu

- **Ngày trong spec là ngày mẫu.** Nếu đã có người đặt, mọi ngày trong scenario được dời cùng một số ngày sang khoảng trống. Bảng `field | value` gửi nhiều lần thì mỗi lần dùng một khoảng ngày khác. Ngày mẫu phải nằm trong 2029-05-07 đến 2029-05-18. Ngày khác trong tháng 05/2029 sẽ báo lỗi, ngày ngoài tháng này được giữ nguyên. Ngày thật được ghi trong báo cáo.
- **Tự dọn.** Sau mỗi scenario, booking vừa tạo được xóa. Chạy `-NoAdmin` thì không xóa được.
- **Trang web dùng chung.** Lịch phòng chỉ được so trong những ngày scenario dùng, để không Fail vì booking của người khác.

## Khác tuần 3

- TS016, TS017, và mã phòng 0, -1 khi tra cứu lịch hoặc booking: đổi từ 400 sang 200 với danh sách trống, theo source code. Mã 0 và -1 kiểm tra ở TS079, TS094.
- TS002, và mã 0 của TS003: chỉ kiểm tra status 404 và không có thông tin phòng, vì source code trả 404 không có body.
- TS048, TS049: thêm hai cặp ngày, chung ngày nhận phòng và chung ngày trả phòng với booking cũ.
- TS070: thêm một booking cũ cho phòng 1 và phòng 2 để so lịch.
- TS072: thêm bước tra cứu trước khi đặt, để thấy phòng 1 còn trống rồi mới bị khách khác đặt.
- TS079, TS094: dùng phòng 888888 thay cho 999999, vì TS039 và TS098 đặt thử ở phòng 999999.
- TS028: lần đặt thứ hai từ 2029-05-14 đến 2029-05-17. TS072, TS098: đổi tên khách.
- TS056, TS061: dùng token đã đăng xuất thay cho token hết hạn.
- BUG-12 (tra cứu với ngày trả phòng trùng hoặc trước ngày nhận phòng vẫn trả 200) không tính là bug, vì đề không quy định cho phần tra cứu và source code trả danh sách trống. BUG-03 vẫn tính, vì tra cứu sót phòng làm khách tưởng phòng còn trống, trái với R2.

## Giới hạn

- Trang web dùng chung nên scenario nào tạo booking cũng có thể Fail nếu người khác đặt đúng khoảng ngày đó trong lúc chạy. TS050, TS051, TS058, TS080, TS082 dễ bị nhất, vì so cả lịch hoặc cả danh sách. Bốn scenario đầu có tag `retry`: Fail thì tự chạy lại, tổng cộng tối đa 3 lần.
- TS038 dùng ngày cố định, nên được bỏ qua (Skipped) nếu ngày đó đã có booking.
- TS016, TS017 chạy ở những ngày chưa ai đặt, nên chỉ xác nhận hệ thống không báo lỗi. TS012, TS013 phải chạy lại sau khi sửa BUG-03, vì bug này cũng làm phòng bị sót khỏi danh sách.
- TS076 gửi hai request gần như cùng lúc, thử 3 lần, nên không loại trừ hết lỗi đặt cùng lúc.
- Hệ thống không trả về email và số điện thoại sau khi đặt, nên hai thông tin này không so được.
- Thông báo lỗi chỉ kiểm tra field `error` không để trống. Bài test qua API, không đối chiếu database.
- BUG-09: nguy cơ SQL injection kết luận từ source code, không thử tấn công trên trang.

## Gửi request bằng tay

Dùng Git Bash hoặc Terminal của macOS, Linux. Ngày đã có người đặt thì đổi sang ngày khác.

```shell
curl -i -L "https://automationintesting.online/api/booking/" \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"roomid":1,"firstname":"Testan","lastname":"Nguyenqc","email":"qc.test@example.com","phone":"01234567890","depositpaid":false,"bookingdates":{"checkin":"2029-05-10","checkout":"2029-05-13"}}'
curl -i -L "https://automationintesting.online/api/room/999999" -H "Accept: application/json"
```

Đăng nhập và xóa booking:

Tài khoản demo ghi trong README của [source code hệ thống](https://github.com/mwinteringham/restful-booker-platform). Token nằm trong header `Set-Cookie` của lệnh đầu. Trang dùng chung, nên thử xong thì xóa booking.

```shell
curl -i "https://automationintesting.online/api/auth/login" -H "Content-Type: application/json" -d '{"username":"<tài khoản>","password":"<mật khẩu>"}'
curl -i -X DELETE "https://automationintesting.online/api/booking/<bookingid>" -H "Cookie: token=<token>"
```

## Tùy chọn khi chạy

Thêm vào cuối lệnh `run-tests.ps1`:

- `-Spec specs/get_room`: chỉ chạy một thư mục hoặc một file. Nhiều thư mục thì viết `"specs/get_room,specs/integration"`. Thêm `:số dòng` sau tên file để chạy một scenario.
- `-Tags smoke`: chỉ chạy một nhóm. `smoke` gồm 2 scenario kiểm tra nhanh: tra cứu phòng và tạo booking.
- `-NoAdmin`: không cần tài khoản admin.

Đã khai báo sẵn biến `BOOKING_ADMIN_USERNAME`, `BOOKING_ADMIN_PASSWORD` thì script không hỏi tài khoản. Đây là tài khoản demo công khai, ghi trong README của [source code hệ thống](https://github.com/mwinteringham/restful-booker-platform).

Test hệ thống ở địa chỉ khác: sửa `base_url` trong `env/default/default.properties`. Không chạy song song (`--parallel`), vì các scenario dùng chung lịch phòng và token admin.

## Chạy trên macOS, Linux

Khai báo `BOOKING_ADMIN_USERNAME`, `BOOKING_ADMIN_PASSWORD` rồi chạy:

```shell
sh mvnw -q test-compile gauge:execute
```

Chạy một phần thì thêm `-DspecsDir=specs/get_room` vào cuối, và `gauge_reports_dir=target/report` vào đầu lệnh để không ghi đè báo cáo trong `reports/`.

## Đọc báo cáo Gauge

- Màu đỏ là Fail, màu xanh là Pass. Scenario tên "… thất bại" mà Pass nghĩa là hệ thống từ chối đúng.
- Nhiều spec trùng tên. File báo cáo của mỗi spec nằm trong `reports/html-report/specs/`, cùng thư mục và cùng tên với file spec.
- Token, mật khẩu và response của API xem booking được che. Tên, email, số điện thoại trong request là dữ liệu mẫu.

## Từ một bước trong spec tới code

1. Chép câu sau dấu `*` trong spec, bỏ phần trong ngoặc kép, rồi tìm trong `concepts/` ở các dòng bắt đầu bằng `#`.
2. Dòng `*` trong concept là step, tìm ở dòng `@Step` trong `src/test/java/booking/steps/`, hoặc là một concept khác, tìm tiếp trong `concepts/`.
3. `ApiSteps` gửi request, `CheckSteps` so response, `CalendarSteps` so lịch phòng.

## Ký hiệu trong spec

- Dòng `#` ghép với dòng `## Khi …` thành một Test Scenario. Dòng `*` nằm trước dòng `##` đầu tiên là precondition, chạy trước mỗi scenario trong file.
- Dòng chữ thường, không bắt đầu bằng `#`, `*`, `|` hay `tags:`, là ghi chú, không chạy.
- `ghi lại lịch phòng`: nhớ lịch hiện tại để cuối scenario so lại, không thay đổi gì trên hệ thống.
- Mã `abc` nằm trong URL, như `/api/room/abc`, thì mong đợi 404. Mã `abc` gửi kèm để lọc, như `?roomid=abc`, thì mong đợi 400.
- `booking_flow.spec`: mỗi dòng `##` đã là một câu đầy đủ, không cần ghép với dòng `#`.

## Ký hiệu trong concept

| Ký hiệu | Nghĩa |
|---|---|
| `<mã phòng>` | Param, lấy từ câu gọi concept |
| `$.bookingdates.checkin` | Field `checkin` nằm trong `bookingdates` của JSON |
| `:SC_bookingId` | Giá trị đã lưu ở bước trước của cùng scenario |
| `:ENV_BOOKING_ADMIN_USERNAME` | Giá trị lấy từ environment variable |
| `không gửi`, `""`, `null`, `3 khoảng trắng` | Giá trị đặc biệt trong bảng: bỏ hẳn field, để trống, gửi null, gửi ba dấu cách |
| `not null`, `not empty`, `not exist` | Phải có giá trị, phải là chữ và không để trống, phải không có field này |

## Tag

| Tag | Nghĩa |
|---|---|
| `retry` | Scenario phải so cả lịch hoặc tổng số booking của phòng, Fail thì tự chạy lại, tổng cộng tối đa 3 lần |
| `smoke` | Scenario cơ bản, chạy trước để biết hệ thống còn hoạt động |
| `success`, `fail` | Kết quả mong đợi: thành công hoặc bị từ chối |
| `api`, `integration` | Kiểm tra từng API, kiểm tra dữ liệu giữa nhiều API |
| `create-booking`, `get-room`, `get-booking-summary`, `get-booking-unavailable`, `get-booking-by-id`, `get-booking-by-room` | API được kiểm tra |
| `conflict`, `dates`, `guest`, `room`, `request-body`, `request-header` | Lý do bị từ chối |
| `R1` đến `R4` | Quy tắc đặt phòng |
