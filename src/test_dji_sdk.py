from dji_sdk import DJIThermalSDK

sdk = DJIThermalSDK()

image = r"D:\150_Feet\Thermals\DJI_20260721113109_0001_T.JPG"

temps = sdk.extract_temperature(image)

print()

print("Image loaded successfully")

print()

print("Shape:", temps.shape)

print("Minimum:", temps.min())

print("Maximum:", temps.max())

print("Average:", temps.mean())

print()

print("Center Pixel:", temps[256, 320])