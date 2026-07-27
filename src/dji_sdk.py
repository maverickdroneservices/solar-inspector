import subprocess
import numpy as np
from pathlib import Path


SDK_EXE = r"C:\Users\corbi\Downloads\dji_thermal_sdk_v1.8_20250829\utility\bin\windows\release_x64\dji_irp.exe"

TEMP_RAW = Path("temp")
TEMP_RAW.mkdir(exist_ok=True)


class DJIThermalSDK:

    def __init__(self):
        self.sdk = SDK_EXE

    def extract_temperature(self, image_path):

        output_file = TEMP_RAW / "measure.raw"

        command = [
            self.sdk,
            "-s", str(image_path),
            "-a", "measure",
            "-o", str(output_file)
        ]

        result = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            raise RuntimeError(result.stderr)

        raw = np.fromfile(output_file, dtype=np.int16)

        if raw.size != 640 * 512:
            raise RuntimeError(
                f"Unexpected RAW size: {raw.size}"
            )

        return raw.reshape((512, 640))