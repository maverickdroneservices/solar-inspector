from dji_sdk import DJIThermalSDK

sdk = DJIThermalSDK()

temps = sdk.load_temperature(
    r"D:\150_Feet\Thermals\DJI_20260721113109_0001_T.JPG"
)

print("Shape:", temps.shape)

print("Minimum:", temps.min())

print("Maximum:", temps.max())

print("Average:", temps.mean())