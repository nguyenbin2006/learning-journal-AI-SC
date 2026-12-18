# Yêu cầu:
# [ ] Không sử dụng hàm có sẵn sum(), max(), min().
# [ ] Không sử dụng thư viện bên ngoài.
# [ ] Cả năm hàm đều có Docstring.
# [ ] Cả năm hàm đều sử dụng return.
# [ ] calculate_average() phải gọi calculate_sum().
# [ ] Không phụ thuộc vào biến toàn cục.
# [ ] Xử lý được danh sách rỗng.
# [ ] count_even_odd() trả về Dictionary.

def calculate_sum(numbers):
    """Calculate the sum of all numbers."""
    total = 0 
    for number in numbers:
        total += number
    return total

def calculate_average(numbers):
    """Calculate the average of all numbers."""
    if len(numbers) == 0:
        return None
    return calculate_sum(numbers)/len(numbers)

def find_max(numbers):
    """Find the maximum number."""
    if len(numbers) == 0:
        return None
    max_number = numbers[0]
    for number in numbers:
        if number > max_number:
            max_number = number
    return max_number

def find_min(numbers):
    """Find the minimum number."""
    if len(numbers) == 0:
        return None
    min_number = numbers[0]
    for number in numbers:
        if number < min_number:
                min_number = number
    return min_number

def count_even_odd(numbers):
    """Count even and odd numbers."""
    even_count = 0
    odd_count = 0
    for number in numbers:
        if number %2 == 0:
            even_count += 1
        else:
            odd_count += 1
    result = {"even": even_count, "odd": odd_count} 
    return result

numbers = [5, -2, 8, 3, -1, 0]
result = count_even_odd(numbers)
print(f"Sum: {calculate_sum(numbers)}")
print(f"Average: {calculate_average(numbers)}")
print(f"Max: {find_max(numbers)}")
print(f"Min: {find_min(numbers)}")
print(f"Even:{result['even']}")
print(f"Odd: {result['odd']}")