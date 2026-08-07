from collections import Counter

LOG_FILE = "sample_log.txt"

print("=" * 50)
print("        Log File Analyzer")
print("=" * 50)

try:
    with open(LOG_FILE, "r") as file:
        logs = file.readlines()

except FileNotFoundError:
    print("Log file not found.")
    exit()

total_logs = len(logs)
info_count = 0
warning_count = 0
error_count = 0
failed_login_count = 0

for log in logs:

    if "INFO" in log:
        info_count += 1

    if "WARNING" in log:
        warning_count += 1

    if "ERROR" in log:
        error_count += 1

    if "Failed login attempt" in log:
        failed_login_count += 1

print("\nAnalysis Summary")
print("-" * 40)

print(f"Total Log Entries      : {total_logs}")
print(f"INFO Messages          : {info_count}")
print(f"WARNING Messages       : {warning_count}")
print(f"ERROR Messages         : {error_count}")
print(f"Failed Login Attempts  : {failed_login_count}")

print("\nSecurity Assessment")
print("-" * 40)

if failed_login_count == 0:
    print("No suspicious login activity detected.")
else:
    print("Warning: Suspicious failed login attempts detected.")