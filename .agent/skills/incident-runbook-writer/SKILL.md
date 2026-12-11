---
name: incident-runbook-writer
description: Chuẩn hóa log lỗi, alert (Prometheus/Alertmanager/Grafana), đoạn chat xử lý sự cố (Slack/Teams/Telegram) hoặc mô tả thô về sự cố thành hồ sơ Incident (INC-YYYY-NNN.md), đồng thời tạo/cập nhật Troubleshooting, Runbook, Commands và README/index tương ứng trong repo runbook-platform theo guide.md. Hãy dùng skill này mỗi khi người dùng dán log/alert/chat sự cố, nói "ghi lại sự cố", "viết incident", "làm runbook", "tổng hợp post-incident" hoặc muốn biến một lần xử lý sự cố thành tài liệu tái sử dụng, kể cả khi họ không nhắc tên file hay thư mục. Không kích hoạt nếu người dùng chỉ dán một đoạn log ngắn để hỏi giải thích lỗi thông thường mà không có ngữ cảnh xử lý sự cố hoặc nhu cầu lưu trữ tài liệu.
---

# Incident & Runbook Writer

Biến dữ liệu thô về một sự cố thành bộ tài liệu đúng chuẩn của `runbook-platform`. Nguyên tắc xuyên suốt: **chỉ ghi điều đã có bằng chứng, bám đúng template của repo, không để lộ dữ liệu nhạy cảm.**

## Sản phẩm của skill

| Tài liệu | Khi nào tạo | Vị trí |
|---|---|---|
| Incident | Luôn luôn (mỗi lần sự cố một hồ sơ) | `incidents/<năm>/INC-<năm>-<NNN>.md` |
| Troubleshooting | Có cách **chẩn đoán** lỗi tái sử dụng được | `troubleshooting/<nhóm>/<tên>.md` |
| Runbook | Có quy trình **xử lý/khôi phục** có điều kiện kích hoạt và các bước xác định | `runbooks/<nhóm>/<tên>.md` (ví dụ `runbooks/k8s/node-diskpressure-recovery.md`) |
| Commands | Có lệnh đáng tái sử dụng chưa có trong repo | `commands/<service>/<chủ-đề>.md` |
| README/index | Mỗi khi thêm file mới | README của thư mục tương ứng |

Skill **không** tạo postmortem (`postmortems/`). Với sự cố P0/P1, chỉ nhắc người dùng cân nhắc.

## Bước 1: Đọc chuẩn của repo (bắt buộc, không viết từ trí nhớ)

Đọc theo thứ tự, và **bám theo nội dung thực tế của file**, không bám theo mô tả trong skill này nếu hai bên khác nhau:

1. `guide.md`: Section 3 (phân biệt loại tài liệu), 4.1 đến 4.4, Section 5 (naming và linking).
2. `templates/incidents.md`: nguồn chuẩn cho metadata và các mục của Incident. Giữ nguyên tên trường và tên mục.
3. `templates/troubleshooting.md`: nguồn chuẩn cho Troubleshooting.
4. `templates/runbook.md`: nguồn chuẩn cho Runbook (chỉ cần đọc khi sẽ tạo/cập nhật runbook).
5. Một file command có sẵn cùng thư mục đích (ví dụ `commands/linux/cpu.md`) để bắt chước định dạng.
6. README của thư mục đích để biết cách đang lập chỉ mục.

Nếu thiếu `guide.md` hoặc template nào đó, **dừng và báo người dùng**. Không tự chế khuôn thay thế.

## Bước 2: Phân tích đầu vào, phân loại, xác nhận trước khi ghi

### 2.1. Rút thông tin

Từ dữ liệu thô, lập danh sách nội bộ gồm: triệu chứng, mốc thời gian (kèm múi giờ nếu có), thao tác đã chạy và kết quả, thành phần ảnh hưởng, nguyên nhân (đã xác nhận hay chỉ giả thuyết), cách khôi phục, kết quả kiểm chứng.

