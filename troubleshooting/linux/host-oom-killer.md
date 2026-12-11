# `HostOutOfMemory` và tiến trình bị Linux OOM Killer chấm dứt

| Thông tin | Nội dung |
|---|---|
| **Dịch vụ / thành phần** | Linux Host (RAM, Swap, `systemd` services) |
| **Cập nhật lần cuối** | 2026-12-11 |

## 1. Issue / Symptom

- Cảnh báo `HostOutOfMemory` (`Memory available < 5%`).
- Máy chủ phản hồi SSH chậm, health check của dịch vụ bắt đầu fail.
- `systemctl status <service>` hiển thị `Result: oom-kill` hoặc exit status `137`.
- `dmesg -T` ghi nhận `Out of memory: Killed process <PID> (<name>)`.

## 2. Impact

- Tiến trình quan trọng bị kernel chấm dứt đột ngột, hoặc rơi vào vòng lặp auto-restart và tiếp tục bị kill, gây gián đoạn dịch vụ.

## 3. Environment

- **Hệ thống/cluster:** Máy chủ Linux (VM) chạy nhiều dịch vụ qua `systemd`
- **Namespace/region/network:** Prod / Staging
- **Phiên bản/cấu hình:** Host có giới hạn RAM/Swap chia sẻ giữa các tiến trình (ví dụ JVM `-Xmx`)

<Không ghi secret, token, mật khẩu, private key hoặc dữ liệu khách hàng nhạy cảm.>

## 4. Investigation

Ưu tiên lệnh chỉ đọc. Đánh dấu `[ĐỌC]` hoặc `[THAY ĐỔI]` cho từng bước. Link sang `commands/` khi có.

| # | Bước kiểm tra | Kết quả bình thường | Kết quả bất thường và hướng tiếp theo |
|---|---|---|---|
| 1 | `[ĐỌC]` `free -h` / `free -m` (xem [memory.md](../../commands/linux/memory.md)) | `available` > 20%, Swap không đầy | `available` gần 0, Swap đầy 100% → xác định tiến trình đang ngốn RAM |
| 2 | `[ĐỌC]` `top` (nhấn `M`) hoặc `ps -eo pid,ppid,comm,%mem,rss --sort=-%mem \| head` (xem [memory.md](../../commands/linux/memory.md)) | Không có tiến trình vượt mức dự kiến | Một tiến trình chiếm phần lớn RAM vật lý → kiểm tra log/job của tiến trình đó |
| 3 | `[ĐỌC]` `dmesg -T \| grep -iE 'out of memory\|oom\|killed process'` (xem [memory.md](../../commands/linux/memory.md)) | Không có log OOM Killer | Thấy `Out of memory: Killed process` → xác nhận tiến trình bị kill và thời điểm |

## 5. Root Cause

**Đã xác nhận:** Một tiến trình trên cùng host tiêu thụ RAM vượt quá phần còn lại của hệ thống, làm cạn kiệt RAM và Swap khiến Linux OOM Killer chấm dứt tiến trình khác (hoặc chính nó).

**Giả thuyết / Dấu hiệu:** Có thể do batch job load tập dữ liệu quá lớn vào RAM, memory leak sau đợt deploy mới, hoặc cấu hình `-Xmx` / giới hạn bộ nhớ cộng gộp vượt quá RAM vật lý của VM.

## 6. Resolution

- `[THAY ĐỔI]` Tạm dừng dịch vụ/job không ưu tiên đang ngốn RAM (`systemctl stop <service>`) để giải phóng bộ nhớ, sau đó `[THAY ĐỔI]` khởi động lại dịch vụ chính bị ảnh hưởng (`systemctl restart <main-service>`). Nếu do cron/batch job, tạm tắt lịch chạy cho đến khi xử lý xong nguyên nhân gốc.

## 7. Verification

- `free -m` cho thấy `available` RAM trở về mức an toàn.
- `systemctl status <main-service>` ở trạng thái `active (running)` và health check / error rate về 0.

## 8. Prevention

- Tách các dịch vụ nặng (batch/export) ra host riêng hoặc cấu hình `MemoryMax` trong `systemd` unit.
- Rà soát cấu hình `-Xmx` phù hợp với RAM vật lý của VM; dùng streaming/pagination cho job xử lý dữ liệu lớn.

## 9. Escalation

- Dừng thao tác và chuyển cấp cho Team Infra / App Owner nếu tiến trình ngốn RAM là dịch vụ lõi không được phép dừng trên Prod, hoặc sau khi dừng mà RAM vẫn không giải phóng.

## 10. Liên quan

- **Incident:** [INC-2026-006](../../incidents/2026/INC-2026-006.md)
- **Runbook:** chưa có (hiện mới có biện pháp xử lý tạm thời; cần chuẩn hóa nếu lặp lại)
- **Commands:** [memory.md](../../commands/linux/memory.md)
