
import os
import datetime
import subprocess
import hashlib
import json

tests = [
    {
        "id": "UEFI_001",
        "description": "Check UEFI firmware code file",
        "file": "/usr/share/OVMF/OVMF_CODE.fd"
    },
    {
        "id": "UEFI_002",
        "description": "Check UEFI variable storage file",
        "file": "firmware/OVMF_VARS.fd"
    },
    {
        "id": "UEFI_003",
        "description": "Check QEMU emulator installation",
        "file": "/usr/bin/qemu-system-x86_64"
    }
]

passed = 0
failed = 0

os.makedirs("logs", exist_ok=True)

print("====================================")
print("   UEFI FIRMWARE VALIDATION SYSTEM")
print("====================================")

with open("logs/validation.log", "a") as log:

    timestamp = datetime.datetime.now()

    log.write("\n====================================\n")
    log.write("UEFI FIRMWARE VALIDATION\n")
    log.write(f"Execution Time: {timestamp}\n")
    log.write("====================================\n")

    print(f"Execution Time: {timestamp}\n")

    # UEFI_001 to UEFI_003
    for test in tests:

        if os.path.exists(test["file"]):
            status = "PASS"
            passed += 1
        else:
            status = "FAIL"
            failed += 1

        result = (
            f'{test["id"]} | '
            f'{test["description"]} | '
            f'{status}'
        )

        print(result)
        log.write(result + "\n")

    # UEFI_004: QEMU UEFI startup test
    print("\nRunning QEMU UEFI startup test...")

    temp_vars = "/tmp/UEFI_TEST_VARS.fd"

    try:
        subprocess.run(
            ["cp", "/usr/share/OVMF/OVMF_VARS.fd", temp_vars],
            check=True
        )

        command = [
            "timeout", "10s",
            "qemu-system-x86_64",
            "-machine", "q35",
            "-m", "512",
            "-drive",
            "if=pflash,format=raw,readonly=on,file=/usr/share/OVMF/OVMF_CODE.fd",
            "-drive",
            f"if=pflash,format=raw,file={temp_vars}",
            "-boot", "menu=on",
            "-net", "none",
            "-display", "none",
            "-serial", "none",
            "-monitor", "none",
            "-no-reboot"
        ]

        result = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        status = "PASS" if result.returncode == 124 else "FAIL"

    except Exception as error:
        status = "FAIL"
        print("QEMU test error:", error)

    passed += status == "PASS"
    failed += status == "FAIL"

    test_result = (
        "UEFI_004 | QEMU UEFI virtual machine startup test | "
        f"{status}"
    )

    print(test_result)
    log.write(test_result + "\n")

    # UEFI_005: SHA-256 checksum generation
    print("\nRunning firmware SHA-256 checksum test...")

    firmware_file = "/usr/share/OVMF/OVMF_CODE.fd"

    try:
        sha256 = hashlib.sha256()

        with open(firmware_file, "rb") as file:
            for block in iter(lambda: file.read(4096), b""):
                sha256.update(block)

        checksum = sha256.hexdigest()

        status = "PASS"

        print("Firmware SHA-256:", checksum)
        log.write("Firmware SHA-256: " + checksum + "\n")

    except Exception as error:
        status = "FAIL"
        print("Checksum test error:", error)

    passed += status == "PASS"
    failed += status == "FAIL"

    test_result = (
        "UEFI_005 | Firmware SHA-256 checksum generation | "
        f"{status}"
    )

    print(test_result)
    log.write(test_result + "\n")

    # UEFI_006: UEFI boot log analysis
    print("\nRunning UEFI boot log analysis test...")

    try:
        analyzer = subprocess.run(
            ["python3", "scripts/uefi_log_analyzer.py"],
            capture_output=True,
            text=True
        )

        report_file = "reports/uefi_log_analysis.json"

        if analyzer.returncode != 0:
            raise RuntimeError(analyzer.stderr or "Analyzer failed")

        with open(report_file, "r") as file:
            analysis = json.load(file)

        if (
            analysis["total_log_lines"] > 0
            and analysis["uefi_shell_detected"] is True
            and analysis["firmware_version"] is not None
        ):
            status = "PASS"
        else:
            status = "FAIL"

        print("UEFI shell detected:", analysis["uefi_shell_detected"])
        print("Firmware version:", analysis["firmware_version"])

    except Exception as error:
        status = "FAIL"
        print("Log analysis test error:", error)

    passed += status == "PASS"
    failed += status == "FAIL"

    test_result = (
        "UEFI_006 | UEFI boot log analysis | "
        f"{status}"
    )

    print(test_result)
    log.write(test_result + "\n")

    # Final summary
    total = passed + failed

    print("\n========== TEST SUMMARY ==========")
    print("Total Tests :", total)
    print("Passed      :", passed)
    print("Failed      :", failed)

    log.write("\n========== TEST SUMMARY ==========\n")
    log.write(f"Total Tests : {total}\n")
    log.write(f"Passed      : {passed}\n")
    log.write(f"Failed      : {failed}\n")

print("\nValidation completed.")

