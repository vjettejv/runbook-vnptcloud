# MySQL Status & Connections

## Kiểm tra các kết nối và query đang chạy

```sql
SHOW FULL PROCESSLIST;
```

`[ĐỌC]` Liệt kê các session đang mở, trạng thái (`State`), thời gian chạy (`Time`) và câu lệnh SQL (`Info`). Hữu ích để phát hiện query chạy chậm hoặc bị lock (`Waiting for table metadata lock`, `Locked`).

## Kiểm tra giới hạn và số lượng kết nối

```sql
SHOW VARIABLES LIKE 'max_connections';
SHOW GLOBAL STATUS LIKE 'Threads_connected';
SHOW GLOBAL STATUS LIKE 'Threads_running';
```

`[ĐỌC]` So sánh `Threads_connected` với `max_connections` để phát hiện nguy cơ lỗi `Too many connections`. `Threads_running` cao bất thường cho thấy DB đang quá tải CPU/lock.

## Kiểm tra trạng thái InnoDB (Deadlock & Lock Wait)

```sql
SHOW ENGINE INNODB STATUS\G
```

`[ĐỌC]` Xem mục `LATEST DETECTED DEADLOCK` và `TRANSACTIONS` để tìm deadlock hoặc transaction giữ lock lâu.

## Ngắt một session gây nghẽn

```sql
KILL <process_id>;
```

`[THAY ĐỔI]` Chỉ chạy khi đã xác định đúng `<process_id>` từ `SHOW FULL PROCESSLIST` gây lock/nghẽn hệ thống. Transaction chưa commit của session bị `KILL` sẽ rollback; xác nhận lại bằng `SHOW FULL PROCESSLIST`.
