# Yêu cầu:
# Sử dụng if, elif, else.
# [ ] Sử dụng For Loop để duyệt Dictionary.
# [ ] Cả hai hàm đều sử dụng return.
# [ ] Cả hai hàm đều có Docstring.
# [ ] analyze_accounts() phải gọi classify_risk().
# [ ] Không phụ thuộc vào biến toàn cục.
# [ ] Xử lý được Dictionary rỗng.


def analyze_accounts(accounts):
    """Analyze the risk level of all accounts."""
    result = {}
    for account, attempts in accounts.items():
        risk_level = classify_risk(attempts)
        result[account] = risk_level
    return result

def classify_risk(attempts):
    """Classify login risk based on failed attempts."""
    if attempts >= 5:
        return "HIGH"
    elif attempts < 3:
        return "LOW"
    else:
        return "MEDIUM"

accounts = {
    "admin": 7,
    "user01": 2,
    "user02": 4,
    "guest": 0
}

print(analyze_accounts(accounts))
