
import csv
import json
import os
import datetime

csv_file = "reports/validation_report.csv"
json_file = "reports/validation_report.json"

test_results = []

with open(csv_file, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        test_results.append(row)

passed = sum(1 for test in test_results if test["Status"] == "PASS")
failed = sum(1 for test in test_results if test["Status"] == "FAIL")

report = {
    "project": "UEFI Firmware Validation Framework",
    "execution_time": str(datetime.datetime.now()),
    "total_tests": len(test_results),
    "passed": passed,
    "failed": failed,
    "results": test_results
}

with open(json_file, "w") as file:
    json.dump(report, file, indent=4)

print("JSON report generated successfully!")
print("Total tests:", len(test_results))
print("Passed:", passed)
print("Failed:", failed)
print("Report location:", json_file)
