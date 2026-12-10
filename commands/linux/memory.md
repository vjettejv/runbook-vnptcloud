# Memory

## RAM và swap tổng quan

```bash
free -h
```

Xem `available` để ước lượng bộ nhớ có thể cấp phát cho ứng dụng; Linux dùng RAM trống để cache nên cột `free` thấp không nhất thiết là thiếu RAM.

```bash
cat /proc/meminfo
```

Hiển thị thống kê bộ nhớ chi tiết từ kernel.

## Tiến trình dùng nhiều bộ nhớ

```bash
ps -eo pid,ppid,comm,%mem,rss --sort=-%mem | head
```

`RSS` là lượng RAM vật lý tiến trình đang sử dụng, đơn vị KB.

```bash
top
```

Nhấn `M` để sắp xếp theo mức sử dụng bộ nhớ.

## Swap và áp lực bộ nhớ

```bash
swapon --show
vmstat 1 5
```

`swapon --show` liệt kê swap đang hoạt động. Trong `vmstat`, theo dõi `si`/`so` (swap in/out); giá trị liên tục khác 0 có thể cho thấy hệ thống đang chịu áp lực bộ nhớ.

```bash
dmesg -T | grep -iE 'out of memory|oom|killed process'
```

Tìm thông báo OOM trong kernel log; quyền truy cập `dmesg` tùy cấu hình hệ thống.
