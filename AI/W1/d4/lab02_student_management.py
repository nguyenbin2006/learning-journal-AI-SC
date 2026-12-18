# Yêu cầu:
# [ ] Thêm sinh viên Minh với điểm 8.5.
# [ ] Cập nhật điểm của Nam thành 7.5.
# [ ] Xóa sinh viên Lan bằng pop().
# [ ] Tính tổng số sinh viên.
# [ ] Tính tổng điểm và điểm trung bình.
# [ ] Tìm tên và điểm của sinh viên có điểm cao nhất.
# [ ] Cho phép người dùng nhập tên sinh viên bằng input().
# [ ] Kiểm tra sinh viên có tồn tại bằng Membership.
# [ ] Nếu tồn tại, in điểm; nếu không, in Student not found.
# [ ] In toàn bộ kết quả thống kê.

students = {
    "Bin": 8,
    "An": 9,
    "Nam": 6,
    "Lan": 7
}
students["Minh"] = 8.5
students["Nam"] = 7.5
students.pop("Lan")
total_students = len(students)
total_score = sum(students.values())
average_score = total_score / total_students
highest_score = max(students.values())

for student,score in students.items():
    if score == highest_score:
        highest_student = student

student_name = input("Enter student name: ")
if student_name in students:
    print(f"Student score: {students[student_name]}")
else:
    print("Student not found")

print(f"Students: {students}")
print(f"Total students: {total_students}")
print(f"Total score: {total_score:.2f}")
print(f"Average score: {average_score:.2f}")
print(f"Best student:{highest_student}")
print(f"Highest score: {highest_score:.2f}")