Xử lý đầu vào khó:
- **Phân biệt bằng chứng và nhận định:** Tách bạch dữ liệu hệ thống (log, output lệnh, alert) với nhận định chủ quan của người nhập (ví dụ: *"chắc do DB nghẽn"*). Nhận định chưa có log/output chứng minh thì xếp vào **Giả thuyết**, tuyệt đối không ghi như sự thật đã xác nhận.
- **Log quá dài:** chỉ giữ các dòng chứng minh triệu chứng, lỗi đầu tiên và lỗi lặp đại diện; ghi chú đã rút gọn.
- **Nhiều sự cố lẫn trong một đoạn chat:** tách thành nhiều Incident, hỏi người dùng nếu không chắc ranh giới.
- **Thiếu múi giờ:** không tự giả định. Ghi giờ như nguồn cung cấp và ghi `chưa cập nhật múi giờ`, rồi hỏi lại.
- **Không đủ dữ liệu dựng timeline:** chỉ ghi các mốc có thật; phần còn lại ghi `chưa cập nhật`.

### 2.2. Phân loại tài liệu cần tạo

| Dấu hiệu | Tài liệu |
|---|---|
| Trả lời "lỗi này là gì, kiểm tra bằng cách nào, nguyên nhân có thể là gì" | **Troubleshooting** |
| Trả lời "khi gặp điều kiện X, làm các bước nào để xử lý/khôi phục" | **Runbook** |
| Cả hai đều đúng | Tạo cả hai, link chéo |
| Nguồn chỉ có alert hoặc mô tả chung, **không có bước kiểm tra nào được chạy** để rút ra quy trình chẩn đoán | Chỉ Incident; ghi `chưa có` ở Follow-up và thêm action item |
| Đã có Troubleshooting/Runbook cho lỗi này | **Cập nhật tài liệu cũ**, không tạo bản trùng |

Tìm trước khi quyết định (tối ưu context): **đọc `README.md`** trong `troubleshooting/` và `runbooks/` trước, sau đó **tìm kiếm (grep/glob)** theo từ khóa triệu chứng hoặc mã lỗi trong các thư mục nhóm (kể cả `runbooks/k8s/`), chỉ mở đọc chi tiết 1–2 file khớp nhất thay vì đọc toàn bộ repo.

**Troubleshooting không cần biết nguyên nhân gốc.** Nó ghi lại *cách chẩn đoán* một triệu chứng, nên chỉ cần có triệu chứng nhận diện được và các bước kiểm tra đã thực sự được chạy. Nếu nguồn có các bước kiểm tra như vậy thì **mặc định phải tạo hoặc cập nhật Troubleshooting**, kể cả khi nguyên nhân gốc còn là giả thuyết. Mục Root Cause chỉ ghi phần đã xác nhận, phần còn lại gắn nhãn *Giả thuyết*.

**Runbook thì khác:** chỉ tạo khi các bước xử lý/khôi phục đã được chạy thật, lặp lại được và có điều kiện kích hoạt rõ. Biện pháp tạm (ví dụ tắt cron, restart) chưa phải runbook; ghi vào Resolution và action item.

Ở lời tóm tắt Bước 2.3, **nêu rõ quyết định cho từng loại tài liệu** (Troubleshooting, Runbook, Commands) là *tạo / cập nhật / không tạo* kèm lý do một dòng. Quyết định "không tạo Troubleshooting" phải dựa trên đúng dòng Incident-only ở bảng trên, không dựa vào việc nguyên nhân chưa rõ.

### 2.3. Hỏi lại những trường còn thiếu

Trước khi ghi file, tóm tắt cho người dùng trong vài dòng: sẽ tạo/cập nhật những file nào (kèm đường dẫn dự kiến) và các trường thiếu. Các trường **không được tự đoán**: `Severity`, `Responsible Person`, `Môi trường`, múi giờ, thời điểm khôi phục.

