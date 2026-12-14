# Bài 3 – Simple Calculator

# Yêu cầu:
# - Nhập hai số thực.
# - Tính tổng.
# - Tính hiệu.
# - Tính tích.
# - Tính thương (nếu số thứ hai khác 0).
print("Nhập vào 2 số thực a và b")
a = float(input("Nhập vào số thực a: "))
b = float(input("Nhập vào số thực b: "))
tong = a+b
hieu = a-b
tich = a*b
if b!=0:
    thuong = a/b
else:
    thuong = "ko thể chia cho 0"

print(f"Tổng của a và b là: {tong}")
print(f"Hiệu của a và b là: {hieu}")
print(f"Tích của a và b là: {tich}")
print(f"Thương của a và b là: {thuong}")