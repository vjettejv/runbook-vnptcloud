# Shoot worker reconcile failed: machine không join cluster

| Thông tin | Nội dung |
|---|---|
| **Incident ID** | INC-2026-001 |
| **Responsible Person** | tungdt2 |
| **Ngày và thời gian xảy ra** | Chưa cập nhật |
| **Dịch vụ / thành phần ảnh hưởng** | Gardener Shoot Cluster — Worker Machine tới LB Internal |

## 1. Issue / Symptom

Shoot Cluster reconciliation dừng ở 88%; Worker Machine không join được Cluster trong 20 phút.

Task: `Waiting until shoot worker nodes have been reconciled`

```text
Machine failed to join the cluster in 20m0s
```

Thông báo lỗi đầy đủ:

```text
Error while waiting for Worker shoot--pgevd9c8--k8s-b2hopk1i/k8s-b2hopk1i to become ready:
error during reconciliation: Error reconciling Worker:
failed while waiting for all machine deployments to be ready:
machine(s) failed: 1 error occurred:
"shoot--pgevd9c8--k8s-b2hopk1i-o3nio7tlbr-z1-568d9-jqpmv":
Machine shoot--pgevd9c8--k8s-b2hopk1i-o3nio7tlbr-z1-568d9-jqpmv
failed to join the cluster in 20m0s minutes.
```

## 2. Impact

Worker Machine không join được Shoot Cluster, khiến quá trình reconciliation không hoàn tất.

## 3. Environment

- **Nền tảng VM:** OpenStack.
- **Cluster:** Gardener Shoot Cluster và LB Internal của cụm seed.
- **Mạng:** subnet của Shoot Worker tới LB Internal; TCP port 443 không thông trong quá trình điều tra.

Phiên bản cluster và cấu hình mạng chi tiết chưa được ghi nhận.

## 4. Timeline — Điều tra và xử lý

| Thời gian | Sự kiện / thao tác | Kết quả |
|---|---|---|
| Chưa ghi nhận | Kiểm tra VM Shoot trên OpenStack | VM đã chạy và được cấp DHCP |
| Chưa ghi nhận | SSH vào VM, kiểm tra kubelet | Log báo timeout kết nối tới LB Internal |
| Chưa ghi nhận | Tạo VM cùng subnet để kiểm tra độc lập | Gateway có kết nối, TCP port 443 tới LB Internal không thông |
| Chưa ghi nhận | Chuyển đội Network kiểm tra router | Đội Network xử lý gateway/router |

## 5. Root Cause

Sự cố router/gateway trên đường kết nối từ Shoot Worker đến LB Internal. Cơ chế lỗi chi tiết chưa được ghi nhận.

## 6. Resolution and Recovery

Đội Network xử lý gateway/router. Thông tin ghi nhận là đã “Clear gateway router”; thao tác cụ thể và quy trình thực hiện chưa được ghi lại, cần bổ sung trước khi dùng làm hướng dẫn vận hành lặp lại.

## 7. Follow-up

Sau khi xử lý, kết nối mạng được khôi phục và dịch vụ hoạt động bình thường. Khi xác nhận đầy đủ, kiểm tra:

1. TCP port 443 từ Worker subnet tới LB Internal hoạt động.
2. Worker node chuyển sang trạng thái sẵn sàng.
3. Gardener Shoot Cluster reconciliation hoàn tất.

- **Troubleshooting / Runbook:** Chưa có tài liệu chuyên biệt.
- **Ticket:** Chưa cập nhật.
- **Evidence:** Chưa cập nhật.
- **Prevention / action items:** Đề xuất bổ sung giám sát kết nối Worker subnet → LB Internal và cảnh báo Machine Join Timeout; trạng thái triển khai chưa được ghi nhận.
