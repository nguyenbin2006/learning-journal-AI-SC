# Yêu cầu:
# Đếm tổng số lần đăng nhập thất bại.
# [ ] Đếm số địa chỉ IP khác nhau.
# [ ] Tạo Dictionary ip_frequency để thống kê tần suất.
# [ ] Tạo Dictionary suspicious_ips chứa các IP xuất hiện từ 3 lần trở lên.
# [ ] In toàn bộ kết quả.

failed_ips = [
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.10",
    "192.168.1.30",
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.40"
]

total_fail = len(failed_ips)
ip_frequency = {}
suspicious_ips = {}
for ip in failed_ips:
    ip_frequency[ip] = ip_frequency.get(ip, 0) + 1
    if ip_frequency[ip] >= 3:
        suspicious_ips[ip] = ip_frequency[ip]

print(f"Total failed attempts: {total_fail}")
print(f"Unique IPs: {len(ip_frequency)}")
print(f"IP frequency: {ip_frequency}")
print(f"Suspicious IPs: {suspicious_ips}")