from pathlib import Path
import cv2

from config import (
    INPUT_FOLDER,
    OUTPUT_FOLDER,
    REPORT_FOLDER,
)

from image_loader import load_images
from panel_detector import detect_panels
from thermal_analyzer import analyze_panels
from annotator import annotate_image
from report_generator import generate_report
from dji_sdk import DJIThermalSDK


def main():

    OUTPUT_FOLDER.mkdir(exist_ok=True)
    REPORT_FOLDER.mkdir(exist_ok=True)

    sdk = DJIThermalSDK()

    print("\n===================================")
    print(" Solar Inspector Beta")
    print("===================================\n")

    images = load_images(INPUT_FOLDER)

    print(f"Images Loaded: {len(images)}\n")

    results = []

    for img_data in images:

        filename = img_data["filename"]
        image = img_data["image"]
        image_path = img_data["path"]

        print(f"\nProcessing {filename}")

        # Detect panels
        panels = detect_panels(image)

        print(f"Panels Found : {len(panels)}")

        # Load DJI RAW temperatures
        raw = sdk.extract_temperature(image_path)

        # Analyze panels
        panel_results = analyze_panels(raw, panels)

        # Annotate image
        annotated = annotate_image(image, panel_results)

        output_file = OUTPUT_FOLDER / filename
        cv2.imwrite(str(output_file), annotated)

        results.append({
            "filename": filename,
            "panels": panel_results
        })

    report_file = REPORT_FOLDER / "solar_hotspot_report.xlsx"

    generate_report(results, report_file)

    print("\n===================================")
    print("Inspection Complete")
    print("===================================")

    print(f"\nAnnotated Images : {OUTPUT_FOLDER}")
    print(f"Excel Report     : {report_file}")


if __name__ == "__main__":
    main()