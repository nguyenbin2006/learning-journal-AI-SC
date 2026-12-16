logs = [
    "success",
    "failed",
    "failed",
    "success",
    "failed",
    "success",
    "failed",
    "failed"
]

total = len(logs)
count_success = logs.count("success")
count_failed = logs.count("failed")
ty_le_failed = ((count_failed)/total)*100

print(f"Total attempts: {total}")
print(f"Successful attempts: {count_success}")
print(f"Failed attempts: {count_failed}")
print(f"Failure rate: {ty_le_failed}%")
print(f"Failed event exists: {'True' if 'failed' in logs else 'False'}")
print('Security Alert' if count_failed>=3 else 'Normal Activity')