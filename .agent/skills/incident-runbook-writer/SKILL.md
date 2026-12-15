---
name: incident-runbook-writer
description: Chuẩn hóa log lỗi, alert (Prometheus/Alertmanager/Grafana), đoạn chat xử lý sự cố (Slack/Teams/Telegram) hoặc mô tả thô về sự cố thành hồ sơ Incident (INC-YYYY-NNN.md), đồng thời tạo/cập nhật Troubleshooting, Runbook, Commands và README/index tương ứng trong repo runbook-platform theo guide.md. Hãy dùng skill này mỗi khi người dùng dán log/alert/chat sự cố, nói "ghi lại sự cố", "viết incident", "làm runbook", "tổng hợp post-incident" hoặc muốn biến một lần xử lý sự cố thành tài liệu tái sử dụng, kể cả khi họ không nhắc tên file hay thư mục. Không kích hoạt nếu người dùng chỉ dán một đoạn log ngắn để hỏi giải thích lỗi thông thường mà không có ngữ cảnh xử lý sự cố hoặc nhu cầu lưu trữ tài liệu.
---

# Incident & Runbook Writer

Biến dữ liệu thô về sự cố thành bộ tài liệu chuẩn cho `runbook-platform`.
**3 nguyên tắc bất di bất dịch:** Chỉ ghi điều có bằng chứng • Bám tuyệt đối theo `guide.md` và `templates/` của repo • Không để lộ dữ liệu nhạy cảm.

## Quy ước chung & Sản phẩm

*Mọi đường dẫn dưới đây là mặc định; nếu `guide.md` quy định khác, **luôn bám theo `guide.md`**.*

| Tài liệu | Điều kiện tạo / cập nhật | Đường dẫn mặc định |
|---|---|---|
| **Incident** | Luôn tạo (mỗi sự cố 1 hồ sơ) | `incidents/<năm>/INC-<năm>-<NNN>.md` |
| **Troubleshooting** | Có triệu chứng nhận diện được + bước kiểm tra đã thực sự chạy (kể cả khi chưa rõ nguyên nhân gốc) | `troubleshooting/<nhóm>/<tên>.md` |
| **Runbook** | Có quy trình xử lý/khôi phục đã chạy thật, lặp lại được, có điều kiện kích hoạt rõ (không tính biện pháp tạm như restart, tắt cron) | `runbooks/<nhóm>/<tên>.md` (không đặt trực tiếp dưới `runbooks/`) |
| **Commands** | Có lệnh tái sử dụng chưa có trong repo → **gộp vào file chủ đề rộng sẵn có** | `commands/<service>/<chủ-đề>.md` |
| **README / Index** | Mỗi khi tạo file hoặc thư mục nhóm mới | `README.md` của thư mục tương ứng |

*Skill **không** tạo `postmortems/`. Với sự cố P0/P1, chỉ nhắc người dùng cân nhắc ở báo cáo cuối.*

---

## Giai đoạn 1: Đọc chuẩn repo & Kiểm tra trùng lặp (Bắt buộc)

Không viết từ trí nhớ. Đọc theo thứ tự:
1. `guide.md` (Section 3, 4.1–4.4, Section 5).
2. `templates/incidents.md`, `templates/troubleshooting.md`, và `templates/runbook.md` (khi có tạo runbook).
3. Nếu thiếu `guide.md` hoặc template cần dùng → **dừng ngay và báo người dùng**, không tự chế khuôn.
4. Tìm tài liệu có sẵn (tối ưu context): đọc `README.md` trong `troubleshooting/` và `runbooks/`, sau đó `grep/glob` theo triệu chứng/mã lỗi. Chỉ mở 1–2 file khớp nhất.
   - Trùng hoàn toàn → **cập nhật file cũ**, không tạo mới.
   - Nhiều file trùng một phần → cập nhật file khớp nhất với **triệu chứng chính** và thêm link chéo sang các file liên quan.
5. Đọc 1 file mẫu cùng thư mục trong `commands/<service>/` để bắt chước định dạng.

---

## Giai đoạn 2: Phân tích đầu vào & Ra quyết định

