# Runbook Platform

**Platform Operations Knowledge Base — DevOps / SRE**

## 1. Overview

Repository tập trung quản lý kiến thức kỹ thuật, câu lệnh, troubleshooting, incident, runbook, quy trình vận hành và automation phục vụ hoạt động phát triển, quản trị và vận hành các dịch vụ Platform.

### Objectives

- **Standardization:** Chuẩn hóa phương pháp kiểm tra và xử lý sự cố.
- **Knowledge Sharing:** Chia sẻ kiến thức và kinh nghiệm giữa các thành viên.
- **Troubleshooting Reuse:** Tái sử dụng quy trình chẩn đoán cho lỗi đã biết.
- **Operational Excellence:** Nâng cao chất lượng và hiệu quả vận hành.
- **Onboarding:** Giúp thành viên mới tiếp cận hệ thống nhanh hơn.
- **Automation:** Chuyển thao tác lặp lại thành công cụ tự động hóa.

## 2. Engineering Mindset

**Understand → Observe → Diagnose → Resolve → Verify → Improve**

### 2.1. Understand — Hiểu hệ thống

Trước khi thao tác, xác định:

- Đang làm việc với hệ thống, dịch vụ và thành phần nào?
- Kiến trúc và luồng traffic hoạt động như thế nào?
- Thành phần này phụ thuộc vào những thành phần nào?
- Nếu thao tác thất bại, phạm vi ảnh hưởng là gì?

### 2.2. Observe — Thu thập thông tin

- Kiểm tra trạng thái hệ thống.
- Thu thập log, metrics, events và các chỉ số bất thường.
- Ưu tiên command chỉ đọc trước.
- Lưu lại bằng chứng trước khi thay đổi cấu hình.

### 2.3. Diagnose — Xác định nguyên nhân

- Khoanh vùng từ hệ thống tổng thể đến từng thành phần.
- Xây dựng giả thuyết và kiểm tra từng giả thuyết bằng bằng chứng.
- Phân biệt triệu chứng với nguyên nhân gốc.
- Ghi rõ điều gì đã xác nhận và điều gì vẫn chưa biết.

### 2.4. Resolve — Xử lý có kiểm soát

- Đánh giá tác động, điều kiện áp dụng và phương án rollback.
- Thực hiện theo quy trình phê duyệt.
- Ghi nhận thao tác thực tế; không suy đoán bước còn thiếu.

### 2.5. Verify — Kiểm chứng

- Kiểm tra thành phần đã hoạt động bình thường.
- Kiểm tra dịch vụ end-to-end.
- Kiểm tra tính toàn vẹn dữ liệu nếu liên quan.
- Theo dõi hệ thống sau xử lý.

### 2.6. Improve — Cải tiến

- Cập nhật troubleshooting và runbook.
- Ghi nhận incident, nguyên nhân và bài học kinh nghiệm.
- Bổ sung testcase và alert còn thiếu.
- Tự động hóa thao tác lặp lại.

## 3. Repository Structure

```text
runbook-platform/
├── commands/                       # Lệnh tra cứu và chẩn đoán
│   ├── linux/
│   │   ├── README.md
│   │   ├── cpu.md
│   │   ├── memory.md
│   │   ├── disk.md
│   │   ├── process.md
│   │   ├── network.md
│   │   ├── systemd.md
│   │   └── logs.md
│   ├── k8s/
│   ├── kafka/
│   ├── mysql/
│   ├── postgresql/
│   ├── redis/
│   └── vnpt-k8s/
├── troubleshooting/                # Quy trình chẩn đoán lỗi có thể tái sử dụng
│   ├── README.md
│   └── kubernetes/
│       ├── README.md
│       ├── pod-crashloopbackoff.md
│       ├── pod-imagepullbackoff.md
│       ├── node-notready.md
│       └── pod-pending.md
├── incidents/                      # Hồ sơ từng lần xảy ra sự cố
│   └── 2026/
│       └── INC-2026-001.md
├── runbooks/                       # Quy trình vận hành/khôi phục theo từng bước
├── operations/                     # Quy trình vận hành định kỳ
├── scripts/                        # Công cụ và script tự động hóa
├── architecture/                   # Sơ đồ, thành phần và luồng hệ thống
├── postmortems/                    # Phân tích sau sự cố và bài học kinh nghiệm
├── templates/                      # Mẫu tài liệu chuẩn
│   ├── troubleshooting.md
│   └── incidents.md
└── README.md
```

