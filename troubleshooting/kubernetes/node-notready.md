# Node NotReady

Node `NotReady` chưa thể được scheduler tin cậy để chạy workload. Điều tra condition và Events trước khi tác động tới node; xác nhận node, cluster và workload bị ảnh hưởng.

## 1. Xác định node và condition bất thường

```bash
kubectl get nodes -o wide
kubectl describe node <node>
kubectl get events -A --field-selector involvedObject.kind=Node,involvedObject.name=<node> --sort-by=.metadata.creationTimestamp
```

Trong `describe node`, xem `Conditions`, `Reason`, `Message`, `LastHeartbeatTime`, `Capacity/Allocatable`, taints và Events. Kiểm tra Pod trên node:

```bash
kubectl get pods -A -o wide --field-selector spec.nodeName=<node>
```

## 2. Kiểm tra nguyên nhân thường gặp

- **Kubelet không hoạt động hoặc mất kết nối API server:** kiểm tra kubelet, cấu hình/chứng chỉ và kết nối từ node tới control plane.
- **Container runtime lỗi:** kiểm tra trạng thái runtime như containerd/CRI-O và log dịch vụ.
- **DiskPressure/MemoryPressure/PIDPressure:** kiểm tra dung lượng filesystem, inode, RAM và PID trên node. Xem [Disk](../../commands/linux/disk.md) và [Memory](../../commands/linux/memory.md).
- **CNI hoặc network lỗi:** kiểm tra plugin CNI, interface, route, DNS và kết nối mạng cần thiết.
- **Node mới hoặc cấu hình thay đổi:** xác minh bootstrap, certificate, phiên bản và cấu hình kubelet/runtime có tương thích cluster không.

## 3. Kiểm tra trên node (quyền truy cập phù hợp)

Nếu có quyền truy cập node, dùng công cụ của distro để xem dịch vụ và log:

```bash
sudo systemctl status kubelet
sudo journalctl -u kubelet --since '30 minutes ago'
sudo systemctl status containerd
sudo journalctl -u containerd --since '30 minutes ago'
df -h
df -ih
free -h
```

Tên runtime có thể khác theo distro/cấu hình cluster. Thực hiện theo quyền hạn và quy trình truy cập node của môi trường.

## 4. Giảm rủi ro khi xử lý

Nếu node đang ảnh hưởng workload, đánh giá Pod, khả năng dự phòng và năng lực các node còn lại trước khi cô lập hoặc drain. Các thao tác sau làm thay đổi scheduling và có thể gián đoạn dịch vụ:

```bash
kubectl cordon <node>
kubectl drain <node> --ignore-daemonsets
```

Chỉ chạy theo quy trình vận hành đã được duyệt. `drain` có thể bị chặn bởi PodDisruptionBudget hoặc ảnh hưởng workload; `--ignore-daemonsets` không xóa DaemonSet Pod. Không xóa node khỏi cluster hoặc restart kubelet/runtime trước khi hiểu nguyên nhân và tác động.

## 5. Xác nhận khôi phục

```bash
kubectl get node <node> -w
kubectl describe node <node>
kubectl get pods -A -o wide --field-selector spec.nodeName=<node>
```

Sau khi node ổn định, chỉ bỏ cordon nếu node được cô lập trước đó và đã qua kiểm tra:

```bash
kubectl uncordon <node>
```
