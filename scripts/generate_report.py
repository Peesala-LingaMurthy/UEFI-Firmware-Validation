import csv
import os

log_file = "logs/validation.log"
report_file = "reports/validation_report.csv"

os.makedirs("reports", exist_ok=True)

with open(log_file, "r") as file:
    lines = file.readlines()

# Find the latest validation execution
latest_execution = []

for i, line in enumerate(lines):
    if "Execution Time:" in line:
        latest_execution = lines[i + 1:]

# Stop collecting when the next execution begins
results = []

for line in latest_execution:
    if "UEFI_" in line and " | " in line:
        parts = line.strip().split(" | ")

        if len(parts) == 3:
            results.append(parts)

with open(report_file, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Test ID", "Test Description", "Status"])
    writer.writerows(results)

print("Latest execution CSV report generated successfully!")
print("Number of test results:", len(results))
print("Report location:", report_file)
