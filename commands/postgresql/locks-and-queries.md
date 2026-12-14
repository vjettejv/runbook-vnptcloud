# PostgreSQL Locks & Long-Running Queries

## Thống kê kết nối theo `state` và `wait_event_type`

```sql
SELECT state, wait_event_type, count(*)
FROM pg_stat_activity
GROUP BY 1, 2;
```

`[ĐỌC]` Giúp phát hiện nhanh tình trạng nghẽn `Lock` (khi cột `wait_event_type = 'Lock'` có số lượng cao bất thường) so với chờ `Client` hoặc `IO`.

## Tìm các query đang chạy lâu

```sql
SELECT pid, usename, application_name, state, now() - query_start AS duration, left(query, 120) AS query
FROM pg_stat_activity
WHERE state != 'idle'
ORDER BY duration DESC
LIMIT 20;
```

`[ĐỌC]` Phát hiện các query chạy bất thường (tính theo `duration`) đang chiếm CPU, I/O hoặc giữ lock.

## Tìm session đang bị block và session đang giữ lock

```sql
SELECT
  blocked.pid AS blocked_pid,
  blocked.query AS blocked_query,
  blocking.pid AS blocking_pid,
  blocking.query AS blocking_query
FROM pg_stat_activity blocked
JOIN pg_stat_activity blocking ON blocking.pid = ANY(pg_blocking_pids(blocked.pid));
```

`[ĐỌC]` Xác định chính xác `blocking_pid` đang chặn các truy vấn khác để xử lý đúng gốc rễ.

## Hủy query hoặc ngắt session an toàn

```sql
SELECT pg_cancel_backend(<pid>);
SELECT pg_terminate_backend(<pid>);
```

`[THAY ĐỔI]` Ưu tiên `pg_cancel_backend` (gửi tín hiệu hủy query hiện tại mà vẫn giữ kết nối). Chỉ dùng `pg_terminate_backend` khi `pg_cancel_backend` không có tác dụng; transaction chưa commit sẽ bị rollback.
