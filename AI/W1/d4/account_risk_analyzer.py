# - Duyệt Dictionary bằng items().
# - Tính tổng số lần đăng nhập thất bại bằng Accumulator, không dùng sum().
# - Đếm số tài khoản có từ 3 lần thất bại trở lên.
# - Tạo Dictionary suspicious_accounts chứa các tài khoản thỏa mãn điều kiện.
# - Kiểm tra tài khoản admin có tồn tại không bằng Membership.
# - In toàn bộ kết quả.

login_attempts = {
    "admin": 6,
    "guest": 0,
    "user01": 3,
    "user02": 1,
    "user03": 8,
    "user04": 2
}
total_fail = 0
accounts_fail_over_3 = 0
suspicious_accounts = {}
for account, attempts in login_attempts.items():
    total_fail += attempts
    if attempts >=3:
        accounts_fail_over_3 += 1
        suspicious_accounts[account] = attempts

print(f"Total accounts: {len(login_attempts)}")
print(f"Total failed attempts: {total_fail}")
print(f"Suspicious accounts:{accounts_fail_over_3}")
print(f"Suspicious details: {suspicious_accounts}")
print(f"Admin exists: {'admin' in login_attempts}")