# yêu cầu:
# [ ] Đọc CSV bằng csv.DictReader().
# [ ] Đếm tổng số tài khoản.
# [ ] Tính tổng và trung bình failed_attempts.
# [ ] Đếm số tài khoản bị khóa.
# [ ] Đếm số tài khoản rủi ro cao (>= 5).
# [ ] Lưu username của các tài khoản rủi ro cao vào List.
# [ ] Ghi kết quả thống kê vào security_report.txt bằng with open().

import csv

with open("accounts.csv", "r") as file:
    reader = csv.DictReader(file)
    total_accounts = 0
    total_failed_attempts = 0
    average_failed_attempts = 0
    count_locked_accounts = 0
    count_high_risk_accounts = 0
    high_risk_usernames = []

    for row in reader:
        total_accounts += 1
        failed_attempts = int(row["failed_attempts"])
        total_failed_attempts += failed_attempts

        locked_accounts = row["status"] == "locked"
        if locked_accounts:
            count_locked_accounts += 1

        if failed_attempts >= 5:
            count_high_risk_accounts += 1
            high_risk_usernames.append(row["username"])
            
    average_failed_attempts = (
        total_failed_attempts / total_accounts
        if total_accounts > 0 else 0)

with open("security_report.txt", "w") as file:
    file.write(f"Total accounts: {total_accounts}\n")
    file.write(f"Total failed attempts: {total_failed_attempts}\n")
    file.write(f"Average failed attempts: {average_failed_attempts}\n")
    file.write(f"Locked accounts: {count_locked_accounts}\n")
    file.write(f"High risk accounts: {count_high_risk_accounts}\n")
    file.write(f"High risk usernames: {high_risk_usernames}\n")
print("Đã lưu file 'security_report.txt' thành công.")