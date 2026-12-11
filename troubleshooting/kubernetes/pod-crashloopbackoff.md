# Pod CrashLoopBackOff

`CrashLoopBackOff` nghĩa là container liên tục thoát sau khi khởi động và Kubernetes đang tăng thời gian chờ trước lần khởi động lại tiếp theo. Đây là trạng thái chờ, không phải nguyên nhân gốc.

## 1. Xác định container và thông tin Pod

```bash
kubectl get pod <pod> -n <namespace> -o wide
kubectl describe pod <pod> -n <namespace>
kubectl get pod <pod> -n <namespace> -o jsonpath='{range .status.containerStatuses[*]}{.name}{"\t"}{.restartCount}{"\t"}{.lastState}{"\n"}{end}'
```

Đọc Events và trạng thái container cuối cùng trong output `describe`. Kiểm tra `exitCode`, `reason`, thời điểm restart và container nào đang lỗi.

## 2. Xem log hiện tại và lần chạy trước

```bash
kubectl logs <pod> -n <namespace> -c <container> --tail=100
kubectl logs <pod> -n <namespace> -c <container> --previous --tail=100
```

`--previous` thường hữu ích vì container có thể đã thoát trước khi lấy log. Với Pod nhiều container, chỉ rõ `-c <container>`. Kiểm tra log trước khi restart hay xóa Pod.

## 3. Kiểm tra nguyên nhân thường gặp

- **Ứng dụng thoát do lỗi:** xem log, `command`/`args`, biến môi trường và cấu hình ứng dụng.
- **Thiếu hoặc sai ConfigMap/Secret:** xác minh tên, key và mount/env reference. Không in giá trị Secret vào terminal hoặc chia sẻ log có chứa bí mật.
- **Probe không phù hợp:** kiểm tra `startupProbe`, `livenessProbe` và `readinessProbe`, gồm path/port, thời gian khởi động, `initialDelaySeconds`, `timeoutSeconds` và `failureThreshold`.
- **Bị OOMKilled:** kiểm tra `lastState` (`Last State: Terminated`, `Reason: OOMKilled`, `Exit Code: 137` trong `kubectl describe pod`), giới hạn memory (`resources.limits.memory`) và mức sử dụng bộ nhớ (`kubectl top pod`). Đối chiếu với [Pod Pending](./pod-pending.md) nếu thay đổi request/limit khiến scheduler không xếp được Pod. Tham khảo: [INC-2026-008](../../incidents/2026/INC-2026-008.md).
- **Thiếu quyền hoặc dependency:** kiểm tra log, `securityContext`, volume mount và dịch vụ phụ thuộc.

## 4. Xác nhận sau khi sửa

Sau khi cập nhật cấu hình hoặc image qua nguồn quản lý deployment (ví dụ manifest/GitOps/Helm), theo dõi rollout:

```bash
kubectl rollout status deployment/<deployment> -n <namespace>
kubectl get pods -n <namespace> -w
kubectl logs <pod-moi> -n <namespace> -c <container> --tail=100
```

Chỉ xóa Pod khi hiểu controller sẽ tạo Pod thay thế và đã lưu thông tin cần điều tra. Không dùng `kubectl delete pod` như cách sửa lỗi gốc; Pod mới có thể lặp lại cùng sự cố.
