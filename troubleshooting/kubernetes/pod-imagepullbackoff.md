# Pod ImagePullBackOff

`ImagePullBackOff` cho biết node không tải được container image và sẽ thử lại sau. `ErrImagePull` thường xuất hiện trước đó; Events của Pod thường nêu lỗi cụ thể từ registry hoặc runtime.

## 1. Xem image và Events

```bash
kubectl describe pod <pod> -n <namespace>
kubectl get pod <pod> -n <namespace> -o jsonpath='{range .spec.initContainers[*]}init: {.name}{"\t"}{.image}{"\n"}{end}{range .spec.containers[*]}container: {.name}{"\t"}{.image}{"\n"}{end}'
```

Đọc Events mới nhất, image đầy đủ (`registry/repository:tag`) và xác định container hoặc init container lỗi.

## 2. Kiểm tra các nguyên nhân phổ biến

- **Sai repository, tag hoặc registry:** kiểm tra chính tả, tên project/repository và tag. Xác nhận tag tồn tại trong registry.
- **Thiếu quyền kéo image:** với registry private, xác minh `imagePullSecrets` được tham chiếu đúng trong Pod hoặc ServiceAccount của namespace. Không hiển thị hoặc đưa nội dung Secret vào log/ticket.
- **Image/manifest không tương thích:** kiểm tra architecture của image và node, nhất là khi cluster có nhiều kiến trúc.
- **Node không truy cập registry:** kiểm tra DNS, route, firewall, TLS/certificate, proxy và trạng thái registry từ phía node. Lỗi này có thể chỉ ảnh hưởng một nhóm node.
- **Registry bị giới hạn hoặc tạm thời lỗi:** xem mã lỗi trong Events, tình trạng registry và chính sách rate limit.

## 3. Kiểm tra ServiceAccount và pull secret

```bash
kubectl get pod <pod> -n <namespace> -o jsonpath='{.spec.serviceAccountName}{"\n"}{.spec.imagePullSecrets[*].name}{"\n"}'
kubectl get serviceaccount <serviceaccount> -n <namespace> -o yaml
```

Nếu Pod không khai báo ServiceAccount, Kubernetes thường dùng `default`. Kiểm tra các tên `imagePullSecrets` được gắn ở Pod hoặc ServiceAccount, nhưng không đọc/ghi giá trị Secret ra nơi không an toàn.

## 4. Sửa và xác nhận

Sửa image reference hoặc cấu hình registry trong nguồn khai báo workload; bảo đảm pull secret được tạo trong đúng namespace và được gắn đúng. Sau đó kiểm tra rollout và trạng thái Pod:

```bash
kubectl rollout status deployment/<deployment> -n <namespace>
kubectl get pods -n <namespace> -w
kubectl describe pod <pod-moi> -n <namespace>
```

Tránh tạo tag tùy tiện hoặc dùng `latest` để né lỗi; dùng tag/digest đã được phát hành và xác minh.
