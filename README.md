# UEFI Firmware Validation & Automation Framework

## Project Overview

This project implements a Python-based UEFI Firmware Validation and Automation Framework using QEMU and OVMF.

The framework automates basic firmware file checks, virtual UEFI startup testing, SHA-256 checksum generation, UEFI boot log analysis, and report generation.

It uses a virtual firmware environment to demonstrate firmware validation concepts and automation.

## Objectives

- Verify the availability of UEFI firmware files.
- Check QEMU emulator installation.
- Test virtual UEFI startup.
- Generate SHA-256 firmware checksums.
- Capture and analyze UEFI boot logs.
- Generate automated CSV and JSON validation reports.

## Technologies Used

- Python 3
- C / C++ build tools
- QEMU
- OVMF (EDK II UEFI firmware)
- Ubuntu 22.04
- Linux shell scripting
- Git and GitHub

## Project Structure

```text
UEFI-Firmware-Validation/
│
├── firmware/
│   └── OVMF_VARS.fd
│
├── logs/
│   ├── validation.log
│   └── uefi_boot.log
│
├── reports/
│   ├── validation_report.csv
│   ├── validation_report.json
│   └── uefi_log_analysis.json
│
├── scripts/
│   ├── firmware_check.py
│   ├── firmware_integrity_check.py
│   ├── validation_runner.py
│   ├── generate_report.py
│   ├── generate_json_report.py
│   └── uefi_log_analyzer.py
│
├── src/
├── tests/
└── README.md
```

## Validation Test Cases

The framework currently implements six validation tests.

| Test ID | Description |
|---|---|
| UEFI_001 | Check UEFI firmware code file |
| UEFI_002 | Check UEFI variable storage file |
| UEFI_003 | Check QEMU emulator installation |
| UEFI_004 | Test QEMU virtual UEFI startup |
| UEFI_005 | Generate firmware SHA-256 checksum |
| UEFI_006 | Analyze UEFI boot logs and detect UEFI shell |

## Implementation Details

### 1. Firmware File Validation

Checks whether the OVMF firmware code and variable storage files are available.

### 2. QEMU Virtual UEFI Startup

Launches a QEMU virtual machine with OVMF firmware.

The framework checks whether QEMU remains running until the configured timeout.

### 3. SHA-256 Checksum Generation

Uses Python's hashlib library to calculate the SHA-256 checksum of the OVMF firmware code file.

This provides a checksum value that can be compared with a trusted reference in a future integrity-verification enhancement.

### 4. UEFI Boot Log Capture and Analysis

Captures serial output from the virtual UEFI environment.

The Python log analyzer:

- Reads the captured boot log.
- Removes terminal escape sequences.
- Classifies messages into errors, warnings, expected boot-device events, and information.
- Detects the UEFI Interactive Shell.
- Extracts the firmware version.
- Generates a JSON analysis report.

The analyzer handles the expected missing DVD boot-device message in the current QEMU configuration separately from other error messages.

## Execution Instructions

### Step 1: Install Dependencies

```bash
sudo apt update
sudo apt install build-essential python3 python3-pip qemu-system-x86 ovmf
```

### Step 2: Clone the Repository

```bash
git clone https://github.com/Peesala-LingaMurthy/UEFI-Firmware-Validation.git
cd UEFI-Firmware-Validation
```

### Step 3: Run the Validation Framework

```bash
python3 scripts/validation_runner.py
```

### Step 4: Generate CSV Report

```bash
python3 scripts/generate_report.py
```

### Step 5: Generate JSON Report

```bash
python3 scripts/generate_json_report.py
```

### Step 6: Analyze UEFI Boot Logs Separately

```bash
python3 scripts/uefi_log_analyzer.py
```

## Latest Validation Results

Latest recorded execution:

| Metric | Result |
|---|---:|
| Total Tests | 6 |
| Passed | 6 |
| Failed | 0 |

All six validation tests passed in the recorded execution.

## Generated Reports

- `reports/validation_report.csv` – Test results in CSV format.
- `reports/validation_report.json` – Structured validation summary.
- `reports/uefi_log_analysis.json` – UEFI boot log analysis, shell detection, and firmware version.

## Limitations

- Validation is performed using QEMU and OVMF in a virtual environment.
- It does not replace physical motherboard or hardware firmware validation.
- The QEMU startup test confirms that the virtual machine remains running until timeout; it does not independently verify a complete operating system boot.
- SHA-256 checksum generation alone does not establish firmware authenticity or integrity without a trusted reference.
- Boot log message classification uses predefined text patterns and is not a complete firmware diagnostic engine.

## Future Enhancements

- Add more UEFI boot test cases.
- Compare firmware checksums against trusted reference values.
- Add automated test execution for additional boot scenarios.
- Improve firmware error and warning classification.
- Add graphical validation reports.
- Extend testing to physical development boards.

## Skills Demonstrated

- Embedded Systems Fundamentals
- BIOS and UEFI Concepts
- Firmware Validation
- Python Automation
- QEMU Virtualization
- EDK II / OVMF
- Boot Log Analysis
- SHA-256 Checksum Generation
- CSV and JSON Report Generation
- Linux and Git

## Author

**Linga Murthy Peesala**

GitHub: https://github.com/Peesala-LingaMurthy
