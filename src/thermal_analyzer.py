import numpy as np


def analyze_panels(raw_image, panels):
    """
    Analyze each detected panel using DJI RAW temperature values.
    """

    analysis = []

    print("\n===================================")
    print(" Panel Temperature Analysis")
    print("===================================")

    if len(panels) == 0:
        print("No panels detected.")
        return analysis

    farm_average = np.mean(raw_image)

    print(f"\nFarm Average RAW: {farm_average:.1f}\n")

    for i, (x, y, w, h) in enumerate(panels, start=1):

        roi = raw_image[y:y+h, x:x+w]

        if roi.size == 0:
            continue

        minimum = float(np.min(roi))
        maximum = float(np.max(roi))
        average = float(np.mean(roi))
        std = float(np.std(roi))

        delta = maximum - average

        if delta > 80:
            status = "CRITICAL"
        elif delta > 50:
            status = "HOT"
        elif delta > 25:
            status = "WARM"
        else:
            status = "NORMAL"

        analysis.append({
            "panel": i,
            "x": x,
            "y": y,
            "w": w,
            "h": h,
            "minimum": minimum,
            "maximum": maximum,
            "average": average,
            "delta": delta,
            "std": std,
            "status": status,
        })

        print(
            f"Panel {i:02d} "
            f"Avg:{average:.1f} "
            f"Max:{maximum:.1f} "
            f"Δ:{delta:.1f} "
            f"{status}"
        )

    return analysis