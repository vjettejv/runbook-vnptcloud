# Kubernetes Node DiskPressure Commands

Các câu lệnh kiểm tra và giải phóng dung lượng trên Kubernetes Worker Node sử dụng `containerd`.

## 1. Cô lập và mở lại node (`cordon` / `uncordon`)

- **Mục đích sử dụng:** Ngăn Kubernetes schedule thêm Pod mới lên node đang gặp sự cố (`cordon`) và mở lại sau khi xử lý xong (`uncordon`).
- **Câu lệnh và tham số:**
  ```bash
  kubectl cordon <node-name>
  kubectl uncordon <node-name>
  ```
- **Ý nghĩa kết quả:** Node chuyển sang trạng thái `SchedulingDisabled` khi cordon, và `Ready` bình thường khi uncordon.
- **Ví dụ áp dụng thực tế:** `kubectl cordon worker-07` trước khi dọn disk và `kubectl uncordon worker-07` sau khi `DiskPressure=False`.
- **Mức độ rủi ro và lưu ý:** **Thấp** — `cordon` không làm gián đoạn các Pod đang chạy trên node, chỉ chặn Pod mới.

---

## 2. Dọn image container không sử dụng (`crictl rmi --prune`)

- **Mục đích sử dụng:** Xóa toàn bộ container image không còn được container nào tham chiếu trên node để giải phóng dung lượng `/var/lib/containerd`.
- **Câu lệnh và tham số:**
  ```bash
  crictl rmi --prune
  ```
- **Ý nghĩa kết quả:** In ra danh sách các image đã bị xóa và giải phóng dung lượng ổ đĩa.
- **Ví dụ áp dụng thực tế:** Chạy trên `worker-07` giúp giảm dung lượng `/var/lib/containerd` từ `96%` xuống `61%`.
- **Mức độ rủi ro và lưu ý:** **Trung bình** — Không ảnh hưởng đến container đang chạy, nhưng các Pod mới sau này nếu cần lại image cũ sẽ phải pull lại từ registry.
