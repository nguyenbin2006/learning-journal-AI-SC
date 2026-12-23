# Yêu cầu:
# [ ] Import pathlib.Path.
# [ ] In thư mục làm việc hiện tại.
# [ ] Tạo đối tượng Path cho accounts.csv.
# [ ] In tên file và phần mở rộng.
# [ ] Kiểm tra file có tồn tại không.
# [ ] Kiểm tra đó là file hay thư mục.
# [ ] In đường dẫn tuyệt đối.
# [ ] Nếu file tồn tại, đọc và in nội dung bằng with open(). Nếu không, thông báo File not found.

from pathlib import Path
path = Path.cwd()
print(f"Current directory: {path}")
path = Path("accounts.csv")
print(f"File name: {path.name}")
print(f"File extension: {path.suffix}")
print(f"File exists: {path.exists()}")
print(f"Is file: {path.is_file()}")
print(f"Is directory: {path.is_dir()}")
print(f"Absolute path: {path.resolve()}")
if path.exists():
    with open(path, "r") as file:
        content = file.read()
        print(f"File content: {content}")
elif path.is_dir():
    print(f"{path} is a directory.")

else:
    print("File not found.")