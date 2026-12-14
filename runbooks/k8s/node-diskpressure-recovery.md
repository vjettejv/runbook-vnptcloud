# Khôi phục Kubernetes Worker Node bị `DiskPressure`

| Thông tin | Nội dung |
|---|---|
| **Dịch vụ / thành phần** | Kubernetes Worker Node (`kubelet`, `containerd`) |
| **Môi trường áp dụng** | Prod / Staging |
| **Mức rủi ro** | Trung bình |
| **Cần phê duyệt** | chưa cập nhật |
| **Cập nhật lần cuối** | 2026-12-11 |

## 1. Điều kiện kích hoạt

- Nhận cảnh báo `KubeletDiskPressure` hoặc `kubectl describe node <node>` hiển thị `DiskPressure=True` (`The node was low on resource: ephemeral-storage`).
- Đã xác định nguyên nhân do đầy `/var/lib/containerd` hoặc `/var/log/pods` qua [node-diskpressure.md](../../troubleshooting/kubernetes/node-diskpressure.md).

## 2. Phạm vi và điều kiện áp dụng

- **Áp dụng cho:** Kubernetes Worker Node dùng `containerd`.
- **Không áp dụng khi:** Đầy đĩa do dữ liệu PersistentVolume hoặc tiến trình OS ngoài Kubernetes.
- **Yêu cầu trước khi bắt đầu:** Quyền `kubectl` (`cordon`, `uncordon`, `rollout restart`) và quyền SSH vào node.
- **Tác động dự kiến:** `cordon` không làm gián đoạn Pod đang chạy; `rollout restart` sẽ khởi động lại Pod của workload gây phình log.

## 3. Các bước kiểm tra trước xử lý

Chỉ dùng lệnh chỉ đọc. Lưu bằng chứng trước khi thay đổi bất cứ thứ gì.

1. Kiểm tra trạng thái node: `kubectl describe node <node>` — Kỳ vọng: `DiskPressure=True`.
2. Kiểm tra dung lượng đĩa và thư mục log trên node: `df -h /var/lib/containerd` và `du -sh /var/log/pods/* | sort -hr | head -n 10` — Kỳ vọng: Xác nhận phân vùng > 85% và tìm ra workload gây phình log.
3. Kiểm tra số replica của deployment liên quan: `kubectl get deploy <name> -n <ns>` — Kỳ vọng: Có >= 2 replica để restart an toàn (nếu chỉ có 1 replica, xem mục 5).

Nếu kết quả không khớp kỳ vọng, dừng lại và xem mục 5.

## 4. Các bước thực hiện và kết quả mong đợi

| # | Thao tác | Kết quả mong đợi | Rủi ro / lưu ý |
|---|---|---|---|
| 1 | `[THAY ĐỔI]` Chạy `kubectl cordon <node>` | Node chuyển sang `SchedulingDisabled` | Ngăn Pod mới schedule lên node; không ảnh hưởng Pod đang chạy |
| 2 | `[THAY ĐỔI]` Chạy `kubectl rollout restart deploy/<name> -n <ns>` (nếu workload đang phình log) | Pod mới khởi tạo trên node khác, giải phóng file log pod cũ | Đảm bảo deployment có đủ replica và health check ổn định |
| 3 | `[THAY ĐỔI]` Chạy `crictl rmi --prune` trên node | Xóa các image không còn container sử dụng, `df -h` giảm xuống mức an toàn | Không ảnh hưởng container đang chạy; Pod mới sau này sẽ phải pull lại image cũ nếu cần |
| 4 | `[THAY ĐỔI]` Chạy `kubectl uncordon <node>` | Node trở lại trạng thái `Ready` bình thường | Chỉ chạy khi `df -h` đã dưới ngưỡng an toàn và `DiskPressure=False` |
| 5 | `[THAY ĐỔI]` Xóa các Pod ở trạng thái `Evicted`: `kubectl delete pod <pod> -n <namespace>` | Dọn sạch Pod `Evicted` trên node | Chỉ xóa sau khi xác nhận controller đã tạo Pod thay thế hoặc Pod không còn cần giữ để debug |

Thực hiện tuần tự, xác nhận kết quả của từng bước trước khi sang bước tiếp theo.

## 5. Điều kiện dừng và escalation

- **Dừng thao tác khi:** Workload gây phình log chỉ có 1 replica và không được phép gián đoạn; hoặc sau bước 3 dung lượng đĩa vẫn > 85%.
- **Chuyển cấp tới:** Team Infra / App Owner khi cần mở rộng ổ đĩa hoặc xử lý ứng dụng.
- **Thông tin cần cung cấp khi escalate:** Output `kubectl describe node`, `df -h`, `du -sh /var/log/pods/*` và các bước đã chạy.

## 6. Rollback hoặc phương án dự phòng

- `cordon` được hoàn tác bằng `kubectl uncordon <node>`.
- `crictl rmi --prune` và xóa log cũ không thể hoàn tác trực tiếp (image sẽ tự pull lại khi cần).
- Nếu `uncordon` xong mà `DiskPressure` tái diễn, chạy lại `kubectl cordon <node>` và cân nhắc `kubectl drain <node> --ignore-daemonsets --delete-emptydir-data`.

## 7. Kiểm tra sau xử lý

1. Chạy `kubectl describe node <node>` — Kỳ vọng: `DiskPressure=False`.
2. Chạy `df -h /var/lib/containerd` — Kỳ vọng: Dung lượng < 75%.
3. Kiểm tra dashboard dịch vụ bị ảnh hưởng — Kỳ vọng: Error rate (`5xx`) trở về mức bình thường.

## 8. Liên quan

- **Troubleshooting:** [node-diskpressure.md](../../troubleshooting/kubernetes/node-diskpressure.md)
- **Incident đã áp dụng:** [INC-2026-005](../../incidents/2026/INC-2026-005.md) | [INC-2026-010](../../incidents/2026/INC-2026-010.md)
- **Commands:** [node-disk-pressure.md](../../commands/k8s/node-disk-pressure.md)
