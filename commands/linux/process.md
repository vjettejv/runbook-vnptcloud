# Process

## Liệt kê và tìm tiến trình

```bash
ps aux
ps -ef
pgrep -a nginx
```

Hai lệnh `ps` liệt kê tiến trình theo các định dạng thông dụng; `pgrep -a` tìm tiến trình theo tên và in cả command line.

```bash
ps -eo pid,ppid,user,stat,%cpu,%mem,etime,cmd --sort=-%cpu | head
```

Hiển thị các tiến trình dùng CPU cao cùng PID, user, trạng thái và thời gian chạy.

## Theo dõi tiến trình

```bash
top
```

Hoặc theo dõi kết quả của một lệnh theo chu kỳ:

```bash
watch -n 2 'ps -eo pid,comm,%cpu,%mem --sort=-%cpu | head'
```

Nhấn `Ctrl+C` để thoát `watch`.

## Xem cây tiến trình và file đang mở

```bash
pstree -ap
lsof -p <PID>
```

Thay `<PID>` bằng số PID cần kiểm tra. `lsof` hiển thị file và socket mà tiến trình đang mở.

## Gửi tín hiệu kết thúc

```bash
kill -TERM <PID>
```

Chỉ gửi tín hiệu yêu cầu tiến trình kết thúc một cách bình thường. Xác minh đúng PID và chủ sở hữu trước khi chạy; ưu tiên `TERM`, chỉ cân nhắc `KILL` (`kill -KILL <PID>`) khi tiến trình không phản hồi và đã hiểu tác động. Không dùng `kill -9` hàng loạt hoặc với PID chưa xác minh.
