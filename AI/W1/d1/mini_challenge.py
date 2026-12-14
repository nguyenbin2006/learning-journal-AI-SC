# 5.Mini Challenge
# Yêu cầu: Viết lại Bài 5 – Security Information phiên bản hoàn chỉnh hơn.
# Chương trình phải đáp ứng:
# 1. Nhập username.
# 2. Nhập số lần đăng nhập thất bại (số nguyên).
# 3. Nhập trạng thái tài khoản True hoặc False.
# 4. Nếu nhập False, kết quả phải là Boolean False.
# 5. Nếu nhập True, kết quả phải là Boolean True.
# 6. Nếu nhập abc hoặc một giá trị khác, thông báo dữ liệu không hợp lệ.
# 7. In giá trị và kiểu dữ liệu của từng biến.
# Gợi ý: Bạn có thể dùng if/elif/else, strip(), lower().

print("Nhập thông tin bảo mật của bạn")
name = input("Nhập tên của bạn: ")
fail = int(input("Nhập số lần đăng nhập thất bại: "))
status_input = input("Nhập trạng thái(True/False): ").strip().lower()
if status_input == "true":
    trang_thai = True
elif status_input == "false":
    trang_thai = False
else:
    print("Dữ liệu không hợp lệ. Vui lòng nhập True hoặc False.")
    trang_thai = None

print("Thông tin của bạn")
print(f"Tên của bạn: {name}")
print(f"Số lần đăng nhập thất bại: {fail}")
print(f"Trạng thái tài khoản: {trang_thai}")
print(f"Kiểu dữ liệu của tên: {type(name)}")
print(f"Kiểu dữ liệu của số lần đăng nhập thất bại: {type(fail)}")
print(f"Kiểu dữ liệu của trạng thái tài khoản: {type(trang_thai)}")