### 2.1. Tách dữ liệu & Xử lý đầu vào khó
* **Bằng chứng vs. Nhận định:** Tách bạch dữ liệu hệ thống (log, output, alert) với suy đoán chủ quan (*"chắc do DB nghẽn"*). Mọi suy đoán chưa có log chứng minh đều xếp vào **Giả thuyết**.
* **Cắt log dài:** Nếu log > 30 dòng, chỉ giữ dòng chứng minh triệu chứng, lỗi đầu tiên và lỗi lặp đại diện; ghi chú `(đã rút gọn)`.
* **Múi giờ & Timeline:** Không tự đoán múi giờ (ghi theo nguồn + `chưa cập nhật múi giờ`). Chỉ ghi các mốc có thật, không tự thêm thao tác nguồn không nhắc tới.

### 2.2. Chế độ hỏi hay ghi file luôn
* **Dừng lại hỏi trước khi ghi file** CHỈ KHI rơi vào 1 trong 3 trường hợp:
  1. Đoạn chat có dấu hiệu gộp nhiều sự cố nhưng không rõ ranh giới tách.
  2. Không rõ các bước xử lý đã chạy thật hay mới là đề xuất (ảnh hưởng quyết định tạo Runbook).
  3. Người dùng yêu cầu xem trước (`preview`/`dry-run`) hoặc đầu vào quá sơ sài (chỉ có 1 dòng alert, không có ngữ cảnh lưu trữ rõ ràng).
* **Mặc định tạo bản nháp luôn** nếu chỉ thiếu metadata phụ (`Severity`, `Responsible Person`, `Môi trường`, múi giờ, thời điểm khôi phục, `Mức rủi ro`, `Cần phê duyệt`):
  - Giữ giá trị `chưa cập nhật` (hoặc cụm chuẩn của template) trong file để đúng enum.
  - Đề xuất `Severity` dựa trên impact ở báo cáo cuối cho người dùng duyệt.
  - Tuyệt đối không tự đặt `Status: Closed` (chỉ dùng `Investigating`, `Mitigated`, `Resolved`).

---

## Giai đoạn 3: Cấp Incident ID & Viết Incident

1. **Cấp ID:** Lấy năm sự cố xảy ra (không rõ thì lấy năm hiện tại). Tạo `incidents/<năm>/` nếu chưa có. Quét `INC-<năm>-*.md`, lấy số lớn nhất + 1, đệm 3 chữ số (`INC-2026-003.md`). Nếu vượt `999` → dừng hỏi quy ước.
2. **Viết hồ sơ** theo đúng khung `templates/incidents.md`, không để trống ô:
   * **Issue / Symptom:** Trích lỗi/alert quan trọng (đã che secret).
   * **Timeline:** Mốc giờ (cùng múi giờ metadata, kèm ngày nếu qua ngày) + thao tác thực tế + kết quả quan sát.
   * **Root Cause:** Tách rõ **Đã xác nhận** và **Giả thuyết / Chưa biết**.
   * **Resolution and Recovery:** Các bước đúng thứ tự, người/đội thực hiện, và **kết quả kiểm chứng** (nếu chưa có, ghi `chưa kiểm chứng`).
   * **Follow-up:** Link tương đối tới Troubleshooting/Runbook/Commands, ticket, evidence an toàn, action item (kèm người phụ trách & trạng thái). Nếu không đủ bước kiểm tra để tạo Troubleshooting, ghi `chưa có` và tạo action item.

---

## Giai đoạn 4: Viết / Cập nhật tài liệu tái sử dụng & Index

