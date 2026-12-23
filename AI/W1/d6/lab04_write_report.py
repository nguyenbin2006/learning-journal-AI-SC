# Yêu cầu: 
# Sử dụng with open() để đọc numbers.txt.
# [ ] Bỏ qua những dòng trống bằng continue.
# [ ] Chuyển dữ liệu thành List số nguyên.
# [ ] Tính toán các chỉ số thống kê như Lab 03.
# [ ] Sử dụng with open() để ghi report.txt.
# [ ] Sử dụng f-string và ký tự xuống dòng.
# [ ] In thông báo lưu báo cáo thành công.
# [ ] Mở report.txt để kiểm tra kết quả.

numbers = []
with open("numbers.txt", "r",encoding="utf-8") as file:
    for line in file:
        line = line.strip()
        if line == "":
            continue
        number = int(line)
        numbers.append(number)
print(numbers)

count_positive = 0
count_negative = 0
count_zero = 0
    
for number in numbers:
    if number > 0:
        count_positive += 1
    elif number < 0:
        count_negative += 1
    else:
        count_zero += 1

with open("report.txt", "w") as file:
    file.write(f"Numbers: {numbers}\n")
    file.write(f"Count: {len(numbers)}\n")
    file.write(f"Total: {sum(numbers)}\n")
    file.write(f"Average: {sum(numbers) / len(numbers) if numbers else 0}\n")
    file.write(f"Positive: {count_positive}\n")
    file.write(f"Negative: {count_negative}\n")
    file.write(f"Zero: {count_zero}\n")

print("Đã lưu file 'report.txt' thành công.")