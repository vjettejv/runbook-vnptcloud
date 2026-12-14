# Chứng chỉ TLS hết hạn (`cert-manager` HTTP-01 challenge lỗi `404`)

| Thông tin | Nội dung |
|---|---|
| **Dịch vụ / thành phần** | `cert-manager`, `ingress-nginx`, `Certificate`, `Challenge` |
| **Cập nhật lần cuối** | 2026-12-14 |

## 1. Issue / Symptom

- Cảnh báo `BlackboxProbeSSLCertExpired` hoặc trình duyệt báo lỗi chứng chỉ hết hạn (`tls: expired certificate`).
- `kubectl get certificate` hiển thị `READY=False`.
- `kubectl describe challenge` ghi nhận lỗi HTTP-01: `wrong status code '404', expected '200'`.

## 2. Impact

- Người dùng bị chặn truy cập HTTPS vào endpoint bị hết hạn chứng chỉ, gây gián đoạn toàn bộ API/ứng dụng phía sau Ingress.

## 3. Environment

- **Hệ thống/cluster:** Kubernetes cluster dùng `cert-manager` và `ingress-nginx`
- **Namespace/region/network:** Namespace chứa `Certificate`/`Challenge` (ví dụ `ingress-nginx`) và namespace chứa `Ingress` ứng dụng
- **Phiên bản/cấu hình:** Gia hạn chứng chỉ qua `HTTP-01` challenge (`/.well-known/acme-challenge/`)

<Không ghi secret, token, mật khẩu, private key hoặc dữ liệu khách hàng nhạy cảm.>

## 4. Investigation

Ưu tiên lệnh chỉ đọc. Đánh dấu `[ĐỌC]` hoặc `[THAY ĐỔI]` cho từng bước. Link sang `commands/` khi có.

| # | Bước kiểm tra | Kết quả bình thường | Kết quả bất thường và hướng tiếp theo |
|---|---|---|---|
| 1 | `[ĐỌC]` `kubectl get certificate -n <ns>` và `kubectl describe certificate <name> -n <ns>` (xem [tls-and-cert-manager.md](../../commands/k8s/tls-and-cert-manager.md)) | `READY=True`, `Not After` còn hạn | `READY=False`, `Reason=Failed` → kiểm tra `Challenge` và `Order` |
| 2 | `[ĐỌC]` `kubectl describe challenge -n <ns>` | Không có challenge treo lỗi | `wrong status code '404', expected '200'` → kiểm tra Ingress/WAF có chặn `/.well-known/acme-challenge` không |
| 3 | `[ĐỌC]` Kiểm tra annotation `configuration-snippet` hoặc rule trên `Ingress` liên quan | Không chặn đường dẫn bắt đầu bằng dấu chấm (`.`) | Có rule như `location ~ /\. { deny all; }` không loại trừ `/.well-known/acme-challenge` → gỡ/sửa rule và renew lại |

## 5. Root Cause

**Đã xác nhận:** Quá trình gia hạn HTTP-01 challenge của `cert-manager` nhận mã lỗi `404` khi xác thực domain, khiến chứng chỉ không được gia hạn trước thời điểm hết hạn (`Not After`).

**Giả thuyết / Dấu hiệu:** Cấu hình `configuration-snippet` trên Ingress (ví dụ `location ~ /\. { deny all; }`) có thể chặn luôn đường dẫn `/.well-known/acme-challenge/`.

## 6. Resolution

- `[THAY ĐỔI]` Sửa hoặc tạm gỡ rule chặn đường dẫn `.` trên Ingress (`kubectl edit ingress <name> -n <ns>`), sau đó kích hoạt gia hạn lại bằng `[THAY ĐỔI]` `cmctl renew <cert-name> -n <ns>` (xem [tls-and-cert-manager.md](../../commands/k8s/tls-and-cert-manager.md)).

## 7. Verification

- `kubectl get certificate -n <ns>` trả về `READY=True`.
- `openssl s_client -connect <domain>:443 </dev/null 2>/dev/null | openssl x509 -noout -dates` hiển thị hạn mới (`notAfter`).
- `curl -s -o /dev/null -w "%{http_code}" https://<domain>/health` trả về `200`.

## 8. Prevention

- Nếu cần chặn file ẩn trên Ingress, luôn loại trừ `/.well-known/acme-challenge/`.
- Bổ sung cảnh báo sớm khi chứng chỉ còn hạn dưới 15–20 ngày để kịp xử lý trước khi hết hạn hoàn toàn.

## 9. Escalation

- Dừng thao tác và chuyển cấp cho Team Infra / Network nếu HTTP-01 đã trả `200` từ bên trong cluster nhưng ACME server bên ngoài vẫn không gọi tới được (lỗi DNS/Firewall/WAF).

## 10. Liên quan

- **Incident:** [INC-2026-012](../../incidents/2026/INC-2026-012.md)
- **Runbook:** chưa có
- **Commands:** [tls-and-cert-manager.md](../../commands/k8s/tls-and-cert-manager.md)
