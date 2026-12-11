# Kafka Topics

## Liệt kê và xem chi tiết Topic

```bash
kafka-topics.sh --bootstrap-server <broker:9092> --list
kafka-topics.sh --bootstrap-server <broker:9092> --describe --topic <topic>
```

`[ĐỌC]` Kiểm tra số lượng partition, replication factor, leader và danh sách `ISR` (In-Sync Replicas) của từng partition.

## Tìm partition mất đồng bộ hoặc thiếu Leader

```bash
kafka-topics.sh --bootstrap-server <broker:9092> --describe --under-replicated-partitions
kafka-topics.sh --bootstrap-server <broker:9092> --describe --unavailable-partitions
```

`[ĐỌC]` Bình thường cả hai lệnh đều không trả về kết quả. Nếu có output nghĩa là broker/replica đang gặp sự cố đồng bộ hoặc mất leader.
