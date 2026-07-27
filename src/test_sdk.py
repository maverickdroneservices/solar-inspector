import subprocess
from pathlib import Path
import numpy as np
import sys

# ============================================================
# CONFIGURATION
# ============================================================

SDK_DIR = Path(
    r"C:\Users\corbi\Downloads\dji_thermal_sdk_v1.8_20250829\utility\bin\windows\release_x64"
)

SDK_EXE = SDK_DIR / "dji_irp.exe"

IMAGE = Path(
    r"D:\150_Feet\Thermals\DJI_20260721113109_0001_T.JPG"
)

RAW_OUTPUT = Path(
    r"D:\150_Feet\Thermals\measure.raw"
)

IMAGE_WIDTH = 640
IMAGE_HEIGHT = 512

# ============================================================
# VERIFY FILES EXIST
# ============================================================

if not SDK_EXE.exists():
    print(f"ERROR: SDK executable not found:\n{SDK_EXE}")
    sys.exit(1)

if not IMAGE.exists():
    print(f"ERROR: Image not found:\n{IMAGE}")
    sys.exit(1)

# ============================================================
# RUN DJI SDK
# ============================================================

print("=" * 60)
print("Running DJI Thermal SDK...")
print("=" * 60)

command = [
    str(SDK_EXE),
    "-s", str(IMAGE),
    "-a", "measure",
    "--measurefmt", "1",
    "-o", str(RAW_OUTPUT)
]

result = subprocess.run(
    command,
    cwd=SDK_DIR,
    capture_output=True,
    text=True
)

print(result.stdout)

if result.returncode != 0:
    print(result.stderr)
    print("DJI SDK FAILED.")
    sys.exit(result.returncode)

# ============================================================
# VERIFY RAW FILE
# ============================================================

if not RAW_OUTPUT.exists():
    print("ERROR: RAW output file was not created.")
    sys.exit(1)

expected_size = IMAGE_WIDTH * IMAGE_HEIGHT * 4
actual_size = RAW_OUTPUT.stat().st_size

print("=" * 60)
print("RAW File Information")
print("=" * 60)

print(f"Expected Size : {expected_size:,} bytes")
print(f"Actual Size   : {actual_size:,} bytes")

if actual_size != expected_size:
    print("ERROR: Unexpected RAW file size.")
    sys.exit(1)

# ============================================================
# LOAD TEMPERATURE DATA
# ============================================================

print("\nLoading RAW temperature data...")

temps = np.fromfile(RAW_OUTPUT, dtype=np.float32)

print(f"Pixels Loaded : {temps.size}")

temps = temps.reshape((IMAGE_HEIGHT, IMAGE_WIDTH))

print(f"Image Shape   : {temps.shape}")

# ============================================================
# BASIC STATISTICS
# ============================================================

print("\nTemperature Statistics")
print("-" * 40)

print(f"Minimum : {temps.min():.2f} °C")
print(f"Maximum : {temps.max():.2f} °C")
print(f"Average : {temps.mean():.2f} °C")

# ============================================================
# SAMPLE PIXEL
# ============================================================

sample_row = 250
sample_col = 200

temp_c = temps[sample_row, sample_col]
temp_f = temp_c * 9 / 5 + 32

print("\nSample Pixel")
print("-" * 40)

print(f"Location : ({sample_row}, {sample_col})")
print(f"Temperature : {temp_c:.2f} °C")
print(f"Temperature : {temp_f:.2f} °F")

# ============================================================
# SHOW SMALL SAMPLE
# ============================================================

print("\nTop Left 5 x 10 Values")
print("-" * 40)

np.set_printoptions(precision=2, suppress=True)

print(temps[:5, :10])

# ============================================================
# HOTTEST PIXEL
# ============================================================

max_index = np.unravel_index(np.argmax(temps), temps.shape)
max_temp = temps[max_index]

print("\nHottest Pixel")
print("-" * 40)

print(f"Location : {max_index}")
print(f"Temperature : {max_temp:.2f} °C")
print(f"Temperature : {(max_temp * 9 / 5 + 32):.2f} °F")

# ============================================================
# COLDEST PIXEL
# ============================================================

min_index = np.unravel_index(np.argmin(temps), temps.shape)
min_temp = temps[min_index]

print("\nColdest Pixel")
print("-" * 40)

print(f"Location : {min_index}")
print(f"Temperature : {min_temp:.2f} °C")
print(f"Temperature : {(min_temp * 9 / 5 + 32):.2f} °F")

print("\n" + "=" * 60)
print("SUCCESS")
print("=" * 60)