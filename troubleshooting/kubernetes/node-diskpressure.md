# Node DiskPressure trên Kubernetes

| Thông tin | Nội dung |
|---|---|
| **Dịch vụ / thành phần** | Kubernetes Worker Node (`kubelet`, `containerd`, `/var/log/pods`) |
| **Cập nhật lần cuối** | 2026-12-11 |

## 1. Issue / Symptom

- Cảnh báo `KubeletDiskPressure` kích hoạt từ hệ thống giám sát.
- `kubectl describe node <node>` hiển thị condition `DiskPressure=True` với thông báo `The node was low on resource: ephemeral-storage`.
- Các Pod trên node bị chuyển sang trạng thái `Failed` (`Reason: Evicted`).

## 2. Impact

- Workload chạy trên node bị evict và reschedule sang node khác, có thể gây tăng tỷ lệ lỗi `5xx` hoặc gián đoạn tạm thời dịch vụ.

## 3. Environment

- **Hệ thống/cluster:** Kubernetes cluster (Prod/Staging)
- **Namespace/region/network:** Tất cả namespace có Pod chạy trên node bị `DiskPressure`
- **Phiên bản/cấu hình:** Worker node sử dụng `containerd` với thư mục dữ liệu `/var/lib/containerd` và `/var/log/pods`

<Không ghi secret, token, mật khẩu, private key hoặc dữ liệu khách hàng nhạy cảm.>

## 4. Investigation

Ưu tiên lệnh chỉ đọc. Đánh dấu `[ĐỌC]` hoặc `[THAY ĐỔI]` cho từng bước. Link sang `commands/` khi có.

| # | Bước kiểm tra | Kết quả bình thường | Kết quả bất thường và hướng tiếp theo |
|---|---|---|---|
| 1 | `[ĐỌC]` `kubectl describe node <node>` | `DiskPressure=False` | `DiskPressure=True` (`ephemeral-storage` thấp) → SSH vào node kiểm tra ổ đĩa |
| 2 | `[ĐỌC]` `df -h /` hoặc `df -h /var/lib/containerd` (xem [disk.md](../../commands/linux/disk.md)) | Dung lượng sử dụng < 80% | Dung lượng > 85–95% → kiểm tra thư mục chiếm dung lượng lớn |
| 3 | `[ĐỌC]` `du -sh /var/log/* /var/lib/containerd/* 2>/dev/null \| sort -hr \| head -n 5` | Không có thư mục nào phình to bất thường | `overlayfs` hoặc `/var/log/pods` chiếm hàng chục GB → kiểm tra image rác hoặc pod bật log `DEBUG` |
| 4 | `[ĐỌC]` `kubectl get pods -A --field-selector spec.nodeName=<node> \| grep Evicted` | Không có Pod `Evicted` | Có Pod `Evicted` → tiến hành xử lý `DiskPressure` rồi dọn Pod `Evicted` sau khi hồi phục |

## 5. Root Cause

**Đã xác nhận:** Dung lượng phân vùng chứa `/var/lib/containerd` hoặc `/var/log/pods` chạm ngưỡng eviction của kubelet (ví dụ do ứng dụng bật log `DEBUG` ghi quá nhiều ra stdout/stderr hoặc tích tụ container image cũ).

**Giả thuyết / Dấu hiệu:** Có thể do thay đổi cấu hình log mức `DEBUG` hoặc thiếu giới hạn rotation log ở cấp container runtime.

## 6. Resolution

- Cô lập node tạm thời (`[THAY ĐỔI]` `kubectl cordon <node>`), khởi động lại workload đang phình log (`[THAY ĐỔI]` `kubectl rollout restart deploy/<name> -n <ns>`) nếu có đủ replica, và dọn image thừa (`[THAY ĐỔI]` `crictl rmi --prune`). Chi tiết xem tại [node-diskpressure-recovery.md](../../runbooks/k8s/node-diskpressure-recovery.md) và [node-disk-pressure.md](../../commands/k8s/node-disk-pressure.md).

## 7. Verification

- `kubectl describe node <node>` trả về `DiskPressure=False`.
- `df -h /var/lib/containerd` giảm xuống dưới ngưỡng an toàn (< 75%).
- Tỷ lệ lỗi dịch vụ trở về bình thường.

## 8. Prevention

- Bổ sung cảnh báo sớm khi dung lượng `/var/lib/containerd` đạt 80%.
- Đảm bảo không bật log `DEBUG` trên môi trường Prod và cấu hình `containerd`/kubelet log rotation giới hạn dung lượng file log mỗi container.

## 9. Escalation

- Dừng thao tác và chuyển cấp cho Team Infra / App Owner nếu workload chỉ có 1 replica không thể restart, hoặc sau khi dọn image và log mà dung lượng đĩa vẫn > 85%.

## 10. Liên quan

- **Incident:** [INC-2026-005](../../incidents/2026/INC-2026-005.md) | [INC-2026-010](../../incidents/2026/INC-2026-010.md)
- **Runbook:** [node-diskpressure-recovery.md](../../runbooks/k8s/node-diskpressure-recovery.md)
- **Commands:** [node-disk-pressure.md](../../commands/k8s/node-disk-pressure.md)
