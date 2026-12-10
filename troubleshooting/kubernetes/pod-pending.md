# Pod Pending

`Pending` có thể nghĩa là scheduler chưa tìm được node phù hợp, hoặc Pod đã được gán node nhưng chưa khởi chạy do volume hay bước chuẩn bị khác. `kubectl describe pod` và Events giúp phân biệt hai trường hợp.

## 1. Xem trạng thái, node và Events

```bash
kubectl get pod <pod> -n <namespace> -o wide
kubectl describe pod <pod> -n <namespace>
kubectl get events -n <namespace> --sort-by=.metadata.creationTimestamp
```

Nếu cột `NODE` trống, thường Pod chưa được scheduler gán. Nếu đã có node, xem Events của kubelet, volume attach/mount và init container.

## 2. Nếu scheduler chưa gán node

Đọc thông báo `FailedScheduling` trong Events. Các nguyên nhân thường gặp:

- **Không đủ CPU, memory hoặc tài nguyên khác:** đối chiếu `requests` với `Allocatable` và workload hiện có.
- **Taint/toleration:** node có taint mà Pod không toleration, hoặc toleration không khớp.
- **Node selector/affinity/anti-affinity:** label hoặc quy tắc placement loại trừ các node khả dụng.
- **Pod bị giới hạn bởi topology/spread constraints:** kiểm tra topology key, selector và số replica hiện có.
- **Quota hoặc giới hạn namespace:** kiểm tra ResourceQuota và LimitRange.

Các lệnh hỗ trợ:

```bash
kubectl get nodes --show-labels
kubectl describe node <node>
kubectl get resourcequota,limitrange -n <namespace>
kubectl get pod <pod> -n <namespace> -o yaml
```

Sửa `requests`, selector, affinity, toleration hoặc quota trong nguồn cấu hình được quản lý; không hạ tài nguyên hoặc nới chính sách chỉ để ép Pod chạy mà chưa đánh giá tác động.

## 3. Nếu Pod đã được gán node

Kiểm tra Events để tìm lỗi như volume chưa bind/attach/mount, image chưa tải được, init container chưa hoàn tất hoặc runtime chưa tạo container. Chuyển sang [ImagePullBackOff](./pod-imagepullbackoff.md) nếu Events cho biết lỗi pull image; kiểm tra PVC nếu volume chưa sẵn sàng:

```bash
kubectl get pvc -n <namespace>
kubectl describe pvc <pvc> -n <namespace>
kubectl get pod <pod> -n <namespace> -o jsonpath='{.spec.nodeName}{"\n"}{.status.initContainerStatuses}{"\n"}'
```

## 4. Xác nhận sau khi xử lý

```bash
kubectl get pod <pod> -n <namespace> -w
kubectl describe pod <pod> -n <namespace>
```

Nếu Pod thuộc Deployment/StatefulSet/Job, thay đổi manifest qua cơ chế phát hành của workload và theo dõi controller; tránh xóa Pod lặp lại khi điều kiện scheduling hoặc volume chưa được khắc phục.