- Với `Severity`, có thể **đề xuất** dựa trên impact, nhưng chỉ nêu đề xuất trong lời nhắn cho người dùng. Trong file, ô `Severity` giữ `chưa cập nhật` cho đến khi được xác nhận, để giá trị luôn nằm trong enum của template.
- Nếu người dùng đã nói "cứ làm luôn" hoặc không thể trả lời, ghi `chưa cập nhật` cho trường thiếu rồi liệt kê chúng trong báo cáo cuối.
- Không tự đặt `Status: Closed`. Chỉ dùng `Investigating`, `Mitigated`, `Resolved` theo dữ liệu. `Closed` do người dùng xác nhận.

## Bước 3: Cấp Incident ID

1. Xác định năm: lấy năm của **ngày sự cố xảy ra**; nếu không biết, dùng năm hiện tại.
2. Nếu `incidents/<năm>/` chưa có thì tạo thư mục. Nếu chưa có file nào, bắt đầu từ `001`.
3. Quét mọi file khớp `INC-<năm>-*.md`, lấy số lớn nhất rồi cộng 1, đệm đủ 3 chữ số (`INC-2026-003.md`).
4. Nếu số vượt `999`, dừng và hỏi người dùng về quy ước.
5. Nhắc người dùng đồng bộ nhánh chính mới nhất trước khi commit, vì hai người cùng cấp ID có thể trùng nhau.

## Bước 4: Viết hồ sơ Incident

Dựa hoàn toàn vào `templates/incidents.md`. Điền đủ mọi trường metadata và mọi mục. Quy tắc nội dung:

- **Không bịa.** Thiếu thông tin thì ghi đúng cụm của template (`chưa cập nhật`, `chưa xác định`, `chưa có`, `không có`). Không để trống ô.
- **Issue / Symptom:** trích nguyên văn thông báo lỗi, alert, trạng thái quan trọng (đã che dữ liệu nhạy cảm). Chỉ giữ phần cần thiết.
- **Timeline:** mỗi dòng gồm mốc thời gian, thao tác/lệnh thực tế đã chạy, kết quả quan sát. Dùng cùng múi giờ với metadata. Nếu sự cố qua ngày, ghi kèm ngày. Không thêm thao tác mà nguồn không nhắc tới.
- **Root Cause:** tách rõ **Đã xác nhận** và **Giả thuyết / Chưa biết**.
- **Resolution and Recovery:** các bước theo đúng thứ tự đã thực hiện, người/đội thực hiện, và **kết quả kiểm chứng sau xử lý** (dịch vụ đã hoạt động bình thường chưa, kiểm tra bằng cách nào). Nếu chưa kiểm chứng, ghi `chưa kiểm chứng`.
- **Follow-up:** điền đủ mọi dòng. Link tương đối tới Troubleshooting/Runbook/Commands vừa tạo; ticket; evidence an toàn; action item kèm người phụ trách và trạng thái (đề xuất hay đã triển khai).

## Bước 5: Troubleshooting (nếu cần)

Dùng `templates/troubleshooting.md`.

1. **Khái quát hóa.** Loại bỏ chi tiết riêng của lần đó: tên pod/node cụ thể, IP, mã khách hàng, mốc giờ. Giữ lại triệu chứng, cách kiểm tra, điều kiện nhận diện, hướng xử lý.
2. Investigation viết dưới dạng bước kiểm tra kèm kết quả **bình thường** và **bất thường**, link sang `commands/` khi có.
3. Phân biệt lệnh chỉ đọc với lệnh làm thay đổi hệ thống; lệnh thay đổi phải có điều kiện áp dụng, tác động, cách xác nhận.
4. Điền Escalation (điều kiện dừng và chuyển cấp) và mục Liên quan, kể cả link tới incident gốc.
5. Đặt tại `troubleshooting/<nhóm>/<tên-ngắn>.md` (chữ thường, gạch ngang; nhóm theo thư mục sẵn có như `kubernetes/`).
6. **Cập nhật file có sẵn:** chỉ thêm triệu chứng, nhánh kiểm tra hoặc link incident mới. Không ghi đè hay xóa nội dung cũ. Ưu tiên dùng công cụ chỉnh sửa cục bộ (edit/patch theo đoạn) nếu file dài để tránh làm mất nội dung cuối file. Nêu rõ trong báo cáo đã sửa chỗ nào.

