# Viết một hàm có tên check_number(number) đáp ứng các yêu cầu:
# - Nếu số dương, in Positive.
# - Nếu số âm, in Negative.
# - Nếu bằng 0, in Zero.

def check_number(number):
    if number > 0:
        print("Positive")
    elif number < 0:
        print("Negative")
    else:
        print("Zero")

check_number(5)    # Output: Positive
check_number(-3)   # Output: Negative
check_number(0)    # Output: Zero