from dji_sdk import DJIThermalSDK
from panel_detector import PanelDetector

sdk = DJIThermalSDK()

temps = sdk.extract_temperature(
    r"D:\150_Feet\Thermals\DJI_20260721113109_0001_T.JPG"
)

detector = PanelDetector()

panels = detector.detect(temps)

print()

print("Panels Found:", len(panels))

print()

for panel in panels[:10]:
    print(panel)