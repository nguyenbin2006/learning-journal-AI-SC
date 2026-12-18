# yêu cầu:
# - Giữ nguyên logic hàm check_risk().
# - Viết Multi-line Docstring bằng tiếng Anh.
# - Có đầy đủ Description, Args và Returns.
# - Kiểm thử với (7, 5) và (2, 5).
# - Sử dụng print(check_risk.__doc__) để kiểm tra tài liệu của hàm.

def check_risk(failed_attempts, threshold):
    """Description:
    Checks the risk level based on the number of failed attempts and a specified threshold.

    Args:
        failed_attempts (int): The number of failed attempts.
        threshold (int): The threshold for determining the risk level.
    Returns:
        str: The risk level ("HIGH" or "LOW").
    """

    if failed_attempts >= threshold:
        return "HIGH"
    else:
        return "LOW"


print(check_risk(7,5))
print(check_risk(2,5))
print(check_risk.__doc__)