# Bài 5 – Security Information
# Yêu cầu:
# - Nhập username.
# - Nhập số lần đăng nhập thất bại.
# - Nhập trạng thái tài khoản (True/False).
# - Hiển thị thông tin và kiểu dữ liệu của từng biến.

print("Nhập thông tin bảo mật của bạn")
name = input("Nhập username: ")
fail = int(input("Số lần đăng nhập thất bại: "))
status_input = input("Trạng thái (True/False):")
trang_thai  = status_input.strip().lower() == "true"

print("Thông tin bảo mật của bạn")
print(f"Username: {name}")
print(f"Số lần đăng nhập thất bại: {fail}")
print(f"Trạng thái tài khoản: {trang_thai}")

print(type(name))
print(type(fail))
print(type(trang_thai))