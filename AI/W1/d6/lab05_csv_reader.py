# Yêu cầu:
# Đọc CSV bằng csv.reader().
# [ ] Bỏ qua Header bằng next().
# [ ] Đếm tổng số tài khoản.
# [ ] Tính tổng số lần đăng nhập thất bại.
# [ ] Tính trung bình số lần đăng nhập thất bại.
# [ ] Đếm số tài khoản bị khóa (locked).
# [ ] Đếm tài khoản rủi ro cao (failed_attempts >= 5).

import csv

with open("accounts.csv", "r") as file:
    reader = csv.reader(file)
    next(reader,None) # Bỏ qua Header, đồng thời tránh lỗi StopIteration nếu file rỗng
    count_accounts = 0
    total_failed_attempts = 0
    average_failed_attempts = 0
    count_locked_accounts = 0
    count_high_risk_accounts = 0

    for row in reader:
        count_accounts += 1
        failed_attempts = int(row[1])
        total_failed_attempts += failed_attempts
        average_failed_attempts = (
            total_failed_attempts/count_accounts
            if count_accounts > 0 else 0)

        locked_accounts = row[2] == "locked"
        if locked_accounts: 
            count_locked_accounts += 1

        if failed_attempts >= 5:
            count_high_risk_accounts += 1

    print("Total accounts:", count_accounts)
    print("Total failed attempts:", total_failed_attempts)
    print("Average failed attempts:", average_failed_attempts)
    print("Locked accounts:", count_locked_accounts)
    print("High risk accounts:", count_high_risk_accounts)