# Danh sách 91 Test Scenario tuần 3

42 scenario đã tự động hóa, 49 scenario chưa.

## Tra cứu phòng (2/4)

| Mã | Test Scenario | Tự động hóa | Lý do chưa làm |
|---|---|---|---|
| TS003 | Tra cứu phòng thất bại khi mã phòng không hợp lệ | Chưa | Chỉ kiểm kiểu, định dạng hoặc method của request, không thuộc R1 đến R4, để lần sau |
| TS077 | Tra cứu phòng thất bại khi gửi sai method | Chưa | Chỉ kiểm kiểu, định dạng hoặc method của request, không thuộc R1 đến R4, để lần sau |
| TS001 | Tra cứu phòng thành công khi phòng tồn tại | Có | |
| TS002 | Tra cứu phòng thất bại khi phòng không tồn tại | Có | |

## Tra cứu lịch phòng (1/6)

| Mã | Test Scenario | Tự động hóa | Lý do chưa làm |
|---|---|---|---|
| TS006 | Tra cứu lịch phòng thất bại khi thiếu mã phòng | Chưa | Chỉ kiểm request thiếu mã phòng, không thuộc R1 đến R4, để lần sau |
| TS078 | Tra cứu lịch phòng thất bại khi mã phòng không hợp lệ | Chưa | Chỉ kiểm kiểu, định dạng hoặc method của request, không thuộc R1 đến R4, để lần sau |
| TS080 | Tra cứu lịch phòng thất bại khi gửi sai method | Chưa | Chỉ kiểm kiểu, định dạng hoặc method của request, không thuộc R1 đến R4, để lần sau |
| TS004 | Tra cứu lịch phòng thành công khi phòng đã có người đặt | Có | |
| TS005 | Tra cứu lịch phòng thành công khi phòng chưa có ai đặt | Chưa | TS004 và TS070 đã kiểm nội dung lịch phòng |
| TS079 | Tra cứu lịch phòng không thấy ngày nào được đặt khi phòng không tồn tại | Chưa | Phòng không tồn tại đã kiểm ở TS002, TS039 |

## Tra cứu phòng đã được đặt (3/15)

| Mã | Test Scenario | Tự động hóa | Lý do chưa làm |
|---|---|---|---|
| TS014 | Tra cứu danh sách phòng đã được đặt thất bại khi thiếu ngày nhận hoặc ngày trả | Chưa | Thiếu ngày đã kiểm khi tạo booking ở TS033, TS034 |
| TS015 | Tra cứu danh sách phòng đã được đặt thất bại khi ngày sai định dạng | Chưa | Chỉ kiểm kiểu, định dạng hoặc method của request, không thuộc R1 đến R4, để lần sau |
| TS084 | Tra cứu danh sách phòng đã được đặt thất bại khi gửi sai method | Chưa | Chỉ kiểm kiểu, định dạng hoặc method của request, không thuộc R1 đến R4, để lần sau |
| TS007 | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu trùng hoàn toàn với booking | Chưa | TS071 đã tra cứu đúng những ngày của booking |
| TS008 | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu trùng những đêm đầu của booking | Có | |
| TS009 | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu trùng những đêm cuối của booking | Có | |
| TS010 | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu nằm trong thời gian của booking | Có | |
| TS011 | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu bao gồm toàn bộ thời gian của booking | Chưa | Cùng quy tắc với TS008 đến TS010 |
| TS081 | Tra cứu danh sách phòng đã được đặt thấy phòng 1 khi ngày tra cứu chỉ trùng 1 đêm với booking | Chưa | Cùng quy tắc với TS008 đến TS010 |
| TS012 | Tra cứu danh sách phòng đã được đặt không thấy phòng 1 khi ngày trả trùng ngày nhận của booking | Chưa | Hai khách trả, nhận phòng cùng ngày đã kiểm ở TS042, TS043 |
| TS013 | Tra cứu danh sách phòng đã được đặt không thấy phòng 1 khi ngày nhận trùng ngày trả của booking | Chưa | Hai khách trả, nhận phòng cùng ngày đã kiểm ở TS042, TS043 |
| TS082 | Tra cứu danh sách phòng đã được đặt không thấy phòng nào khi chưa có ai đặt phòng trong những ngày đó | Chưa | TS071 đã kiểm danh sách không có phòng 1 trước khi đặt |
| TS083 | Tra cứu danh sách phòng đã được đặt thấy đủ các phòng khi có nhiều phòng được đặt trong những ngày đó | Chưa | TS071 đã kiểm với một phòng, để lần sau |
| TS016 | Tra cứu danh sách phòng đã được đặt thất bại khi ngày trả trùng ngày nhận | Chưa | Cùng quy tắc R1 với TS036, TS037, khác API |
| TS017 | Tra cứu danh sách phòng đã được đặt thất bại khi ngày trả trước ngày nhận | Chưa | Cùng quy tắc R1 với TS036, TS037, khác API |

