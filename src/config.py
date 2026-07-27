"""
Solar Inspector Configuration
"""

from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FOLDER = BASE_DIR / "input"
OUTPUT_FOLDER = BASE_DIR / "output"
REPORT_FOLDER = BASE_DIR / "reports"
LOG_FOLDER = BASE_DIR / "logs"
TEMP_FOLDER = BASE_DIR / "temp"

# Supported image types
SUPPORTED_FORMATS = [".jpg", ".jpeg", ".png", ".tif", ".tiff"]

# Thermal hotspot threshold
HOTSPOT_THRESHOLD = 240

# Annotation settings
BOX_COLOR = (0, 0, 255)
BOX_THICKNESS = 2
FONT_SCALE = 0.6