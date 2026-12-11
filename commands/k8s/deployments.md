# Kubernetes Deployments & Rollout

## Kiểm tra trạng thái và lịch sử rollout

```bash
kubectl rollout status deployment/<deployment> -n <namespace>
kubectl rollout history deployment/<deployment> -n <namespace>
```

`[ĐỌC]` Theo dõi tiến trình cập nhật Pod mới và xem danh sách các revision đã deploy trước đó.

## Khởi động lại hoặc Rollback Deployment

```bash
kubectl rollout restart deployment/<deployment> -n <namespace>
kubectl rollout undo deployment/<deployment> -n <namespace>
```

`[THAY ĐỔI]` `rollout restart` tạo Pod mới tuần tự theo chiến lược `RollingUpdate`. `rollout undo` quay lại revision liền trước khi bản deploy mới gây lỗi; kiểm tra lại bằng `kubectl rollout status` và health check dịch vụ.
