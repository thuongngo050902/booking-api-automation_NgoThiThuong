# Ghi chú

## Quy tắc đặt phòng

- R1: phải có ngày nhận phòng và ngày trả phòng, ngày trả phòng sau ngày nhận phòng. Ngày trả phòng không tính là một đêm.
- R2: phòng phải tồn tại, và không nhận hai booking có chung đêm.
- R3: tên, họ, email và số điện thoại là bắt buộc và phải hợp lệ.
- R4: đặt thành công thì lưu đúng thông tin. Bị từ chối thì không có booking mới, lịch phòng giữ nguyên.

## Căn cứ của kết quả mong đợi

Đề cho biết hệ thống phải làm gì. [Swagger](https://automationintesting.online/api/booking/swagger-ui/index.html) cho biết field nào bắt buộc, kiểu dữ liệu và độ dài, nhưng chỉ ghi mã 200. Vì vậy mã lỗi lấy theo [source code](https://github.com/mwinteringham/restful-booker-platform) của hệ thống. Source code không xử lý thì chọn theo chuẩn HTTP.

| Mã | Dùng khi | Căn cứ |
|---|---|---|
| 200 | Tra cứu thành công | Swagger |
| 201 | Đã tạo booking | Source code |
| 400 | Thông tin thiếu hoặc sai | Source code, trừ các scenario ghi bên dưới |
| 403 | Không có quyền xem | Source code |
| 404 | Không tìm thấy phòng hoặc booking | Source code. Tra cứu phòng (TS002, TS003): source code có ghi 404 nhưng bị lỗi trước khi chạy tới đó. Đặt phòng không tồn tại (TS039, TS098): chuẩn HTTP |
| 405, 415 | Sai method, sai Content-Type | Source code chỉ khai báo method được nhận. Hai mã này do Spring, framework của hệ thống, tự trả |
| 409 | Trùng lịch, ngày trả phòng trùng hoặc trước ngày nhận phòng | Source code. Ngày nhận phòng đã qua (TS038): đề không ghi rõ, em hiểu là phải từ chối, và chọn 409 vì source code trả 409 cho các cặp ngày không hợp lệ khác |

Các scenario mong đợi 400 mà source code không trả 400:

- TS015, TS078, TS088, TS095: source code không xử lý, chọn theo chuẩn HTTP.
- TS023, TS024: đề yêu cầu bắt buộc (R3), mã lấy giống các thông tin khách khác.
- TS029: source code có ghi đặt cọc là bắt buộc, nhưng không có tác dụng.
- TS030, TS087: Swagger ghi rõ kiểu dữ liệu, mã lấy giống các thông tin sai khác.

TS038, TS039, TS098: hệ thống chưa xử lý nên mã là do em chọn. Nếu dev sửa các bug này, hoặc BUG-01, mà dùng mã khác thì cần thống nhất lại mã với dev trước khi kết luận Fail.

Tra cứu lịch hoặc booking của phòng không tồn tại (TS079, TS094): source code trả 200 với danh sách trống. Với phòng không tồn tại như 888888 thì giống tuần 3. Với mã 0 và -1 thì tuần 3 em mong đợi 400, nay đổi theo source code.

## Dữ liệu

- **Ngày trong spec là ngày mẫu.** Nếu đã có người đặt, mọi ngày trong scenario được dời cùng một số ngày sang khoảng trống. Bước "tạo booking nhiều lần, mỗi lần chỉ đổi một field" thì mỗi lần dùng một khoảng trống khác. Ngày thật được ghi trong báo cáo.
- **Tự dọn.** Sau mỗi scenario, booking vừa tạo được xóa. Chạy `-NoAdmin` thì không xóa được.
- **Trang web dùng chung.** Lịch phòng chỉ được so trong những ngày scenario dùng, để không Fail vì booking của người khác.

## Chạy trên macOS, Linux

Khai báo `BOOKING_ADMIN_USERNAME`, `BOOKING_ADMIN_PASSWORD` rồi chạy:

```shell
sh mvnw -q test-compile gauge:execute
```

Chạy một phần thì thêm `-DspecsDir=specs/get_room` vào cuối, và `gauge_reports_dir=target/report` vào đầu lệnh để không ghi đè báo cáo trong `reports/`.

## Giới hạn

- TS050, TS051, TS080 không gửi ngày nên phải so cả lịch. TS058 so tổng số booking của phòng. TS082 cần mọi phòng đều trống. Năm scenario này có thể Fail nếu người khác đặt phòng đúng lúc chạy. Bốn scenario đầu có tag `retry` nên Fail thì tự chạy lại, tổng cộng tối đa 3 lần. Lỗi lần nào cũng xảy ra thì vẫn Fail, còn lỗi lúc có lúc không thì có thể bị bỏ sót.
- TS079, TS094 dùng phòng 888888 không tồn tại, thay cho 999999 của tuần 3, vì TS039 và TS098 có thể tạo booking ở phòng 999999. BUG-02 cho đặt cả phòng 888888, nên hai scenario có thể Fail nếu có người đặt. TS082 cũng vậy với các phòng không tồn tại khác.
- Mã phòng 0 và -1 (TS078, TS095 của tuần 3), ngày trả phòng trùng hoặc trước ngày nhận phòng khi tra cứu (TS016, TS017): tuần 3 em mong đợi 400. Đề không quy định, nên em đổi theo source code: trả 200 với danh sách trống. Mã 0 và -1 chuyển sang kiểm tra ở TS079, TS094. TS016, TS017 chạy ở những ngày chưa ai đặt, nên chỉ cho biết API không báo lỗi, chưa cho biết danh sách có đúng khi phòng đã có người đặt.
- TS076 gửi hai request gần như cùng lúc, 3 lần. Cả hai khách đều nhận 201 là lỗi của hệ thống. Fail vì lý do khác, ví dụ mất mạng, thì chạy lại. Pass thì chưa chứng minh được hệ thống luôn đúng.
- TS012, TS013 đang Pass, nhưng BUG-03 cũng làm phòng bị sót khỏi danh sách. Sửa BUG-03 xong cần chạy lại.
- TS068, TS097, TS098 chỉ kiểm tra qua API, chưa đối chiếu database vì em không có quyền truy cập.
- TS068 gọi API giống TS054. Em giữ cả hai như tuần 3: TS054 kiểm tra API xem booking, TS068 kiểm tra dữ liệu giữa hai API. TS073, TS074, TS075 thì không đưa vào, vì TS027, TS037, TS045 đã kiểm tra cả lịch phòng giữ nguyên.
- TS002, và mã 0 của TS003: tuần 3 em mong đợi 404 có thông báo lỗi. Source code trả 404 không có body với các mã này, nên test chỉ kiểm tra status 404 và không có thông tin phòng.
- TS048, TS049: tuần 3 mỗi scenario có một cặp ngày. Em thêm hai cặp, chung ngày nhận phòng và chung ngày trả phòng với booking cũ.
- TS070: em tạo thêm một booking cũ cho phòng 1 và phòng 2, để chắc chắn có lịch cũ mà so.
- TS072: em thêm bước tra cứu trước khi đặt, để thấy phòng 1 còn trống rồi mới bị khách khác đặt mất.
- TS072, TS098 dùng tên khách khác tuần 3, không ảnh hưởng kết quả.
- TS028 đặt lần thứ hai từ 2029-05-14 đến 2029-05-17, tuần 3 là 2029-05-13 đến 2029-05-16. Trường hợp đặt đúng ngày booking cũ trả phòng đã có ở TS042.
- TS056, TS061 dùng token đã đăng xuất thay cho token hết hạn, để không phải chờ.
- TS038 dùng ngày cố định, nên bị bỏ qua (Skipped) nếu ngày đó đã có booking, của người khác hoặc của lần chạy `-NoAdmin` trước.
- API không trả về email và số điện thoại, nên không so được sau khi đặt.
- Response báo lỗi phải có Content-Type `application/json` và field `error` không được để trống, theo cách hệ thống đang báo lỗi. Chưa kiểm tra nội dung lỗi, vì hệ thống không phải lúc nào cũng ghi field nào sai. Response 409, 403, và 404 với mã là số từ 0 trở lên (ví dụ 999999), không có body để kiểm tra. Mã `abc` và `-1` thì có, nên TS003, TS091 phải có thông báo lỗi.
- Nếu mất mạng ngay sau khi hệ thống tạo booking, test không nhận được mã nên không xóa được booking đó.
- Booking được xóa theo mã. Nếu trang web bị xóa dữ liệu đúng lúc test đang chạy, mã có thể được cấp lại cho người khác. Khả năng này rất thấp.
- Ngoài bảng bug mà có scenario Fail thì đọc báo cáo và chạy lại trước khi kết luận, vì trang web có lúc bị xóa dữ liệu hoặc trả 500.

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
