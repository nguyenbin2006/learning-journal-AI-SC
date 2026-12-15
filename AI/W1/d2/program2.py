# Exercise 2 – Tính tổng từ 1 đến n
# Yêu cầu:
# - Nhập số nguyên n từ bàn phím.
# - Sử dụng for và range().
# - Tính tổng từ 1 đến n.
# Ví dụ:Input: 5 ,Output: 15

n = int(input("Nhập số nguyên n:"))
tong = 0
for i in range(1, n + 1):
    tong += i
print(f"Tổng từ 1 đến {n} là: {tong}")