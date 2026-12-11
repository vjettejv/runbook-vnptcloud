# Redis Status, Clients & Slowlog

## Kiểm tra kết nối và sức khỏe tổng quan

```bash
redis-cli PING
redis-cli INFO clients
redis-cli INFO stats
```

`[ĐỌC]` `PING` trả về `PONG` khi Redis phản hồi bình thường. `INFO clients` xem `connected_clients` và `blocked_clients`; `INFO stats` xem `instantaneous_ops_per_sec` và `evicted_keys`.

## Kiểm tra các lệnh chạy chậm (`SLOWLOG`)

```bash
redis-cli SLOWLOG GET 20
```

`[ĐỌC]` Liệt kê 20 lệnh chậm nhất gần đây (thời gian thực thi tính bằng microsecond) để tìm lệnh gây nghẽn single-thread của Redis (như `KEYS *`, `HGETALL` key lớn).

## Liệt kê danh sách Client đang kết nối

```bash
redis-cli CLIENT LIST
```

`[ĐỌC]` Kiểm tra IP nguồn, `idle` time và lệnh gần nhất (`cmd`) của từng client khi số kết nối tăng đột biến. Tránh chạy `MONITOR` trực tiếp trên Prod vì làm giảm thông lượng Redis đáng kể.
