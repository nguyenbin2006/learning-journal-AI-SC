# Bài 2 – Age Calculator

# Yêu cầu:
# - Nhập năm sinh.
# - Tính tuổi theo năm 2026.
# - In kết quả.

year_of_birth = int(input("Nhập năm sinh của bạn: "))
if year_of_birth > 2026:
    print("Năm sinh không hợp lệ. Vui lòng nhập năm sinh nhỏ hơn hoặc bằng 2026.")
else:
    year_to_calculate = 2026
age = year_to_calculate - year_of_birth

print(f"Tuổi của bạn là: {age}")