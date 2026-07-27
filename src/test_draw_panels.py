from dji_sdk import DJIThermalSDK
from panel_detector import PanelDetector

import cv2
import numpy as np

IMAGE = r"D:\150_Feet\Thermals\DJI_20260721113109_0001_T.JPG"

sdk = DJIThermalSDK()
temps = sdk.extract_temperature(IMAGE)

detector = PanelDetector()
panels = detector.detect(temps)

# Convert temperature map to an 8-bit grayscale image
display = cv2.normalize(
    temps,
    None,
    0,
    255,
    cv2.NORM_MINMAX
).astype(np.uint8)

# Convert grayscale to color so we can draw colored boxes
display = cv2.cvtColor(display, cv2.COLOR_GRAY2BGR)

# Draw each detected rectangle
for i, (x, y, w, h) in enumerate(panels):

    cv2.rectangle(
        display,
        (x, y),
        (x + w, y + h),
        (0, 255, 0),
        2
    )

    cv2.putText(
        display,
        str(i + 1),
        (x, y - 5),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.5,
        (0, 255, 0),
        1
    )

cv2.imwrite("output/panel_detection.png", display)

print()
print("Saved:")
print("output/panel_detection.png")
print()
print("Panels:", len(panels))