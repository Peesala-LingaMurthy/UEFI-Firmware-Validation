import os

firmware_files = [
    "/usr/share/OVMF/OVMF_CODE.fd",
    "firmware/OVMF_VARS.fd"
]

print("UEFI FIRMWARE VALIDATION")
print("------------------------")

for file in firmware_files:
    if os.path.exists(file):
        print(f"PASS: {file} exists")
    else:
        print(f"FAIL: {file} is missing")
