# `PostgresTooManyConnections` (`FATAL: sorry, too many clients already`)

| Thông tin | Nội dung |
|---|---|
| **Dịch vụ / thành phần** | PostgreSQL (`pg_stat_activity`, `max_connections`) |
| **Cập nhật lần cuối** | 2026-12-11 |

## 1. Issue / Symptom

- Cảnh báo `PostgresTooManyConnections` (>90% `max_connections`).
- Ứng dụng ghi nhận lỗi: `FATAL: sorry, too many clients already`.

## 2. Impact

- Ứng dụng không thể mở thêm kết nối mới tới PostgreSQL, dẫn đến lỗi giao dịch/API cho người dùng cuối.

## 3. Environment

- **Hệ thống/cluster:** PostgreSQL (Prod / Staging)
- **Namespace/region/network:** Database server và các ứng dụng kết nối qua connection pool / `DATABASE_URL`
- **Phiên bản/cấu hình:** Giới hạn `max_connections` (ví dụ `200`)

<Không ghi secret, token, mật khẩu, private key hoặc dữ liệu khách hàng nhạy cảm.>

## 4. Investigation

Ưu tiên lệnh chỉ đọc. Đánh dấu `[ĐỌC]` hoặc `[THAY ĐỔI]` cho từng bước. Link sang `commands/` khi có.

| # | Bước kiểm tra | Kết quả bình thường | Kết quả bất thường và hướng tiếp theo |
|---|---|---|---|
| 1 | `[ĐỌC]` `SELECT count(*), state FROM pg_stat_activity GROUP BY state;` (xem [connections.md](../../commands/postgresql/connections.md)) | Tổng kết nối thấp hơn nhiều so với `max_connections`; đa số là `idle` hoặc `active` | Số lượng `idle in transaction` tăng cao bất thường → kiểm tra ứng dụng giữ transaction lâu |
| 2 | `[ĐỌC]` `SELECT pid, usename, application_name, state, now() - xact_start AS duration FROM pg_stat_activity WHERE state = 'idle in transaction' ORDER BY duration DESC LIMIT 20;` | Không có session `idle in transaction` treo lâu | Toàn bộ tập trung ở một `application_name` (treo hàng chục phút) → đối chiếu với đợt deploy gần nhất của ứng dụng đó |

## 5. Root Cause

**Đã xác nhận:** Nhiều session bị kẹt ở trạng thái `idle in transaction` trong thời gian dài, chiếm hết hạn mức `max_connections` của PostgreSQL.

**Giả thuyết / Dấu hiệu:** Thường xảy ra khi bản release mới của ứng dụng gọi dịch vụ ngoài (external API) bên trong database transaction hoặc quên đóng/commit transaction.

## 6. Resolution

- `[THAY ĐỔI]` Ngắt các session `idle in transaction` bị treo quá lâu của ứng dụng gây lỗi bằng `pg_terminate_backend(pid)`, kết hợp `[THAY ĐỔI]` rollback bản deploy mới nếu sự cố xuất hiện ngay sau release. Chi tiết xem tại [too-many-connections-recovery.md](../../runbooks/postgresql/too-many-connections-recovery.md) và [connections.md](../../commands/postgresql/connections.md).

## 7. Verification

- Tổng số connection trên `pg_stat_activity` giảm xuống mức ổn định (<70% `max_connections`).
- Ứng dụng hết lỗi `FATAL: sorry, too many clients already`.

## 8. Prevention

- Tách việc gọi dịch vụ ngoài ra khỏi database transaction.
- Cấu hình `idle_in_transaction_session_timeout` trên PostgreSQL để tự động ngắt các transaction treo quá lâu.

## 9. Escalation

- Dừng thao tác và chuyển cấp cho DBA / App Owner nếu phần lớn connection đang ở trạng thái `active` (chạy query chậm/lock) chứ không phải `idle in transaction`, hoặc số lượng `idle in transaction` tăng vọt trở lại ngay sau khi terminate.

## 10. Liên quan

- **Incident:** [INC-2026-007](../../incidents/2026/INC-2026-007.md) | [INC-2026-013](../../incidents/2026/INC-2026-013.md)
- **Runbook:** [too-many-connections-recovery.md](../../runbooks/postgresql/too-many-connections-recovery.md)
- **Commands:** [connections.md](../../commands/postgresql/connections.md)
