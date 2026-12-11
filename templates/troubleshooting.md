# <Tên lỗi hoặc triệu chứng>

| Thông tin | Nội dung |
|---|---|
| **Dịch vụ / thành phần** | <Dịch vụ hoặc thành phần liên quan> |
| **Cập nhật lần cuối** | <YYYY-MM-DD> |

## 1. Issue / Symptom

<Mô tả triệu chứng, trạng thái và thông báo lỗi. Viết ở dạng tổng quát để nhận diện được ở các lần sau.>

## 2. Impact

<Dịch vụ, thành phần hoặc người dùng bị ảnh hưởng; phạm vi và mức độ nếu biết.>

## 3. Environment

- **Hệ thống/cluster:** <Tên hoặc loại môi trường>
- **Namespace/region/network:** <Phạm vi liên quan, nếu có>
- **Phiên bản/cấu hình:** <Thông tin cần thiết để tái hiện hoặc chẩn đoán>

<Không ghi secret, token, mật khẩu, private key hoặc dữ liệu khách hàng nhạy cảm.>

## 4. Investigation

Ưu tiên lệnh chỉ đọc. Đánh dấu `[ĐỌC]` hoặc `[THAY ĐỔI]` cho từng bước. Link sang `commands/` khi có.

| # | Bước kiểm tra | Kết quả bình thường | Kết quả bất thường và hướng tiếp theo |
|---|---|---|---|
| 1 | <`[ĐỌC]` Lệnh hoặc thao tác, kèm bằng chứng cần thu thập> | <Kỳ vọng> | <Dấu hiệu và bước kế tiếp / nguyên nhân khả dĩ> |
| 2 | <...> | <...> | <...> |

## 5. Root Cause

**Đã xác nhận:** <Nguyên nhân gốc đã có bằng chứng, hoặc chưa xác định.>

**Giả thuyết / Dấu hiệu:** <Các hướng cần kiểm tra thêm, hoặc không có.>

## 6. Resolution

<Các bước khắc phục theo từng nguyên nhân, điều kiện áp dụng và lưu ý rủi ro. Với bước `[THAY ĐỔI]`, nêu tác động và cách xác nhận. Nếu chưa xử lý xong, ghi trạng thái và bước tiếp theo.>

## 7. Verification

<Các bước và kết quả xác nhận dịch vụ hoạt động bình thường.>

## 8. Prevention

<Biện pháp phòng ngừa, monitoring hoặc alert; ghi rõ đề xuất hay đã triển khai.>

## 9. Escalation

<Điều kiện dừng thao tác và khi nào cần chuyển cấp; chuyển cho nhóm/vai trò nào.>

## 10. Liên quan

- **Incident:** <Link tương đối hoặc không có>
- **Runbook:** <Link tương đối hoặc không có>
- **Commands:** <Link tương đối hoặc không có>