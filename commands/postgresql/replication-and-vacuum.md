# PostgreSQL Replication & Vacuum

## Kiểm tra trạng thái Replication (trên Primary)

```sql
SELECT client_addr, state, sent_lsn, write_lsn, flush_lsn, replay_lsn,
       pg_wal_lsn_diff(sent_lsn, replay_lsn) AS replay_lag_bytes
FROM pg_stat_replication;
```

`[ĐỌC]` Bình thường `state = 'streaming'` và `replay_lag_bytes` nhỏ/tiến dần về 0. Lag tăng liên tục cho thấy replica không theo kịp hoặc mạng/disk replica bị nghẽn.

## Kiểm tra bảng có nhiều Dead Tuples (cần Vacuum)

```sql
SELECT relname, n_live_tup, n_dead_tup, last_autovacuum
FROM pg_stat_user_tables
ORDER BY n_dead_tup DESC
LIMIT 20;
```

`[ĐỌC]` `n_dead_tup` quá cao so với `n_live_tup` cho thấy bảng bị bloat hoặc `autovacuum` đang bị nghẽn bởi transaction treo lâu.
