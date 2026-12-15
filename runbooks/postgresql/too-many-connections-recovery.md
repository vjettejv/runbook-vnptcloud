# Khôi phục PostgreSQL khi đầy kết nối (`idle in transaction`)

| Thông tin | Nội dung |
|---|---|
| **Dịch vụ / thành phần** | PostgreSQL |
| **Môi trường áp dụng** | Prod / Staging |
| **Mức rủi ro** | Trung bình |
| **Cần phê duyệt** | chưa cập nhật |
| **Cập nhật lần cuối** | 2026-12-11 |

## 1. Điều kiện kích hoạt

- Nhận cảnh báo `PostgresTooManyConnections` (>90% `max_connections`) hoặc ứng dụng báo `FATAL: sorry, too many clients already`.
- Đã xác định qua [too-many-connections.md](../../troubleshooting/postgresql/too-many-connections.md) rằng nguyên nhân do nhiều session kẹt ở trạng thái `idle in transaction`.

## 2. Phạm vi và điều kiện áp dụng

- **Áp dụng cho:** PostgreSQL trên Prod/Staging khi phần lớn kết nối bị chiếm bởi `idle in transaction` từ một ứng dụng cụ thể.
- **Không áp dụng khi:** Kết nối đầy do query `active` chạy chậm hoặc lock toàn bảng (cần xử lý query/lock thay vì chỉ ngắt `idle in transaction`).
- **Yêu cầu trước khi bắt đầu:** Quyền superuser hoặc `pg_signal_backend` trên PostgreSQL; quyền `kubectl rollout undo` nếu cần rollback ứng dụng.
- **Tác động dự kiến:** Các transaction chưa commit của session bị terminate sẽ bị rollback; ứng dụng có connection pool sẽ tự mở lại kết nối mới.

## 3. Các bước kiểm tra trước xử lý

Chỉ dùng lệnh chỉ đọc. Lưu bằng chứng trước khi thay đổi bất cứ thứ gì.

1. Thống kê kết nối theo trạng thái: `SELECT count(*), state FROM pg_stat_activity GROUP BY state;` — Kỳ vọng: `idle in transaction` chiếm đa số.
2. Xác định `application_name` và thời gian treo: `SELECT pid, usename, application_name, now() - xact_start AS duration FROM pg_stat_activity WHERE state = 'idle in transaction' ORDER BY duration DESC LIMIT 20;` — Kỳ vọng: Xác định đúng `application_name` cần ngắt.
3. Kiểm tra bản deploy gần nhất của ứng dụng liên quan — Kỳ vọng: Xác nhận có bản release mới trùng thời điểm phát sinh sự cố nếu cần rollback.

Nếu kết quả không khớp kỳ vọng, dừng lại và xem mục 5.

## 4. Các bước thực hiện và kết quả mong đợi

| # | Thao tác | Kết quả mong đợi | Rủi ro / lưu ý |
|---|---|---|---|
| 1 | `[THAY ĐỔI]` Chạy `SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE state = 'idle in transaction' AND now() - xact_start > interval '10 minutes' AND application_name = '<application_name>';` | Giải phóng các session treo, tổng connections giảm xuống dưới ngưỡng an toàn (<70%) | Transaction chưa commit của các session bị ngắt sẽ rollback; luôn lọc đúng `state`, thời gian và `application_name` |
| 2 | `[THAY ĐỔI]` Nếu sự cố phát sinh ngay sau đợt deploy mới và được App Owner xác nhận, chạy `kubectl rollout undo deploy/<deployment-name> -n <namespace>` | Ứng dụng quay về phiên bản ổn định trước đó, không còn sinh thêm `idle in transaction` | Đảm bảo phiên bản trước không có thay đổi DB schema không tương thích ngược |

Thực hiện tuần tự, xác nhận kết quả của từng bước trước khi sang bước tiếp theo.

## 5. Điều kiện dừng và escalation

- **Dừng thao tác khi:** Phần lớn connection đang `active`; hoặc sau bước 1 số lượng `idle in transaction` tăng vọt lại ngay lập tức.
- **Chuyển cấp tới:** DBA / App Owner khi cần điều tra lock, query chậm hoặc quyết định rollback/scale.
- **Thông tin cần cung cấp khi escalate:** Output `pg_stat_activity`, `application_name` liên quan, số lượng session đã terminate và mốc thời gian.

## 6. Rollback hoặc phương án dự phòng

- `pg_terminate_backend` không thể hoàn tác trực tiếp (ứng dụng tự mở kết nối mới qua connection pool).
- Nếu không thể rollback ứng dụng ngay, có thể cân nhắc cấu hình `idle_in_transaction_session_timeout` để PostgreSQL tự động ngắt các transaction treo.

## 7. Kiểm tra sau xử lý

1. Chạy `SELECT count(*), state FROM pg_stat_activity GROUP BY state;` — Kỳ vọng: Tổng connections ổn định dưới ngưỡng cảnh báo.
2. Kiểm tra log ứng dụng — Kỳ vọng: Không còn lỗi `FATAL: sorry, too many clients already`.
3. Theo dõi dashboard PostgreSQL và ứng dụng thêm 15 phút — Kỳ vọng: Kết nối và error rate ổn định.

## 8. Liên quan

- **Troubleshooting:** [too-many-connections.md](../../troubleshooting/postgresql/too-many-connections.md)
- **Incident đã áp dụng:** [INC-2026-007](../../incidents/2026/INC-2026-007.md) | [INC-2026-013](../../incidents/2026/INC-2026-013.md)
- **Commands:** [connections.md](../../commands/postgresql/connections.md)