### Phân biệt các loại tài liệu

- **Commands:** Một lệnh hoặc nhóm lệnh để kiểm tra/tra cứu một chủ đề.
- **Troubleshooting:** Hướng dẫn chẩn đoán một lỗi hoặc nhóm lỗi có quy trình chung; viết để có thể tái sử dụng cho các lần xảy ra sau.
- **Incident:** Ghi lại một lần sự cố thực tế, gồm thời gian, ảnh hưởng, timeline, xử lý, khôi phục và follow-up. Mỗi lần xảy ra là một hồ sơ riêng.
- **Runbook:** Quy trình vận hành hoặc khôi phục có điều kiện kích hoạt và các bước thực thi rõ ràng.
- **Operations:** Quy trình định kỳ như patch, backup hoặc rotate certificate.
- **Postmortem:** Phân tích sâu sau sự cố, tập trung vào nguyên nhân hệ thống và hành động cải thiện.

Khi một incident phát hiện ra cách chẩn đoán có thể tái sử dụng, cập nhật hoặc tạo trang troubleshooting và liên kết hai tài liệu với nhau. Không dùng hồ sơ incident thay cho hướng dẫn troubleshooting chung.

## 4. Documentation Standards

### 4.1. Commands

Mỗi command nên mô tả:

1. Mục đích sử dụng.
2. Câu lệnh và tham số.
3. Ý nghĩa kết quả bình thường/bất thường.
4. Ví dụ áp dụng vào thực tế.
5. Mức độ rủi ro và lưu ý.

Ưu tiên lệnh chỉ đọc để thu thập thông tin. Với lệnh làm thay đổi hệ thống, nêu rõ điều kiện áp dụng, tác động và cách xác nhận.

### 4.2. Troubleshooting

Mỗi lỗi hoặc nhóm lỗi có chung quy trình chẩn đoán được quản lý trong một file Markdown riêng, theo [mẫu troubleshooting](./templates/troubleshooting.md):

1. Issue / Symptom.
2. Impact.
3. Environment.
4. Investigation.
5. Root Cause.
6. Resolution.
7. Verification.
8. Prevention.

Phân biệt nguyên nhân đã xác nhận với giả thuyết. Nêu các bước kiểm tra, bằng chứng, điều kiện dừng/escalation và lưu ý rủi ro khi xử lý.

### 4.3. Incident

Mỗi lần xảy ra sự cố cần có hồ sơ riêng theo [mẫu incident](./templates/incidents.md), thường lưu trong `incidents/<năm>/`:

- Incident ID và thời điểm xảy ra.
- Dịch vụ và thành phần ảnh hưởng.
- Người phụ trách và môi trường.
- Timeline điều tra và xử lý.
- Root cause (nếu đã xác định) và kết quả khôi phục.
- Liên kết tới troubleshooting/runbook liên quan.
- Ticket, evidence an toàn và action items.

Không tự tạo thông tin chưa được xác nhận. Nếu thiếu thời gian, nguyên nhân hoặc thao tác, ghi rõ chưa cập nhật/chưa xác định. Không đưa mật khẩu, token, private key hoặc dữ liệu khách hàng nhạy cảm vào repository.

### 4.4. Runbook

Mỗi runbook cần có:

- Điều kiện kích hoạt.
- Phạm vi và điều kiện áp dụng.
- Các bước kiểm tra trước xử lý.
- Các bước thực hiện và kết quả mong đợi.
- Điều kiện dừng và escalation.
- Rollback hoặc phương án dự phòng.
- Kiểm tra sau xử lý.

## 5. Naming and Linking

- Dùng tên file ngắn, mô tả được chủ đề hoặc triệu chứng; dùng chữ thường và dấu gạch ngang.
- Incident dùng ID duy nhất theo quy ước, ví dụ `INC-2026-001.md`.
- Thêm tài liệu mới vào README/index phù hợp.
- Liên kết giữa incident, troubleshooting và runbook khi có quan hệ.
- Dùng đường dẫn tương đối trong Markdown để link hoạt động trong repository.
