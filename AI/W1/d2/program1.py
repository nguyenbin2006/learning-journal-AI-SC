# Đếm số chẵn và lẻ
# Yêu cầu:
# Cho danh sách:
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Viết chương trình:
# - Đếm số lượng số chẵn.
# - Đếm số lượng số lẻ.
# - In kết quả.

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
count_chan = 0
count_le = 0
for number in numbers:
    if number%2 == 0:
        count_chan+=1
    else:
        count_le+=1
print(f"Số lượng số chẵn: {count_chan}")
print(f"Số lượng số lẻ: {count_le}")
