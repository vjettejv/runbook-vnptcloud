# systemd

## Trạng thái service

```bash
systemctl status <service>
systemctl is-active <service>
systemctl is-enabled <service>
```

Thay `<service>` bằng tên unit, ví dụ `nginx.service`. Các lệnh trên lần lượt xem chi tiết, trạng thái đang chạy và trạng thái tự khởi động.

```bash
systemctl --failed
systemctl list-units --type=service
```

Liệt kê unit lỗi hoặc các service đang được systemd quản lý.

## Xem cấu hình unit

```bash
systemctl cat <service>
systemctl show <service> -p FragmentPath -p ExecStart
```

Xem nội dung unit và đường dẫn/câu lệnh khởi chạy đang áp dụng.

## Thao tác service

Các lệnh sau làm thay đổi trạng thái hệ thống; xác minh đúng unit và tác động trước khi chạy:

```bash
sudo systemctl start <service>
sudo systemctl stop <service>
sudo systemctl restart <service>
sudo systemctl reload <service>
```

`reload` yêu cầu service nạp lại cấu hình mà không khởi động lại nếu service hỗ trợ.

```bash
sudo systemctl enable <service>
sudo systemctl disable <service>
```

Bật hoặc tắt việc tự khởi động cùng hệ thống; không đồng nghĩa với start/stop service ngay lập tức.

## Timer

```bash
systemctl list-timers --all
systemctl status <timer>
```

Xem timer đã lên lịch và trạng thái một timer cụ thể.
