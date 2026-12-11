# <Tên runbook: hành động + đối tượng, ví dụ "Khôi phục Redis replica mất đồng bộ">

| Thông tin | Nội dung |
|---|---|
| **Dịch vụ / thành phần** | <Dịch vụ hoặc thành phần liên quan> |
| **Môi trường áp dụng** | <Prod / Staging / UAT> |
| **Mức rủi ro** | <Thấp / Trung bình / Cao> |
| **Cần phê duyệt** | <Có (ai/nhóm nào) / Không> |
| **Cập nhật lần cuối** | <YYYY-MM-DD> |

## 1. Điều kiện kích hoạt

<Triệu chứng, alert hoặc tình huống khiến phải dùng runbook này. Nêu tên alert/dấu hiệu cụ thể nếu có. Nếu chưa rõ nguyên nhân, dẫn sang trang troubleshooting để chẩn đoán trước.>

## 2. Phạm vi và điều kiện áp dụng

- **Áp dụng cho:** <Hệ thống, phiên bản, môi trường>
- **Không áp dụng khi:** <Trường hợp loại trừ>
- **Yêu cầu trước khi bắt đầu:** <Quyền truy cập, công cụ, phê duyệt, thời điểm cho phép thao tác>
- **Tác động dự kiến:** <Gián đoạn, mất dữ liệu, ảnh hưởng người dùng nếu có>

## 3. Các bước kiểm tra trước xử lý

Chỉ dùng lệnh chỉ đọc. Lưu bằng chứng trước khi thay đổi bất cứ thứ gì.

1. <Kiểm tra trạng thái hiện tại> — Kỳ vọng: <kết quả cho thấy đúng tình huống của runbook>
2. <Lưu cấu hình/trạng thái hiện tại để phục vụ rollback> — Kỳ vọng: <...>
3. <Xác nhận không thuộc trường hợp loại trừ> — Kỳ vọng: <...>

Nếu kết quả không khớp kỳ vọng, dừng lại và xem mục 5.

## 4. Các bước thực hiện và kết quả mong đợi

| # | Thao tác | Kết quả mong đợi | Rủi ro / lưu ý |
|---|---|---|---|
| 1 | <Lệnh hoặc thao tác; ghi rõ làm thay đổi hệ thống> | <Kết quả quan sát được nếu thành công> | <Tác động, điều kiện áp dụng> |
| 2 | <...> | <...> | <...> |

Thực hiện tuần tự, xác nhận kết quả của từng bước trước khi sang bước tiếp theo.

## 5. Điều kiện dừng và escalation

- **Dừng thao tác khi:** <Dấu hiệu bất thường, kết quả không như kỳ vọng, quá thời gian cho phép>
- **Chuyển cấp tới:** <Nhóm/vai trò> khi <điều kiện>
- **Thông tin cần cung cấp khi escalate:** <Bằng chứng, các bước đã chạy, thời điểm>

## 6. Rollback hoặc phương án dự phòng

<Cách hoàn tác từng bước thay đổi ở mục 4, điều kiện kích hoạt rollback, và phương án thay thế nếu không thể rollback. Nêu rõ bước nào không thể hoàn tác.>

## 7. Kiểm tra sau xử lý

1. <Kiểm tra thành phần đã hoạt động bình thường> — Kỳ vọng: <...>
2. <Kiểm tra dịch vụ end-to-end> — Kỳ vọng: <...>
3. <Kiểm tra toàn vẹn dữ liệu, nếu liên quan> — Kỳ vọng: <...>
4. <Theo dõi hệ thống trong khoảng thời gian nhất định> — Kỳ vọng: <...>

## 8. Liên quan

- **Troubleshooting:** <Link tương đối hoặc không có>
- **Incident đã áp dụng:** <Link tương đối hoặc không có>
- **Commands:** <Link tương đối hoặc không có>

> **Quy ước**
> - Chỉ ghi các bước đã được xác nhận là chạy đúng; không suy đoán bước còn thiếu.
> - Viết ở dạng tổng quát, không ghi tên pod/IP/khách hàng của một lần sự cố cụ thể.
> - Không đưa mật khẩu, token, private key hoặc dữ liệu khách hàng nhạy cảm vào repository.