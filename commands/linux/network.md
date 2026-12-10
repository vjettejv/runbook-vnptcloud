# Network

## Interface, địa chỉ IP và route

```bash
ip -br address
ip route
ip route get 1.1.1.1
```

Hiển thị interface/IP dạng gọn, bảng route và interface/next hop được chọn để đi tới địa chỉ đích.

## Cổng đang lắng nghe và kết nối

```bash
ss -lntup
ss -ant
```

`ss -lntup` liệt kê cổng TCP/UDP đang lắng nghe cùng PID/process nếu có quyền; `ss -ant` liệt kê socket TCP.

```bash
sudo lsof -i -P -n
```

Xem tiến trình và cổng mạng đang sử dụng; dùng quyền `sudo` khi cần thông tin đầy đủ.

## Kiểm tra kết nối

```bash
ping -c 4 1.1.1.1
curl -I --max-time 5 https://example.com
```

`ping` kiểm tra khả năng tới đích qua ICMP (có thể bị chặn); `curl` kiểm tra kết nối HTTP(S) và header phản hồi.

## Kiểm tra DNS

```bash
getent hosts example.com
resolvectl status
```

`getent` truy vấn theo cấu hình resolver của hệ thống; `resolvectl` hiển thị trạng thái DNS trên máy dùng `systemd-resolved`.

```bash
dig example.com
dig @1.1.1.1 example.com
```

Truy vấn DNS mặc định hoặc chỉ định DNS server (cần `dig`, thường thuộc gói `dnsutils`/`bind-utils`).
