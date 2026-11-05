# Logs

## Journal của lần khởi động hiện tại

```bash
journalctl -b
journalctl -b -p warning
journalctl -b -p err
```

Đọc toàn bộ log, cảnh báo trở lên hoặc lỗi trở lên trong lần boot hiện tại. Các mức phổ biến: `debug`, `info`, `notice`, `warning`, `err`, `crit`.

## Log của service

```bash
journalctl -u <service>
journalctl -u <service> -b
journalctl -u <service> --since '1 hour ago'
```

Thay `<service>` bằng tên unit, ví dụ `nginx.service`. Có thể kết hợp `-f` để theo dõi log mới:

```bash
journalctl -u <service> -f
```

Nhấn `Ctrl+C` để dừng theo dõi.

## Theo thời gian và boot

```bash
journalctl --since '1 hour ago' --until 'now'
journalctl --list-boots
journalctl -b -1
```

Lọc log trong một khoảng thời gian, liệt kê các lần boot đã lưu hoặc xem log của lần boot trước.

## Log dạng file

```bash
sudo tail -n 100 /var/log/syslog
sudo tail -f /var/log/auth.log
```

Một số distro dùng `/var/log/messages` thay cho `/var/log/syslog`, hoặc `/var/log/secure` thay cho `/var/log/auth.log`. Dùng `less <file>` để đọc log mà không nạp toàn bộ file ra terminal.

## Dung lượng journal

```bash
journalctl --disk-usage
```

Chỉ xem dung lượng đang dùng. Lệnh dọn journal có thể xóa log phục vụ điều tra, vì vậy hãy kiểm tra chính sách lưu trữ và được cho phép trước khi chạy lệnh vacuum.
