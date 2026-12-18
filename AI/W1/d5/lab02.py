# Yêu cầu: 
# - Giữ nguyên tên hàm check_number(number).
# - Thay print() bên trong hàm bằng return.
# - Gọi hàm với ba đối số 10, -5, 0.
# - Lưu ba kết quả vào ba biến riêng biệt.
# - In kết quả từ bên ngoài hàm.

def check_number(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"

result1 = check_number(10)  
result2 = check_number(-5)  
result3 = check_number(0)    

print(result1)
print(result2)
print(result3)