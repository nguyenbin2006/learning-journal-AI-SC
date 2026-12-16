blocked_ips = [
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.30"
]

blocked_ips.append("192.168.1.40")
blocked_ips.insert(1,"192.168.1.50")
blocked_ips[0] = "192.168.1.100"
blocked_ips.remove("192.168.1.20")
x = blocked_ips.pop(3)

print(x)
print(blocked_ips)