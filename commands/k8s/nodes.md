# Kubernetes Nodes

## Kiểm tra trạng thái và tài nguyên Node

```bash
kubectl get nodes -o wide
kubectl describe node <node>
kubectl top nodes
```

`[ĐỌC]` Kiểm tra `STATUS` (`Ready` / `NotReady`), các `Conditions` (`DiskPressure`, `MemoryPressure`, `PIDPressure`) và mức sử dụng CPU/RAM tổng thể trên từng node.

## Cô lập và mở lại Node (`cordon` / `uncordon`)

```bash
kubectl cordon <node>
kubectl uncordon <node>
```

`[THAY ĐỔI]` `cordon` đánh dấu `SchedulingDisabled` để ngăn Pod mới lên node (không ảnh hưởng Pod đang chạy). `uncordon` mở lại bình thường sau khi xử lý xong. Xác nhận lại bằng `kubectl get node <node>`.
