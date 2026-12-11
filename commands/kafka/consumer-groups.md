# Kafka Consumer Groups

## Liệt kê và kiểm tra Consumer Lag

```bash
kafka-consumer-groups.sh --bootstrap-server <broker:9092> --list
kafka-consumer-groups.sh --bootstrap-server <broker:9092> --describe --group <group-id>
```

`[ĐỌC]` Chú ý cột `CURRENT-OFFSET`, `LOG-END-OFFSET` và `LAG`. `LAG` tăng liên tục cho thấy consumer xử lý không kịp hoặc đã dừng tiêu thụ.

## Reset offset cho Consumer Group (khi được phép)

```bash
kafka-consumer-groups.sh --bootstrap-server <broker:9092> --group <group-id> --topic <topic> --reset-offsets --to-latest --dry-run
kafka-consumer-groups.sh --bootstrap-server <broker:9092> --group <group-id> --topic <topic> --reset-offsets --to-latest --execute
```

`[THAY ĐỔI]` Chỉ chạy khi mọi consumer trong group đã dừng (`INACTIVE`) và được App Owner phê duyệt vì `--to-latest` sẽ bỏ qua các message đang tồn đọng. Luôn chạy `--dry-run` trước khi `--execute`.
