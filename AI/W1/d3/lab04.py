# 5.1. Bài toán thực tế
# Giả sử bạn đang xây dựng một chương trình mô phỏng đăng nhập với các yêu cầu:
# - Mật khẩu đúng là admin123.
# - Người dùng được nhập mật khẩu tối đa 3 lần.
# - Nếu nhập đúng, thông báo đăng nhập thành công và thoát vòng lặp.
# - Nếu nhập sai, thông báo số lượt còn lại.
# - Nếu nhập sai cả 3 lần, thông báo tài khoản bị khóa trong chương trình mô phỏng.

correct_password = "admin123"
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    password = input("Nhập mật khẩu: ")
    if password == correct_password:
         print("Đăng nhập thành công!")
         break
    else :
         attempts += 1
         attempts_left = max_attempts - attempts
         print(f"Mật khẩu sai. Bạn còn {attempts_left} lượt thử.")
    if attempts == max_attempts:
        print("Tài khoản bị khóa. Vui lòng thử lại sau.")
print("Kết thúc chương trình.")