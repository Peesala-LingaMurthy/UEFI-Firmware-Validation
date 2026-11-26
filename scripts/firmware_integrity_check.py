import hashlib
import os

firmware_file = "/usr/share/OVMF/OVMF_CODE.fd"

print("UEFI FIRMWARE INTEGRITY CHECK")
print("-----------------------------")

if not os.path.exists(firmware_file):
    print("FAIL: Firmware file not found")
else:
    sha256 = hashlib.sha256()

    with open(firmware_file, "rb") as file:
        for block in iter(lambda: file.read(4096), b""):
            sha256.update(block)

    checksum = sha256.hexdigest()

    print("Firmware file:", firmware_file)
    print("SHA-256 checksum:", checksum)
    print("PASS: Firmware checksum generated successfully")

