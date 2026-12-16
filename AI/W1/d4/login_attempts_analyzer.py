# Yêu cầu:
# - Sử dụng vòng lặp for để duyệt List.
# - Tính tổng số lần đăng nhập thất bại bằng Accumulator, không sử dụng sum().
# - Đếm số tài khoản có từ 3 lần đăng nhập thất bại trở lên.
# - Tạo List suspicious_attempts chứa các giá trị từ 3 trở lên.
# - In toàn bộ kết quả.

failed_attempts = [0, 3, 1, 7, 2, 5, 0, 4]
count_failed = 0
count_failed_more_than_3 = 0
suspicious_attempts = []
for attempt in failed_attempts:
    count_failed += attempt
    if attempt >= 3:
        count_failed_more_than_3 += 1
        suspicious_attempts.append(attempt)
print(f"Total failed attempts: {count_failed}")
print(f"Suspicious account:{count_failed_more_than_3}")
print(f"Suspicious attempts: {suspicious_attempts}")