| Loại tài liệu | Quy tắc bắt buộc | Vị trí & Cách cập nhật |
|---|---|---|
| **Troubleshooting** | • Khái quát hóa (bỏ tên pod/node, IP, mã KH, mốc giờ).<br>• Bước kiểm tra kèm kết quả **bình thường / bất thường**.<br>• Phân biệt lệnh **chỉ đọc** vs **thay đổi hệ thống** (kèm điều kiện, tác động, xác nhận).<br>• Đủ mục Escalation & link tới Incident gốc. | `troubleshooting/<nhóm>/<tên>.md`<br>Khi sửa file cũ: dùng công cụ **patch/append**, không ghi đè mất nội dung cũ. |
| **Runbook** | • Đủ metadata, 7 phần bắt buộc (`guide.md` 4.4) và mục Liên quan.<br>• Khái quát hóa; mỗi bước có kết quả mong đợi.<br>• Bước thay đổi hệ thống bắt buộc có tác động + **rollback**. | `runbooks/<nhóm>/<tên>.md`<br>Tạo thư mục `<nhóm>` trước (trùng tên `commands/` như `k8s`, `linux`...). Tính đúng link tương đối (ví dụ `../../incidents/...`) & link hai chiều. |
| **Commands** | • Ánh xạ vào file chủ đề rộng sẵn có (`memory.md`, `network.md`, `disk.md`, `systemd.md`...).<br>• Bắt chước format file mẫu (thêm nhóm `##` theo tác vụ).<br>• Ghi rõ lệnh chỉ đọc hay làm thay đổi/phá hủy. | `commands/<service>/<chủ-đề>.md`<br>Dùng **append/patch** vào cuối file. Chỉ tạo file mới khi chưa có chủ đề phù hợp (nêu rõ lý do ở báo cáo cuối). |
| **README / Index** | • Trình bày đúng định dạng mục lục hiện có.<br>• Nếu thư mục nhóm mới chưa có README, tạo mục lục tối thiểu. | Chỉ cập nhật khi có **file mới** hoặc **nhóm mới**. File chỉ sửa nội dung thì bỏ qua. |

---

## Giai đoạn 5: Che dữ liệu nhạy cảm & Tự rà soát

Thay bằng `<REDACTED>` (hoặc nhãn mô tả như `<DB_PASSWORD>`) ở **mọi file**:
* Mật khẩu, token, API key, header `Authorization`/`Bearer`, cookie/session, JWT (`eyJ...`), cloud/git token (`AKIA...`, `ghp_...`, `xoxb-...`), private key/cert, connection string có credential (`://user:pass@`).
* PII & dữ liệu khách hàng (tên, email, SĐT, mã định danh, nội dung giao dịch), IP/domain khách hàng. *(IP/hostname nội bộ cần cho chẩn đoán có thể giữ nếu là repo nội bộ; không chắc thì hỏi).*

**Quét tự động (nếu có terminal):** Chạy lệnh sau trên các file vừa tạo/sửa trước khi kết thúc (đã lọc bớt email mẫu `@example.com`; trên Windows PowerShell không có `grep` thì dùng `Select-String -Pattern ...` tương đương):
```bash
grep -rnE "(Bearer |eyJ[A-Za-z0-9_-]{10,}|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9_]{20,}|xox[baprs]-[A-Za-z0-9-]+|BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY|://[^/\s:@]+:[^/\s@]+@|password=|passwd=|secret=|api_key=|token=|[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})" <danh-sách-file-vừa-sửa> | grep -vE "@example\.(com|org|net)"
```

**Checklist rà soát nhanh:**
- [ ] ID không trùng; đúng tên/vị trí theo `guide.md`; mọi link tương đối đều tồn tại & hai chiều.
- [ ] Incident đủ mục, không ô trống, enum hợp lệ; Root Cause tách rõ *Đã xác nhận* vs *Giả thuyết*.
- [ ] Đã có quyết định rõ (tạo / cập nhật / không + lý do) cho Troubleshooting, Runbook, Commands.
- [ ] Commands gộp vào file chủ đề rộng; Troubleshooting/Runbook đã khái quát hóa, không mất nội dung cũ.
- [ ] Đã cập nhật README/index và quét sạch secret/PII.

---

## Giai đoạn 6: Báo cáo cho người dùng

