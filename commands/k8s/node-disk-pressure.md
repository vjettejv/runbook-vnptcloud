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

---

## 3. Kiểm tra nhanh condition `DiskPressure` (`jsonpath`)

- **Mục đích sử dụng:** Kiểm tra nhanh trạng thái `DiskPressure` (`True` / `False`) của một node mà không cần đọc toàn bộ output `describe node`.
- **Câu lệnh và tham số:**
  ```bash
  kubectl get node <node-name> -o jsonpath='{.status.conditions[?(@.type=="DiskPressure")].status}'
  ```
- **Ý nghĩa kết quả:** Trả về `False` khi node đã hết áp lực ổ đĩa; `True` khi vẫn đang bị `DiskPressure`.
- **Mức độ rủi ro và lưu ý:** **An toàn (Chỉ đọc)**.

---

## 4. Liệt kê và xóa Pod `Evicted` trên một node

- **Mục đích sử dụng:** Tìm và dọn dẹp các Pod bị `Evicted` trên node sau khi đã xử lý xong `DiskPressure`.
- **Câu lệnh và tham số:**
  ```bash
  kubectl get pods -A --field-selector spec.nodeName=<node-name> | grep Evicted
  kubectl delete pod <pod-name> -n <namespace>
  ```
- **Ý nghĩa kết quả:** Xóa các bản ghi Pod đã chết để danh sách Pod sạch sẽ.
- **Mức độ rủi ro và lưu ý:** **Thấp (Thay đổi)** — Chỉ xóa các Pod ở trạng thái `Evicted` sau khi đã kiểm tra nguyên nhân và xác nhận Pod mới đã chạy thay thế.
