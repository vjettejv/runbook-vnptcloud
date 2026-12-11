# Redis Memory Commands

Các câu lệnh kiểm tra và xử lý bộ nhớ trên Redis (`maxmemory`, OOM).

## 1. Kiểm tra mức sử dụng bộ nhớ (`INFO memory`)

- **Mục đích sử dụng:** Xem dung lượng RAM Redis đang dùng (`used_memory_human`), ngưỡng giới hạn (`maxmemory_human`) và tỷ lệ phân mảnh bộ nhớ.
- **Câu lệnh và tham số:**
  ```bash
  redis-cli INFO memory
  ```
- **Ý nghĩa kết quả:**
  - *Bình thường:* `used_memory` thấp hơn `maxmemory` (thường <80%), `mem_fragmentation_ratio` quanh mức `1.0 - 1.5`.
  - *Bất thường:* `used_memory` chạm `maxmemory`, gây lỗi `OOM command not allowed when used memory > 'maxmemory'`.
- **Ví dụ áp dụng thực tế:** Dùng ngay khi nhận alert `Redis OOM` hoặc `RedisMemoryHigh` trên `redis-prod-01`.
- **Mức độ rủi ro và lưu ý:** **An toàn (Chỉ đọc)** — không ảnh hưởng tới hiệu năng hoặc dữ liệu Redis.

---

## 2. Tìm key chiếm nhiều dung lượng (`--bigkeys`)

- **Mục đích sử dụng:** Quét toàn bộ keyspace để tìm các key có kích thước lớn nhất theo từng kiểu dữ liệu.
- **Câu lệnh và tham số:**
  ```bash
  redis-cli --bigkeys
  ```
- **Ý nghĩa kết quả:** Liệt kê số lượng key, kích thước trung bình và key lớn nhất ở cuối output.
- **Ví dụ áp dụng thực tế:** Dùng để khoanh vùng loại key nào đang gây đầy RAM.
- **Mức độ rủi ro và lưu ý:** **Thấp (Chỉ đọc)** — dùng `SCAN` nội bộ nên ít block, nhưng trên instance có hàng chục triệu key có thể làm tăng nhẹ CPU/network. Tránh dùng `KEYS *` trên Prod.

---

## 3. Tăng `maxmemory` tạm thời (`CONFIG SET`)

- **Mục đích sử dụng:** Mở rộng giới hạn RAM của Redis ngay lập tức mà không cần restart service.
- **Câu lệnh và tham số:**
  ```bash
  redis-cli CONFIG SET maxmemory 24gb
  ```
- **Ý nghĩa kết quả:** Trả về `OK` nếu áp dụng thành công.
- **Ví dụ áp dụng thực tế:** Khi `used_memory` chạm `16GB` và server vẫn còn dư RAM vật lý, tăng tạm lên `24GB` để khôi phục lệnh ghi.
- **Mức độ rủi ro và lưu ý:** **Trung bình (Thay đổi cấu hình runtime)** — Chỉ tăng khi đã kiểm tra RAM vật lý của OS còn đủ. Cần chạy thêm `redis-cli CONFIG REWRITE` nếu muốn lưu vĩnh viễn vào `redis.conf`.

---

## 4. Xóa key không đồng bộ (`UNLINK`)

- **Mục đích sử dụng:** Xóa key cache cũ/không cần thiết để giải phóng RAM.
- **Câu lệnh và tham số:**
  ```bash
  redis-cli UNLINK <key_1> <key_2>
  ```
- **Ý nghĩa kết quả:** Trả về số lượng key đã được đưa vào hàng đợi xóa.
- **Ví dụ áp dụng thực tế:** Xóa các key cache lớn sau khi đã xác nhận an toàn.
- **Mức độ rủi ro và lưu ý:** **Cao (Xóa dữ liệu)** — Ưu tiên `UNLINK` thay vì `DEL` vì `UNLINK` giải phóng bộ nhớ ở background thread, tránh block Redis với các key lớn.