Trả lời ngắn gọn gồm:
1. **Quyết định tài liệu:** Danh sách file đã tạo/cập nhật (kèm đường dẫn và đoạn đã sửa nếu cập nhật file cũ), hoặc lý do 1 dòng nếu không tạo Troubleshooting/Runbook/Commands.
2. **Trường cần bổ sung:** Liệt kê các ô đang để `chưa cập nhật` + đề xuất `Severity` (nếu có).
3. **Bảo mật & Quy trình:** Các mục đã che `<REDACTED>`; nhắc `git pull` nhánh chính trước khi commit (tránh trùng ID); nhắc xác nhận `Status: Closed`; gợi ý postmortem nếu P0/P1.
4. **Đồng bộ báo cáo:** Nhắc người dùng khi `git push` lên nhánh có cấu hình GitHub Actions ([sync-incident.yml](../../.github/workflows/sync-incident.yml)), `scripts/sync_sheet.py` sẽ tự động đồng bộ sự cố mới lên Google Sheets (nếu vừa đổi `templates/incidents.md`, nhắc kiểm tra lại parser trong `scripts/sync_sheet.py`).

---

## Ví dụ rút gọn

**Đầu vào (chat):**
> [10:12] Alert: `KubeNodeDiskPressure` trên node `worker-03` (prod).
> [10:15] Nam chạy `df -h` thấy `/` dùng 92%, chạy `du -sh /var/log/pods/* | sort -hr | head -n 5` thấy log container `payment-api` chiếm 45GB. Chắc do bật debug log quên tắt.
> [10:20] Nam chạy `crictl rmi --prune` giải phóng được 12GB, disk tụt xuống 74%, alert tự clear lúc 10:22.

**Minh họa khái quát hóa (khi cập nhật `troubleshooting/kubernetes/node-disk-pressure.md`):**
> *Bỏ `worker-03`, `payment-api`, `45GB`, `10:15` → chuyển thành nhánh kiểm tra chung:*
> - **Kiểm tra log pod chiếm dung lượng (chỉ đọc):** Chạy `du -sh /var/log/pods/* | sort -hr | head -n 5`.
>   - *Bình thường:* Không có thư mục log pod nào tăng đột biến hoặc vượt ngưỡng xoay vòng (log rotation).
>   - *Bất thường:* Một pod/container chiếm hàng chục GB (thường do bật debug log hoặc lỗi ghi log vòng lặp).

**Báo cáo đầu ra (Giai đoạn 6):**
> Đã tạo bản nháp bộ tài liệu sự cố:
>
> **1. Danh sách file:**
> - **Tạo mới:** `incidents/2026/INC-2026-004.md` (Root Cause: *Đã xác nhận* là `/` đạt 92% do log `payment-api` chiếm 45GB; *Giả thuyết* là bật debug log quên tắt).
> - **Cập nhật:** `troubleshooting/kubernetes/node-disk-pressure.md` (thêm nhánh kiểm tra log pod lớn tại `/var/log/pods/*` và link tới `INC-2026-004.md`).
> - **Không tạo Runbook:** `crictl rmi --prune` là biện pháp giải phóng tạm thời, chưa có bước xử lý gốc (log rotation/tắt debug log). Đã ghi vào Resolution & Action item.
> - **Cập nhật Commands:** Bổ sung lệnh `crictl rmi --prune` (lệnh làm thay đổi hệ thống) vào cuối `commands/k8s/nodes.md`.
> - **Cập nhật Index:** `incidents/2026/README.md`.
>
> **2. Trường đang để `chưa cập nhật` cần bạn xác nhận:**
> - `Múi giờ` (đang ghi 10:12–10:22, `chưa cập nhật múi giờ`).
> - `Severity` (đề xuất: **P2** vì node prod bị DiskPressure nhưng đã clear sau 10 phút, chưa rõ có pod bị evict không).
> - `Responsible Person` (hiện chỉ có tên "Nam").
> - `Status` đang để `Mitigated` (chưa xác nhận `Closed`).
>
> **3. Lưu ý:** Không phát hiện secret/PII. Nhớ `git pull` nhánh chính trước khi commit để tránh trùng mã `INC-2026-004`. Khi push lên GitHub, workflow `sync-incident.yml` sẽ tự động chạy `scripts/sync_sheet.py` để cập nhật lên Google Sheets.