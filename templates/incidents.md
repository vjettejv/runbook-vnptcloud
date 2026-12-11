# <Tên sự cố ngắn gọn>

| Thông tin | Nội dung |
|---|---|
| **Incident ID** | <INC-YYYY-NNN> |
| **Severity** | <P0 / P1 / P2 / P3> |
| **Status** | <Investigating / Mitigated / Resolved / Closed> |
| **Môi trường** | <Prod / Staging / UAT> |
| **Ngày và thời gian xảy ra** | <YYYY-MM-DD HH:MM timezone hoặc chưa cập nhật> |
| **Thời gian phát hiện** | <YYYY-MM-DD HH:MM timezone hoặc chưa cập nhật> |
| **Thời gian khôi phục** | <YYYY-MM-DD HH:MM timezone hoặc chưa cập nhật> |
| **Nguồn phát hiện** | <Alert / Monitoring / Khách hàng / Nội bộ> |
| **Dịch vụ / thành phần ảnh hưởng** | <Dịch vụ và thành phần> |
| **Responsible Person** | <Tên hiển thị hoặc username nội bộ; không ghi thông tin cá nhân khác> |

## 1. Issue / Symptom

<Mô tả ngắn triệu chứng, trạng thái và thông báo lỗi quan trọng.>

## 2. Impact

<Dịch vụ, người dùng hoặc quy trình nào bị ảnh hưởng; phạm vi và mức độ nếu biết.>

## 3. Environment

<Cluster, region, namespace, phiên bản hoặc cấu hình liên quan. Không ghi secret hay dữ liệu khách hàng nhạy cảm.>

## 4. Timeline — Điều tra và xử lý

Giờ ghi cùng múi giờ với bảng metadata. Nếu sự cố kéo dài qua ngày, ghi kèm ngày (`MM-DD HH:MM`).

| Thời gian | Sự kiện / thao tác | Kết quả |
|---|---|---|
| <HH:MM> | <Điều tra hoặc xử lý> | <Kết quả> |

## 5. Root Cause

**Đã xác nhận:** <Nguyên nhân gốc kèm bằng chứng, hoặc chưa xác định.>

**Giả thuyết / Chưa biết:** <Các giả thuyết chưa kiểm chứng và phần còn thiếu, hoặc không có.>

## 6. Resolution and Recovery

<Thao tác khắc phục theo thứ tự thực hiện, người/đội thực hiện.>

**Kiểm chứng sau xử lý:** <Cách kiểm tra và kết quả xác nhận dịch vụ hoạt động bình thường, hoặc chưa kiểm chứng.>

## 7. Follow-up

- **Troubleshooting / Runbook:** <Link hoặc chưa có>
- **Ticket:** <Link hoặc không có>
- **Evidence:** <Link an toàn hoặc không có>
- **Incident liên quan:** <Link các sự cố tương tự đã xảy ra hoặc không có>
- **Postmortem:** <Link hoặc chưa có; nên cân nhắc với P0/P1>
- **Prevention / action items:** <Hành động, người phụ trách, trạng thái (đề xuất / đã triển khai)>

> **Quy ước**
> - `Status` chuyển sang `Closed` chỉ khi sự cố đã khôi phục, các action item quan trọng đã được giao hoặc hoàn tất và người phụ trách xác nhận.
> - Thiếu thông tin thì ghi `chưa cập nhật` / `chưa xác định`, không để trống và không suy đoán.
> - Không đưa mật khẩu, token, private key hoặc dữ liệu khách hàng nhạy cảm vào repository.