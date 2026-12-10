# CPU

## Tải CPU và thời gian hoạt động

```bash
uptime
```

Hiển thị thời gian máy đã chạy và load average trong 1, 5, 15 phút. Load average không phải phần trăm CPU; cần so sánh với số CPU logic.

```bash
nproc
lscpu
```

`nproc` in số CPU logic mà tiến trình hiện tại sử dụng được; `lscpu` hiển thị chi tiết kiến trúc và CPU.

## Theo dõi CPU theo thời gian thực

```bash
top
```

Nhấn `P` để sắp xếp theo CPU, `1` để hiện từng CPU, `q` để thoát. Nếu đã cài `htop`, có thể dùng giao diện dễ đọc hơn:

```bash
htop
```

## Tìm tiến trình dùng CPU cao

```bash
ps -eo pid,ppid,comm,%cpu,%mem --sort=-%cpu | head
```

Lệnh trên chỉ đọc thông tin và hiển thị các tiến trình có CPU cao nhất.

## Thống kê CPU theo chu kỳ

```bash
vmstat 1 5
```

Lấy 5 mẫu, mỗi giây một lần. Ở phần `cpu`, `id` là thời gian idle; `wa` là thời gian chờ I/O.

```bash
mpstat -P ALL 1 5
```

Hiển thị CPU tổng thể hoặc từng CPU (cần gói `sysstat`).
