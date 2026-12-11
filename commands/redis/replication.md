# Redis Replication

## Kiểm tra vai trò và trạng thái đồng bộ

```bash
redis-cli INFO replication
redis-cli ROLE
```

`[ĐỌC]` Kiểm tra `role` (`master` hoặc `slave`/`replica`), trạng thái liên kết `master_link_status:up` trên replica và `connected_slaves` trên master. Nếu `master_link_status:down`, kiểm tra kết nối mạng, xác thực và log Redis.
