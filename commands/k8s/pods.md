# Kubernetes Pods

## Liệt kê và kiểm tra trạng thái Pod

```bash
kubectl get pods -n <namespace> -o wide
kubectl describe pod <pod> -n <namespace>
```

`[ĐỌC]` `get pods -o wide` cho biết trạng thái, số lần restart, IP và node đang chạy. `describe pod` hiển thị chi tiết `Events`, `Conditions` và `Last State` (như `OOMKilled`, `CrashLoopBackOff`).

## Xem log hiện tại và log lần chạy trước

```bash
kubectl logs <pod> -n <namespace> -c <container> --tail=100
kubectl logs <pod> -n <namespace> -c <container> --previous --tail=100
```

`[ĐỌC]` Dùng `--previous` khi container vừa crash/restart để đọc log trước khi thoát. Với Pod có nhiều container, bắt buộc chỉ rõ `-c <container>`.

## Kiểm tra mức tiêu thụ CPU và RAM

```bash
kubectl top pods -n <namespace> --sort-by=memory
kubectl top pods -n <namespace> --sort-by=cpu
```

`[ĐỌC]` Yêu cầu cluster có cài `metrics-server`. Dùng để phát hiện nhanh Pod đang dùng sát ngưỡng `limits` bộ nhớ hoặc CPU.

## Xem Events trong namespace

```bash
kubectl get events -n <namespace> --sort-by=.lastTimestamp
```

`[ĐỌC]` Hiển thị các cảnh báo gần nhất như `FailedScheduling`, `FailedMount`, `Unhealthy`, `Evicted`.