## Bước 6: Runbook (nếu cần)

Dùng `templates/runbook.md`: metadata, 7 phần bắt buộc của guide 4.4 (giữ nguyên tên và thứ tự) và mục Liên quan.

Quy tắc: khái quát hóa như Bước 5; mỗi bước thực hiện có kết quả mong đợi; bước làm thay đổi hệ thống phải nêu tác động và phương án rollback; các trường như `Mức rủi ro`, `Cần phê duyệt` không tự đoán, hỏi người dùng hoặc ghi `chưa cập nhật`; không ghi bước mà nguồn chưa xác nhận đã chạy. **Vị trí: luôn `runbooks/<nhóm>/<tên-ngắn>.md`, không đặt file trực tiếp dưới `runbooks/`.**

1. Xác định `<nhóm>`: ưu tiên thư mục nhóm đã có trong `runbooks/`. Nếu chưa có, đặt theo tên thư mục service của `commands/` (`k8s`, `linux`, `redis`, `mysql`, `kafka`, `postgresql`, `vnpt-k8s`...) để thống nhất giữa các khu vực của repo.
2. **Tạo thư mục nhóm trước** nếu chưa tồn tại (ví dụ `runbooks/k8s/`), rồi mới tạo file runbook bên trong. Nếu không có nhóm nào phù hợp, hỏi người dùng thay vì đặt tạm ở thư mục gốc.
3. Link tương đối phải tính theo độ sâu mới: từ `runbooks/<nhóm>/x.md` lên gốc repo là `../../` (ví dụ `../../incidents/2026/INC-2026-002.md`, `../../troubleshooting/kubernetes/...`).
4. Link chéo hai chiều với Incident (và Troubleshooting nếu có).

## Bước 7: Commands (khi có lệnh đáng tái sử dụng)

Không chép mọi lệnh của sự cố vào repo. Chỉ thêm lệnh **có giá trị tái sử dụng** mà `commands/<service>/` chưa có.

