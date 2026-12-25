# Yêu cầu:
# Lấy danh sách tất cả tiến trình.
# [ ] Lấy PID, PPID và Name.
# [ ] Lấy RSS và chuyển đổi sang MiB.
# [ ] Đếm tổng số tiến trình duyệt được.
# [ ] Đếm số tiến trình có tên python.exe.
# [ ] Đếm số tiến trình sử dụng từ 100 MiB RAM trở lên.
# [ ] Tìm tiến trình có RSS cao nhất trong các tiến trình đọc được.
# [ ] Ghi thông tin và thống kê vào process_report.txt.
# [ ] In thông báo lưu báo cáo thành công.

import psutil

total_processes = 0
python_processes = 0
high_memory_processes = 0
max_memory = -1
max_memory_process = None
max_memory_pid = None
report_line = []

for p in psutil.process_iter([
    'pid',
    'ppid',
    'name',
    'memory_info'
]):
    pid = p.info['pid']
    ppid = p.info['ppid']
    name = p.info['name']
    memory_info = p.info['memory_info']

    if memory_info is not None:
        memory_mib = memory_info.rss / (1024 ** 2)
        report_line.append(f"PID: {pid}, PPID: {ppid}, Name: {name}, RAM: {memory_mib:.2f} MiB")
    else:   
        memory_mib = None
        report_line.append(f"PID: {pid}, PPID: {ppid}, Name: {name}, RAM: Unknown")

    total_processes += 1
    if name == 'python.exe':
        python_processes += 1

    if memory_mib is not None and memory_mib >= 100 :
        high_memory_processes += 1
    
    if memory_mib is not None and memory_mib > max_memory:
        max_memory = memory_mib
        max_memory_process = name
        max_memory_pid = pid

    if max_memory_pid is not None:
        print(f"PID: {max_memory_pid}, Name: {max_memory_process}, Memory: {max_memory:.2f} MiB")
    else:
        print("Highest memory process: Unknown")

with open('process_report.txt', 'w', encoding='utf-8') as report_file:
    report_file.write("===== PROCESS REPORT =====\n")
    for line in report_line:
        report_file.write(line + "\n")
    report_file.write(f"Total processes: {total_processes}\n")
    report_file.write(f"Processes named 'python.exe': {python_processes}\n")
    report_file.write(f"Processes using 100 MiB RAM or more: {high_memory_processes}\n")
    if max_memory_pid is not None:
        report_file.write(f"PID: {max_memory_pid}, Name: {max_memory_process}, Memory: {max_memory:.2f} MiB\n")
    else:
        report_file.write("Highest memory process: Unknown\n")

print("Process report saved successfully!")
