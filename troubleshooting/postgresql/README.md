# PostgreSQL troubleshooting

Trang này liệt kê hướng dẫn chẩn đoán lỗi PostgreSQL. Tài liệu mới dùng [mẫu troubleshooting](../../templates/troubleshooting.md); sự cố thực tế theo từng lần xảy ra được ghi trong [incidents](../../incidents/).

## Hướng dẫn chẩn đoán

- [PostgresTooManyConnections](./too-many-connections.md) — đầy `max_connections` do nhiều session `idle in transaction`.
- [Nghẽn Lock trên PostgreSQL](./lock-contention.md) — `active | Lock` tăng cao do query giữ lock lâu.

## Incident tham khảo

- [INC-2026-007: PostgresTooManyConnections trên pg-prod-01](../../incidents/2026/INC-2026-007.md) — `payment-api` giữ `158` session `idle in transaction`.
- [INC-2026-009: HighDBConnectionUsage trên prod-order-db](../../incidents/2026/INC-2026-009.md) — `UPDATE orders` giữ lock làm `142` session chờ.
