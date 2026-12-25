# Yêu cầu:
# Chương trình sử dụng psutil để chỉ in ra PID và tên của những tiến trình có tên là python.exe.
import psutil

for p in psutil.process_iter(['pid', 'name']):
    if p.info['name'] == 'python.exe':
        print(f"PID: {p.info['pid']}, Name: {p.info['name']}")
