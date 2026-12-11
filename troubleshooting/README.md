# Troubleshooting

Khu vực này lưu các lỗi thường gặp, triệu chứng, nguyên nhân và quy trình chẩn đoán có thể tái sử dụng. Mỗi lỗi hoặc nhóm lỗi có chung quy trình được quản lý trong một file Markdown riêng.

## Danh mục

- [Kubernetes](./kubernetes/README.md) — hướng dẫn chẩn đoán lỗi Kubernetes.
- [Linux](./linux/README.md) — hướng dẫn chẩn đoán lỗi hệ điều hành Linux.
- [PostgreSQL](./postgresql/README.md) — hướng dẫn chẩn đoán lỗi PostgreSQL.

## Tạo tài liệu mới

Sao chép [mẫu troubleshooting](../templates/troubleshooting.md) vào thư mục chủ đề phù hợp. Ghi rõ Environment, bằng chứng điều tra và cách xác nhận kết quả; không ghi secret, token, mật khẩu, private key hoặc dữ liệu khách hàng nhạy cảm.

Sự cố thực tế theo từng lần xảy ra được ghi riêng trong [incidents](../incidents/), không dùng làm trang hướng dẫn lỗi thường gặp.
