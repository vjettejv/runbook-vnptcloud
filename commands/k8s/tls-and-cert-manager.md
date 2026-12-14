# Kubernetes TLS & cert-manager

## Kiểm tra trạng thái Certificate và Challenge

```bash
kubectl get certificate -n <namespace>
kubectl describe certificate <cert-name> -n <namespace>
kubectl describe challenge -n <namespace>
```

`[ĐỌC]` Kiểm tra xem chứng chỉ đã `READY=True` chưa, thời hạn `Not After`, và nếu lỗi gia hạn thì xem chi tiết nguyên nhân ở `Challenge` (như HTTP-01 trả về `404`).

## Kích hoạt gia hạn chứng chỉ thủ công (`cmctl`)

```bash
cmctl renew <cert-name> -n <namespace>
```

`[THAY ĐỔI]` Ép `cert-manager` tạo lại `CertificateRequest` và thực hiện challenge ngay lập tức. Chỉ chạy sau khi đã xử lý xong nguyên nhân chặn challenge; xác nhận lại bằng `kubectl get certificate`.

## Kiểm tra hạn chứng chỉ trực tiếp từ endpoint HTTPS

```bash
openssl s_client -connect <domain>:443 </dev/null 2>/dev/null | openssl x509 -noout -dates
curl -s -o /dev/null -w "%{http_code}\n" https://<domain>/health
```

`[ĐỌC]` Xác nhận endpoint thực tế đang trả về chứng chỉ mới (`notBefore`, `notAfter`) và ứng dụng phản hồi HTTP `200`.
