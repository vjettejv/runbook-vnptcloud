# Linux troubleshooting

Trang này liệt kê hướng dẫn chẩn đoán lỗi hệ điều hành Linux. Tài liệu mới dùng [mẫu troubleshooting](../../templates/troubleshooting.md); sự cố thực tế theo từng lần xảy ra được ghi trong [incidents](../../incidents/).

## Hướng dẫn chẩn đoán

- [HostOutOfMemory & OOM Killer](./host-oom-killer.md) — hết RAM/Swap khiến kernel OOM Killer chấm dứt tiến trình.

## Incident tham khảo

- [INC-2026-006: HostOutOfMemory trên app-vm-03](../../incidents/2026/INC-2026-006.md) — `report-service` chiếm RAM khiến `api-gateway` bị OOM kill.