## Tạo booking (28/42)

| Mã | Test Scenario | Tự động hóa | Lý do chưa làm |
|---|---|---|---|
| TS021 | Tạo booking thất bại khi thiếu hoặc để trống tên | Có | |
| TS022 | Tạo booking thất bại khi thiếu hoặc để trống họ | Có | |
| TS023 | Tạo booking thất bại khi thiếu hoặc để trống email | Có | |
| TS024 | Tạo booking thất bại khi thiếu hoặc để trống số điện thoại | Có | |
| TS029 | Tạo booking thất bại khi thiếu thông tin đặt cọc | Chưa | Đặt cọc không thuộc R1 đến R4, để lần sau |
| TS033 | Tạo booking thất bại khi thiếu ngày nhận | Có | |
| TS034 | Tạo booking thất bại khi thiếu ngày trả | Có | |
| TS088 | Tạo booking thất bại khi thiếu cả ngày nhận và ngày trả | Chưa | TS033, TS034 đã kiểm thiếu từng ngày |
| TS040 | Tạo booking thất bại khi thiếu mã phòng | Chưa | Chỉ kiểm request thiếu mã phòng, để lần sau |
| TS087 | Tạo booking thất bại khi thông tin khách hoặc ngày lưu trú sai kiểu dữ liệu | Chưa | Chỉ kiểm kiểu, định dạng hoặc method của request, không thuộc R1 đến R4, để lần sau |
| TS030 | Tạo booking thất bại khi thông tin đặt cọc không hợp lệ | Chưa | Đặt cọc không thuộc R1 đến R4, để lần sau |
| TS086 | Tạo booking thất bại khi tên hoặc họ chỉ có khoảng trắng | Chưa | Tên, họ để trống đã kiểm ở TS021, TS022 |
| TS025 | Tạo booking thất bại khi tên, họ hoặc số điện thoại quá ngắn | Có | |
| TS026 | Tạo booking thất bại khi tên, họ hoặc số điện thoại quá dài | Có | |
| TS027 | Tạo booking thất bại khi email sai định dạng | Có | |
| TS035 | Tạo booking thất bại khi ngày sai định dạng | Chưa | Chỉ kiểm kiểu, định dạng hoặc method của request, không thuộc R1 đến R4, để lần sau |
| TS041 | Tạo booking thất bại khi mã phòng không hợp lệ | Chưa | Chỉ kiểm kiểu, định dạng hoặc method của request, không thuộc R1 đến R4, để lần sau |
| TS050 | Tạo booking thất bại khi body trống | Chưa | Chỉ kiểm kiểu, định dạng hoặc method của request, không thuộc R1 đến R4, để lần sau |
| TS051 | Tạo booking thất bại khi body không đúng định dạng JSON | Chưa | Chỉ kiểm kiểu, định dạng hoặc method của request, không thuộc R1 đến R4, để lần sau |
| TS052 | Tạo booking thất bại khi gửi sai Content-Type | Chưa | Chỉ kiểm kiểu, định dạng hoặc method của request, không thuộc R1 đến R4, để lần sau |
| TS053 | Tạo booking thất bại khi gửi sai method | Chưa | Chỉ kiểm kiểu, định dạng hoặc method của request, không thuộc R1 đến R4, để lần sau |
| TS018 | Tạo booking thành công khi thông tin đặt phòng đầy đủ và hợp lệ | Có | |
| TS019 | Tạo booking thành công khi tên, họ, số điện thoại ngắn nhất được phép | Có | |
| TS020 | Tạo booking thành công khi tên, họ, số điện thoại dài nhất được phép | Có | |
| TS085 | Tạo booking thành công khi tên, họ có dấu tiếng Việt | Chưa | Tên, họ hợp lệ đã kiểm ở TS018 đến TS020 |
| TS028 | Tạo booking thành công khi khách đã cọc hoặc chưa cọc | Có | |
| TS031 | Tạo booking thành công khi khách ở 1 đêm | Có | |
| TS032 | Tạo booking thành công khi khách ở nhiều đêm | Có | |
| TS036 | Tạo booking thất bại khi ngày trả trùng ngày nhận | Có | |
| TS037 | Tạo booking thất bại khi ngày trả trước ngày nhận | Có | |
| TS038 | Tạo booking thất bại khi ngày nhận phòng đã qua | Chưa | Chưa rõ requirement có cho đặt ngày đã qua hay không |
| TS042 | Tạo booking thành công khi nhận phòng đúng ngày booking cũ trả phòng | Có | |
| TS043 | Tạo booking thành công khi trả phòng đúng ngày booking cũ nhận phòng | Có | |
| TS044 | Tạo booking thành công khi trùng ngày với booking cũ nhưng khác phòng | Có | |
| TS045 | Tạo booking thất bại khi trùng hoàn toàn với booking cũ | Có | |
| TS046 | Tạo booking thất bại khi trùng những đêm đầu của booking cũ | Có | |
| TS047 | Tạo booking thất bại khi trùng những đêm cuối của booking cũ | Có | |
| TS048 | Tạo booking thất bại khi ngày đặt nằm trong thời gian của booking cũ | Có | |
| TS049 | Tạo booking thất bại khi ngày đặt bao gồm toàn bộ thời gian của booking cũ | Có | |
| TS089 | Tạo booking thất bại khi chỉ trùng 1 đêm với booking cũ | Có | |
| TS090 | Tạo booking thất bại khi trùng lịch và gửi kèm mã booking cũ | Có | |
| TS039 | Tạo booking thất bại khi phòng không tồn tại | Có | |

