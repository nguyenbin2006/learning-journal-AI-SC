# Yêu cầu:
# Thêm điểm 8.5 vào cuối List.
# [ ] Xóa điểm 5 khỏi List.
# [ ] Tính số lượng sinh viên.
# [ ] Tìm điểm cao nhất.
# [ ] Tìm điểm thấp nhất.
# [ ] Tính tổng điểm.
# [ ] Tính điểm trung bình.
# [ ] Đếm số sinh viên có điểm từ 8 trở lên.
# [ ] Tạo List excellent_scores chứa các điểm từ 8 trở lên.
# [ ] In toàn bộ kết quả.

scores = [8, 6, 9, 5, 10, 7]
scores.append(8.5)
scores.remove(5)
total_students = len(scores)
highest_score = max(scores)
lowest_score = min(scores)
total_score = sum(scores)
average_score = total_score / total_students
exellent_scores = []
exellent_students = 0
for score in scores:
    if score >= 8:
        exellent_scores.append(score)
        exellent_students += 1

print(f"Student scores:{scores}")
print(f"Total students: {total_students}")
print(f"Highest score: {highest_score}")
print(f"Lowest score: {lowest_score}")
print(f"Total score: {total_score:.2f}")
print(f"Average score: {average_score:.2f}")
print(f"Excellent students: {exellent_students}")
print(f"Excellent scores: {exellent_scores}")

    