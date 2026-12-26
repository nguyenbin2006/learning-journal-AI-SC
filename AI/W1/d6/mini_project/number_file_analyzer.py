# Yêu cầu: 
# Kiểm tra file numbers.txt có tồn tại và là file hay không.
# [ ] Đọc dữ liệu từ file.
# [ ] Loại bỏ các dòng trống.
# [ ] Chuyển dữ liệu từ String sang Integer.
# [ ] Đếm tổng số phần tử.
# [ ] Tính tổng các số.
# [ ] Tính giá trị trung bình.
# [ ] Tìm giá trị lớn nhất (Max).
# [ ] Tìm giá trị nhỏ nhất (Min)
# [ ] Đếm số dương, số âm và số 0.
# [ ] Ghi toàn bộ kết quả vào report.txt.
# [ ] Thông báo khi lưu báo cáo thành công.

from pathlib import Path    

def read_numbers(file_path):
    numbers = []
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
            number = int(line) 
            numbers.append(number)
    return numbers

def analyze_numbers(numbers):
    count = 0
    total_sum = 0
    count_positive = 0
    count_negative = 0
    count_zero = 0    
    max_value = None
    min_value = None
    for number in numbers:
        count += 1
        total_sum += number

        if max_value is None or number > max_value:
            max_value = number

        if min_value is None or number < min_value:
            min_value = number

        if number > 0:
            count_positive += 1
        elif number < 0:
            count_negative += 1
        else:
            count_zero += 1

    average = total_sum / count if count > 0 else None
    return {
        "count": count,
        "total_sum": total_sum,
        "average": average,
        "max_value": max_value,
        "min_value": min_value,
        "count_positive": count_positive,
        "count_negative": count_negative,
        "count_zero": count_zero
    }

def write_report(numbers):
    analysis = analyze_numbers(numbers)
    with open("report.txt", "w") as report_file:
        report_file.write(f"Numbers: {numbers}\n")
        report_file.write(f"Total Count: {analysis['count']}\n")
        report_file.write(f"Sum: {analysis['total_sum']}\n")
        report_file.write(f"Average: {analysis['average']}\n")
        report_file.write(f"Max: {analysis['max_value']}\n")
        report_file.write(f"Min: {analysis['min_value']}\n")
        report_file.write(f"Positive Count: {analysis['count_positive']}\n")
        report_file.write(f"Negative Count: {analysis['count_negative']}\n")
        report_file.write(f"Zero Count: {analysis['count_zero']}\n")
    print("Report saved successfully!")

# Main Program
file_path = Path("numbers.txt")

if file_path.is_file():
    numbers = read_numbers(file_path)
    write_report(numbers)
else:
    print("File is not found")