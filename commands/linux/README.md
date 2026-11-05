# Linux commands

Tra cứu nhanh các lệnh Linux thường dùng khi kiểm tra và vận hành máy chủ.

## Theo chủ đề

- [CPU](./cpu.md) — tải CPU, thông tin bộ xử lý và tiến trình tiêu thụ CPU.
- [Memory](./memory.md) — RAM, swap và tiến trình sử dụng bộ nhớ.
- [Disk](./disk.md) — dung lượng filesystem, thư mục và thiết bị lưu trữ.
- [Process](./process.md) — tìm kiếm, theo dõi và quản lý tiến trình.
- [Network](./network.md) — interface, địa chỉ IP, route, DNS và kết nối.
- [systemd](./systemd.md) — trạng thái service và timer.
- [Logs](./logs.md) — journal và log hệ thống.

## Lệnh kiểm tra nhanh

```bash
uptime
free -h
df -hT
ps aux --sort=-%cpu | head
ip address
systemctl --failed
journalctl -p err -b
```

## Lưu ý

- Nên chạy các lệnh đọc thông tin trước khi thay đổi cấu hình hoặc khởi động lại dịch vụ.
- `sudo` chỉ dùng khi thật sự cần quyền quản trị; kiểm tra kỹ service, đường dẫn và tác động trước khi chạy.
- Tùy distro, một số công cụ như `htop`, `iostat`, `ss` hoặc `dig` có thể cần được cài đặt riêng.