1. **Bổ sung vào file chủ đề rộng đã có, không tạo file mới theo từng lệnh hay từng sự cố.** Liệt kê `commands/<service>/` rồi ánh xạ lệnh vào file chủ đề rộng gần nhất, và thêm một nhóm `##` mới theo tác vụ vào cuối file đó (ưu tiên dùng công cụ sửa cục bộ/append thay vì viết lại toàn bộ file nếu file dài). Ví dụ: OOM, RAM đầy, swap → `memory.md`; conntrack, DNS, cổng → `network.md`; inode, đầy đĩa → `disk.md`; service không khởi động → `systemd.md`. Việc chủ đề con (như OOM) chưa có trong file **không** phải lý do để tạo file mới. Chỉ tạo file mới khi thư mục chưa có file chủ đề rộng nào phù hợp (ví dụ service mới chưa có thư mục), và nêu lý do trong báo cáo cuối.
2. Bắt chước định dạng file hiện có: `#` tên chủ đề, các `##` **nhóm theo tác vụ** ("Tìm tiến trình dùng CPU cao"), khối lệnh ```bash, 1 đến 2 câu giải thích ngay dưới (ý nghĩa kết quả bình thường/bất thường, gói phụ thuộc). Không áp khuôn mục cố định nếu file hiện có không dùng.
3. Ghi rõ lệnh **chỉ đọc** hay **làm thay đổi hệ thống**. Với lệnh thay đổi hoặc phá hủy (`rm`, `delete`, `flush`, `restart`, `drain`...), bắt buộc nêu điều kiện áp dụng, tác động, cách xác nhận.
4. Chỉ chứa kiến thức chung, không chứa dữ liệu riêng của sự cố.
5. Link file command trong Troubleshooting/Runbook liên quan.

## Bước 8: Cập nhật README/index

Với mọi file mới, thêm mục vào README/index phù hợp (guide Section 5), ví dụ:
- `commands/<service>/README.md`
- `troubleshooting/README.md` và `troubleshooting/<nhóm>/README.md`
- `runbooks/README.md` (thêm nhóm mới nếu vừa tạo thư mục nhóm) và `runbooks/<nhóm>/README.md` (thêm runbook mới; nếu thư mục nhóm vừa được tạo thì tạo README tối thiểu cho nhóm đó)
- README gốc nếu repo có liệt kê ở đó

Theo cách các mục hiện có được trình bày. Nếu README cần thiết chưa tồn tại, tạo mục lục tối thiểu và báo người dùng. Với file chỉ được cập nhật (không phải file mới), không cần thêm mục.

## Bước 9: Che dữ liệu nhạy cảm và tự rà soát trước khi lưu

Thay thế bằng `<REDACTED>` (hoặc nhãn mô tả như `<DB_PASSWORD>`) các mục sau, ở **mọi file** bao gồm trích log và evidence:

- Mật khẩu, token, API key, header `Authorization`/`Bearer`, cookie/session, chuỗi JWT (`eyJ...`)
- Khối private key/certificate riêng
- Connection string có chứa thông tin đăng nhập
- Dữ liệu khách hàng: tên, email, số điện thoại, mã định danh, nội dung giao dịch
- IP/domain của khách hàng. IP, hostname nội bộ cần cho chẩn đoán có thể giữ nếu repo là nội bộ; nếu không chắc, hỏi người dùng.

Sau khi viết, rà soát lần cuối bằng checklist:

- [ ] Tên file và vị trí đúng quy ước; ID không trùng
- [ ] Incident đủ metadata và đủ mọi mục theo template; giá trị `Severity`, `Status`, `Môi trường` nằm trong enum của template
- [ ] Không có ô trống; thiếu dữ liệu đã ghi `chưa cập nhật`/`chưa xác định`
- [ ] Timeline cùng múi giờ với metadata; không có thao tác nào ngoài nguồn
- [ ] Root Cause phân biệt rõ đã xác nhận và giả thuyết (không nhầm nhận định chủ quan thành bằng chứng)
- [ ] Đã ra quyết định rõ cho Troubleshooting (tạo/cập nhật/không + lý do); nếu có bước kiểm tra đã chạy mà không tạo thì quay lại Bước 5
- [ ] Commands: đã bổ sung vào file chủ đề rộng có sẵn; không có file mới nào được tạo mà thiếu lý do
- [ ] Troubleshooting/Runbook đã khái quát hóa, đủ mục theo template/guide; không làm mất nội dung cũ khi cập nhật
- [ ] Mọi link tương đối trỏ tới file thực sự tồn tại; link hai chiều đã đặt
- [ ] README/index đã cập nhật
- [ ] Quét lại không còn secret, token, dữ liệu khách hàng

## Bước 10: Báo cáo cho người dùng

Trả lời ngắn gọn gồm: danh sách file đã tạo/sửa (đường dẫn); các trường còn `chưa cập nhật` cần người dùng bổ sung; các điểm đã che dữ liệu nhạy cảm; gợi ý postmortem nếu P0/P1; và nhắc `Closed` cần người dùng xác nhận.

Nếu `scripts/` có script xuất Excel (ví dụ `export_incidents.py`): hỏi người dùng có muốn chạy không. Chỉ chạy khi đồng ý, rồi báo kết quả. Nếu template metadata vừa đổi, nhắc kiểm tra script còn đọc đúng các cột.

## Ví dụ rút gọn

**Đầu vào (chat):**