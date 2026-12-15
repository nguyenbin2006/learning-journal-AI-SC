# Exercise 3 – Bảng cửu chương
# Yêu cầu:
# - Nhập một số nguyên từ bàn phím.
# - Sử dụng for và range().
# - In bảng cửu chương từ 1 đến 10.

n = int(input("Nhập một số nguyên: "))
for i in range (1,11):
    print(f"Bảng cửu chương của {n} là:")
    print(f"{n}x{i}={n*i}")