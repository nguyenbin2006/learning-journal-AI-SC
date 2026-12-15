# Security Log Analyzer
# Cho dữ liệu:
# failed_logins = [2, 7, 1, 9, 3, 6, 4, 10]
# Yêu cầu:
# 1. Duyệt danh sách bằng for.
# 2. In các giá trị lớn hơn hoặc bằng 5.
# 3. Đếm số tài khoản có từ 5 lần đăng nhập thất bại trở lên.
# 4. In tổng số tài khoản cần cảnh báo.

failed_logins = [2, 7, 1, 9, 3, 6, 4, 10]
failed_count = 0
for attemps in failed_logins:
    if attemps >= 5:
        failed_count += 1
        print(f"Cảnh báo: Tài khoản có {attemps} lần đăng nhập thất bại.")
print(f"Tổng số tài khoản cần cảnh báo là {failed_count}")