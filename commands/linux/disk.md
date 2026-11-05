# Disk

## Dung lượng filesystem

```bash
df -hT
```

Hiển thị dung lượng, mức sử dụng và loại filesystem. Dùng `df -ih` để kiểm tra inode khi còn dung lượng nhưng không tạo được file.

## Tìm thư mục chiếm nhiều dung lượng

```bash
du -xhd1 /var 2>/dev/null | sort -h
```

Liệt kê dung lượng từng thư mục con tối đa một cấp trong `/var`; thay đường dẫn `/var` bằng thư mục cần kiểm tra. `-x` không đi sang filesystem khác.

```bash
du -sh /var/log/*
```

Ước lượng dung lượng các mục bên trong `/var/log`.

## Thiết bị và mount

```bash
lsblk -f
findmnt
```

`lsblk -f` xem thiết bị block, filesystem và mount point; `findmnt` xem cây mount hiện tại.

## File đã bị xóa nhưng vẫn chiếm dung lượng

```bash
sudo lsof +L1
```

Tìm file đã bị xóa khỏi thư mục nhưng còn được tiến trình mở. Xác định đúng tiến trình/dịch vụ trước khi cân nhắc restart; không xóa file hệ thống để giải phóng dung lượng một cách tùy tiện.

## Kiểm tra thư mục lớn

```bash
find /var -type f -size +500M -printf '%s %p\n' 2>/dev/null | sort -n
```

Tìm file lớn hơn 500 MB dưới `/var`, sắp theo kích thước byte. Đây là lệnh đọc thông tin, không xóa file.
