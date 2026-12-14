# Kubernetes troubleshooting

Trang này liệt kê hướng dẫn chẩn đoán lỗi Kubernetes. Tài liệu mới dùng [mẫu troubleshooting](../../templates/troubleshooting.md); sự cố thực tế theo từng lần xảy ra được ghi trong [incidents](../../incidents/).

## Hướng dẫn chẩn đoán

- [Pod CrashLoopBackOff](./pod-crashloopbackoff.md) — container khởi động rồi thoát liên tục.
- [Pod ImagePullBackOff](./pod-imagepullbackoff.md) — không tải được image từ registry.
- [Node NotReady](./node-notready.md) — node không sẵn sàng để chạy workload.
- [Pod Pending](./pod-pending.md) — scheduler chưa thể gán Pod vào node hoặc Pod chưa thể khởi chạy.
- [Node DiskPressure](./node-diskpressure.md) — node thiếu `ephemeral-storage` khiến Pod bị evict.
- [Chứng chỉ TLS hết hạn (`cert-manager`)](./cert-manager-tls-expired.md) — `Certificate` không `Ready`, HTTP-01 challenge trả `404`.

## Incident tham khảo

- [INC-2026-001: Shoot worker reconcile failed](../../incidents/2026/INC-2026-001.md) — Worker Machine không kết nối được tới LB Internal.
- [INC-2026-005: KubeletDiskPressure trên worker-07](../../incidents/2026/INC-2026-005.md) — Pod `checkout-worker` bật `DEBUG` làm đầy `/var/lib/containerd`.
- [INC-2026-008: KubePodCrashLooping trên payment-api](../../incidents/2026/INC-2026-008.md) — Container bị `OOMKilled` ở ngưỡng `512Mi`.
- [INC-2026-010: NodeDiskPressure trên k8s-worker-04](../../incidents/2026/INC-2026-010.md) — Đầy `containerd` `overlayfs` và `/var/log/pods` (`91%`).
- [INC-2026-012: BlackboxProbeSSLCertExpired trên api.example-pay.vn](../../incidents/2026/INC-2026-012.md) — Chứng chỉ `api-tls` hết hạn do HTTP-01 challenge trả `404`.

## Thu thập thông tin ban đầu

```bash
kubectl config current-context
kubectl get nodes -o wide
kubectl get pods -A -o wide
kubectl get events -A --sort-by=.metadata.creationTimestamp
```

Trước khi chạy lệnh có thể thay đổi tài nguyên, hãy xác minh context và namespace. Dùng `-n <namespace>` cho một namespace cụ thể; tránh chia sẻ output có thể chứa thông tin nội bộ.
