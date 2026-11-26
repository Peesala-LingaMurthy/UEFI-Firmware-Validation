import re
import os
import json
import datetime

log_file = "logs/uefi_boot.log"
report_file = "reports/uefi_log_analysis.json"

os.makedirs("reports", exist_ok=True)

print("====================================")
print("       UEFI BOOT LOG ANALYZER")
print("====================================")

if not os.path.exists(log_file):
    print("ERROR: UEFI boot log not found.")
    raise SystemExit(1)

with open(log_file, "r", errors="replace") as file:
    raw_lines = file.readlines()

# Remove ANSI terminal escape sequences
ansi_pattern = re.compile(
    r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])'
)

lines = []

for line in raw_lines:
    clean_line = ansi_pattern.sub("", line).strip()

    if clean_line:
        lines.append(clean_line)

errors = []
warnings = []
expected_events = []
information = []

for message in lines:

    # Expected missing boot device in this QEMU setup
    if (
        "failed to load Boot" in message
        and "Not Found" in message
    ):
        expected_events.append(message)

    elif re.search(
        r"\b(error|failed|failure)\b",
        message,
        re.IGNORECASE
    ):
        errors.append(message)

    elif re.search(
        r"\b(warning|warn)\b",
        message,
        re.IGNORECASE
    ):
        warnings.append(message)

    else:
        information.append(message)

shell_detected = any(
    "UEFI Interactive Shell" in line
    for line in lines
)

firmware_version = None

for line in lines:
    match = re.search(r"UEFI v([0-9.]+)", line)

    if match:
        firmware_version = match.group(1)
        break

report = {
    "analysis_time": str(datetime.datetime.now()),
    "log_file": log_file,
    "total_log_lines": len(lines),
    "errors": errors,
    "warnings": warnings,
    "expected_boot_device_events": expected_events,
    "information_count": len(information),
    "uefi_shell_detected": shell_detected,
    "firmware_version": firmware_version
}

with open(report_file, "w") as file:
    json.dump(report, file, indent=4)

print("\nTotal log lines:", len(lines))
print("Genuine errors:", len(errors))
print("Warnings:", len(warnings))
print("Expected boot-device events:", len(expected_events))
print("Information messages:", len(information))
print("UEFI shell detected:", shell_detected)
print("Firmware version:", firmware_version)

print("\nAnalysis report generated:")
print(report_file)