## Xem booking (2/6)

| Mã | Test Scenario | Tự động hóa | Lý do chưa làm |
|---|---|---|---|
| TS091 | Xem booking thất bại khi mã booking không hợp lệ | Chưa | Chỉ kiểm kiểu, định dạng hoặc method của request, không thuộc R1 đến R4, để lần sau |
| TS092 | Xem booking thất bại khi gửi sai method | Chưa | Chỉ kiểm kiểu, định dạng hoặc method của request, không thuộc R1 đến R4, để lần sau |
| TS054 | Xem booking thành công khi có token admin và booking tồn tại | Có | |
| TS057 | Xem booking thất bại khi booking không tồn tại | Chưa | Không thuộc R1 đến R4, để lần sau |
| TS055 | Xem booking thất bại khi không gửi token | Có | |
| TS056 | Xem booking thất bại khi token không hợp lệ | Chưa | TS055 đã kiểm trường hợp không gửi token |

## Xem booking của phòng (1/7)

| Mã | Test Scenario | Tự động hóa | Lý do chưa làm |
|---|---|---|---|
| TS095 | Xem booking của phòng thất bại khi mã phòng không hợp lệ | Chưa | Chỉ kiểm kiểu, định dạng hoặc method của request, không thuộc R1 đến R4, để lần sau |
| TS058 | Xem booking của phòng thành công khi có token admin và phòng đã có người đặt | Chưa | TS069 đã xem booking của phòng bằng token admin |
| TS059 | Xem booking của phòng thành công khi có token admin và phòng chưa có ai đặt | Chưa | Không thuộc R1 đến R4, để lần sau |
| TS093 | Xem booking của tất cả phòng thành công khi có token admin và không gửi mã phòng | Chưa | Không thuộc R1 đến R4, để lần sau |
| TS094 | Xem booking của phòng không thấy booking nào khi phòng không tồn tại | Chưa | Phòng không tồn tại đã kiểm ở TS002, TS039 |
| TS060 | Xem booking của phòng thất bại khi không gửi token | Có | |
| TS061 | Xem booking của phòng thất bại khi token không hợp lệ | Chưa | TS060 đã kiểm trường hợp không gửi token |

## Integration test (5/11)

| Mã | Test Scenario | Tự động hóa | Lý do chưa làm |
|---|---|---|---|
| TS097 | Tạo booking thành công khi đặt phòng vừa tra cứu vào những ngày còn trống | Có | |
| TS068 | Xem booking thành công khi dùng mã booking vừa nhận được | Có | |
| TS069 | Xem booking của phòng thành công khi phòng vừa có người đặt | Có | |
| TS070 | Tra cứu lịch phòng thành công khi phòng vừa có người đặt | Có | |
| TS071 | Tra cứu danh sách phòng đã được đặt thấy phòng vừa đặt khi khách vừa đặt phòng thành công | Có | |
| TS076 | Tạo booking chỉ thành công cho một khách khi hai khách cùng đặt một phòng cùng lúc | Chưa | Kết quả phụ thuộc request nào tới trước, khó ổn định khi chạy lại |
| TS073 | Tạo booking thất bại và lịch phòng giữ nguyên khi thông tin khách không hợp lệ | Chưa | Các scenario tạo booking thất bại đã kiểm lịch phòng giữ nguyên |
| TS074 | Tạo booking thất bại và lịch phòng giữ nguyên khi ngày nhận, ngày trả không hợp lệ | Chưa | Các scenario tạo booking thất bại đã kiểm lịch phòng giữ nguyên |
| TS075 | Tạo booking thất bại và lịch phòng giữ nguyên khi phòng bị trùng lịch | Chưa | Các scenario tạo booking thất bại đã kiểm lịch phòng giữ nguyên |
| TS072 | Tạo booking thất bại khi phòng vừa được khách khác đặt trong những ngày đó | Chưa | Các scenario tạo booking thất bại đã kiểm lịch phòng giữ nguyên |
| TS098 | Tạo booking thất bại và không lưu booking nào khi phòng không tồn tại | Chưa | Các scenario tạo booking thất bại đã kiểm lịch phòng giữ nguyên |
