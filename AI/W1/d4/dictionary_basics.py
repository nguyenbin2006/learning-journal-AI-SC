# Yêu cầu:
# - Thêm tài khoản user02 với 0 lần đăng nhập thất bại.
# - Cập nhật số lần thất bại của admin thành 4.
# - Xóa tài khoản guest bằng pop() và in giá trị vừa xóa.
# - Truy cập tài khoản user99 bằng get(), trả về 0 nếu không tồn tại.
# - In Dictionary cuối cùng.

login_attempts = {
    "admin": 3,
    "guest": 1,
    "user01": 5
}
login_attempts["user02"] = 0
login_attempts["admin"] = 4
remove_guest = login_attempts.pop("guest")
login_attempts.get("user99", 0)

print(remove_guest)
print(login_attempts)