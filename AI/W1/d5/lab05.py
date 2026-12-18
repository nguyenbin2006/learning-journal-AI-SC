# Yêu cầu
# Viết ba hàm sau:
# Function
# calculate_total(scores)	Tính tổng điểm
# calculate_average(scores)	Tính điểm trung bình
# count_pass_fail(scores)	Đếm số người đạt và không đạt
# Quy ước điểm từ 50 trở lên là đạt, dưới 50 là không đạt.

def calculate_total(scores):
    """Calculate the total score from a list of scores."""
    total = 0
    for score in scores:
        total += score
    return total

def calculate_average(scores):
    """Calculate the average score from a list of scores."""
    if len(scores) == 0:
        return None
    average = calculate_total(scores) / len(scores)
    return average


def count_pass_fail(scores):
    """Count the number of passing and failing scores from a list of scores."""
    pass_count = 0
    fail_count = 0
    for score in scores:
        if score >= 50:
            pass_count += 1
        else:
            fail_count += 1
    result = {"passed": pass_count, "failed": fail_count}
    return result
 
scores = [65, 80, 90, 45, 75, 100, 30]
result = count_pass_fail(scores)
print(f"Total: {calculate_total(scores)}")
print(f"Average: {calculate_average(scores)}")
print(f"Passed: {result['passed']}")
print(f"Failed: {result['failed']}")