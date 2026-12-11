# MySQL Replication

## Kiểm tra trạng thái đồng bộ trên Replica

```sql
SHOW REPLICA STATUS\G
-- Với MySQL < 8.0.22:
SHOW SLAVE STATUS\G
```

`[ĐỌC]` Kiểm tra hai cờ `Replica_IO_Running: Yes` và `Replica_SQL_Running: Yes` (hoặc `Slave_IO_Running`/`Slave_SQL_Running`), đồng thời theo dõi `Seconds_Behind_Source` (`Seconds_Behind_Master`). Nếu có lỗi, đọc mục `Last_IO_Error` hoặc `Last_SQL_Error`.
