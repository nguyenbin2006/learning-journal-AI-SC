# Yêu cầu:
# - Hàm check_risk() nhận hai Parameter.
# - Không phụ thuộc vào biến toàn cục bên trong hàm.
# - Sử dụng return để trả về kết quả.
# - Kiểm thử với hai cặp Argument: (7, 5) và (2, 5).



def check_risk(failed_attempts, threshold):
    if failed_attempts >= threshold:
        return "HIGH"
    else:
        return "LOW"


print(check_risk(7,5))
print(check_risk(2,5))