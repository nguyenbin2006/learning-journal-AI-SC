# ===== MINI CALCULATOR =====
# 1. Addition (+)
# 2. Subtraction (-)
# 3. Multiplication (*)
# 4. Division (/)
# 0. Exit
# ===========================

while True:
    print("===== MINI CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("0. Exit")

    choice = input("Nhập lựa chọn: ")
    if choice in ['1', '2', '3', '4']:
        a = float(input("Nhập số thứ nhất: "))
        b = float(input("Nhập số thứ hai: "))

    if choice == '0':
        print("Thoát chương trình.")
        break
    elif choice == '1':
        print("Bạn đã chọn phép cộng.")
        total = a + b
        print(f"Kết quả: {a} + {b} = {total}")
    elif choice == '2':
        print("Bạn đã chọn phép trừ.")
        total = a - b
        print(f"Kết quả: {a} - {b} = {total}")
    elif choice == '3':
        print("Bạn đã chọn phép nhân.")
        total = a * b
        print(f"Kết quả: {a} * {b} = {total}")
    elif choice == '4':
        print("Bạn đã chọn phép chia.")
        if b != 0:
            total = a / b
            print(f"Kết quả: {a} / {b} = {total}")
        else:
            print("Lỗi: Không thể chia cho 0.")
    else:
        print("Lựa chọn không hợp lệ.")
        continue
print("Kết thúc chương trình.")