# PostgreSQL Connections Commands

Các câu lệnh kiểm tra và xử lý khi PostgreSQL chạm ngưỡng `max_connections` hoặc có nhiều session `idle in transaction`.

## 1. Thống kê kết nối theo trạng thái (`pg_stat_activity`)

- **Mục đích sử dụng:** Xem phân bố số lượng kết nối theo từng trạng thái (`active`, `idle`, `idle in transaction`).
- **Câu lệnh và tham số:**
  ```sql
  SELECT count(*), state FROM pg_stat_activity GROUP BY state;
  ```
- **Ý nghĩa kết quả:**
  - *Bình thường:* Đa số là `idle` hoặc `active` với số lượng thấp hơn nhiều so với `max_connections`.
  - *Bất thường:* Số lượng `idle in transaction` tăng cao bất thường (ví dụ 158/200).
- **Ví dụ áp dụng thực tế:** Chạy ngay khi nhận alert `PostgresTooManyConnections` trên `pg-prod-01`.
- **Mức độ rủi ro và lưu ý:** **An toàn (Chỉ đọc)**.

---

## 2. Ngắt các session `idle in transaction` bị treo (`pg_terminate_backend`)

- **Mục đích sử dụng:** Giải phóng các kết nối bị ứng dụng giữ transaction quá lâu mà không commit/rollback.
- **Câu lệnh và tham số:**
  ```sql
  SELECT pg_terminate_backend(pid)
  FROM pg_stat_activity
  WHERE state = 'idle in transaction'
    AND now() - xact_start > interval '10 minutes'
    AND application_name = '<application_name>';
  ```
- **Ý nghĩa kết quả:** Trả về `t` (true) cho mỗi PID bị ngắt thành công.
- **Ví dụ áp dụng thực tế:** Ngắt `142` session của `payment-api` đang treo >10 phút trên `pg-prod-01`, giúp tổng connections giảm từ ~198 xuống `52`.
- **Mức độ rủi ro và lưu ý:** **Trung bình (Ngắt kết nối)** — Transaction chưa commit của các session bị ngắt sẽ bị rollback; luôn lọc theo `state = 'idle in transaction'`, ngưỡng thời gian và `application_name` cụ thể.
