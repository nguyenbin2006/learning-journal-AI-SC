# Hãy tự viết chương trình:
# - Có danh sách failed_logins = [2, 7, 1, 9, 3, 6].
# - Duyệt qua danh sách bằng for.
# - Nếu số lần đăng nhập thất bại từ 5 trở lên, in ra cảnh báo.
# - Đếm tổng số tài khoản cần cảnh báo.

failed_logins = [2, 7, 1, 9, 3, 6, 5]
count = 0
for attemps in failed_logins:
    if attemps >= 5:
        count += 1
        print(f"Cảnh báo: Tài khoản có {attemps} lần đăng nhập thất bại.")
print(f"Tổng số tài khoản cần cảnh báo: {count}")