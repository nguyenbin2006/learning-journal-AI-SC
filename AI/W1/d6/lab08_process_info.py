import os

print("===== PROCESS INFORMATION =====")
print(f"Process ID: {os.getpid()}")
print(f"Parent Process ID: {os.getppid()}")

input("Press Enter to exit...")

print("Process terminated.")