# Nghẽn Lock trên PostgreSQL (`wait_event_type = Lock`)

| Thông tin | Nội dung |
|---|---|
| **Dịch vụ / thành phần** | PostgreSQL (`pg_stat_activity`, Locks) |
| **Cập nhật lần cuối** | 2026-12-11 |

## 1. Issue / Symptom

- Cảnh báo số lượng kết nối hoạt động tăng cao (ví dụ `HighDBConnectionUsage` > 90%).
- `pg_stat_activity` ghi nhận nhiều session đang ở trạng thái `state = 'active'` với `wait_event_type = 'Lock'`.
- Các API đọc/ghi vào bảng bị lock có dấu hiệu chậm hoặc timeout.

## 2. Impact

- Hàng loạt truy vấn bị xếp hàng chờ lock, làm cạn kiệt connection pool của ứng dụng và gián đoạn luồng giao dịch liên quan.

## 3. Environment

- **Hệ thống/cluster:** PostgreSQL (Prod / Staging)
- **Namespace/region/network:** Database server phục vụ các dịch vụ OLTP / Batch
- **Phiên bản/cấu hình:** Theo dõi qua `pg_stat_activity`

<Không ghi secret, token, mật khẩu, private key hoặc dữ liệu khách hàng nhạy cảm.>

## 4. Investigation

Ưu tiên lệnh chỉ đọc. Đánh dấu `[ĐỌC]` hoặc `[THAY ĐỔI]` cho từng bước. Link sang `commands/` khi có.

| # | Bước kiểm tra | Kết quả bình thường | Kết quả bất thường và hướng tiếp theo |
|---|---|---|---|
| 1 | `[ĐỌC]` `SELECT state, wait_event_type, count(*) FROM pg_stat_activity GROUP BY 1, 2;` (xem [locks-and-queries.md](../../commands/postgresql/locks-and-queries.md)) | Số lượng `active \| Lock` bằng `0` hoặc rất thấp | Số lượng `active \| Lock` tăng đột biến → kiểm tra các query chạy lâu và cây blocking lock |
| 2 | `[ĐỌC]` Liệt kê query chạy lâu và `pg_blocking_pids` (xem [locks-and-queries.md](../../commands/postgresql/locks-and-queries.md)) | Không có query giữ lock kéo dài | Tìm thấy `blocking_pid` (thường là `UPDATE`/`ALTER`/`DELETE` lớn) → đối chiếu tác động trước khi hủy/ngắt |

## 5. Root Cause

**Đã xác nhận:** Một truy vấn ghi (`UPDATE`/`DELETE`/`DDL`) chạy kéo dài hoặc giữ lock mức bảng/dòng, khiến các truy vấn khác phải chờ (`wait_event_type = Lock`).

**Giả thuyết / Dấu hiệu:** Thường xuất phát từ batch job cập nhật lượng lớn dữ liệu không chia nhỏ transaction, hoặc thiếu index khiến câu lệnh quét toàn bảng lâu.

## 6. Resolution

- `[THAY ĐỔI]` Sau khi xác nhận đúng PID giữ lock và đánh giá tác động rollback, ưu tiên thử `SELECT pg_cancel_backend(<pid>);`; nếu không giải phóng được, chạy `SELECT pg_terminate_backend(<pid>);` (xem [locks-and-queries.md](../../commands/postgresql/locks-and-queries.md)).

## 7. Verification

- Chạy lại `SELECT state, wait_event_type, count(*) FROM pg_stat_activity GROUP BY 1, 2;` xác nhận `active | Lock` về `0` và tổng active connections giảm về mức bình thường.
- Alert cảnh báo chuyển `RESOLVED`, API ứng dụng hoạt động bình thường.

## 8. Prevention

- Tối ưu index cho các truy vấn `UPDATE`/`DELETE` của job batch; chia nhỏ lô xử lý (chunking) và cấu hình `lock_timeout` phù hợp.

## 9. Escalation

- Dừng thao tác và chuyển cấp cho DBA / App Owner nếu PID giữ lock là tiến trình migrate schema quan trọng không thể rollback, hoặc sau khi terminate nhưng lock mới tiếp tục phát sinh ngay lập tức.

## 10. Liên quan

- **Incident:** [INC-2026-009](../../incidents/2026/INC-2026-009.md)
- **Runbook:** chưa có
- **Commands:** [locks-and-queries.md](../../commands/postgresql/locks-and-queries.md)
