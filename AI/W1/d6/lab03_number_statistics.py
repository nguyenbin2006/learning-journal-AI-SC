# Yêu cầu:
# Đọc dữ liệu từ file.
# [ ] Chuyển dữ liệu thành List số nguyên.
# [ ] Tính số lượng phần tử (Count).
# [ ] Tính tổng (Total).
# [ ] Tính trung bình (Average).
# [ ] Đếm số dương (Positive).
# [ ] Đếm số âm (Negative).
# [ ] Đếm số 0 (Zero).
# [ ] Đóng file sau khi đọc.

file = open("numbers.txt", "r") 
numbers = []
for line in file:
    line = line.strip()
    if line == "":
        continue    
    number = int(line)
    numbers.append(number)
file.close()

total = sum(numbers)
average = total / len(numbers) if len(numbers) > 0 else 0
count_positive  = 0
count_negative = 0 
count_zero = 0

for number in numbers:
    if number > 0:
        count_positive += 1
    elif number < 0:
        count_negative += 1
    else:
        count_zero += 1

print(numbers)
print("Count:", len(numbers))
print("Total:", total)
print("Average:", average)
print("Positive:", count_positive)
print("Negative:", count_negative)
print("Zero:", count_zero)
