import cv2
import numpy as np


def detect_hotspots(image):
    """
    Detect hotspot candidates from a thermal image.
    Returns a list of hotspot regions.
    """

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Smooth image to reduce random noise
    gray = cv2.GaussianBlur(gray, (5, 5), 0)

    height, width = gray.shape

    # -------------------------------------------------
    # Ignore top sky and bottom road
    # -------------------------------------------------
    panel_mask = np.zeros_like(gray)

    panel_mask[
        int(height * 0.12):int(height * 0.88),
        :
    ] = 255

    gray = cv2.bitwise_and(gray, gray, mask=panel_mask)

    # -------------------------------------------------
    # Adaptive threshold
    # -------------------------------------------------

    threshold = np.percentile(gray, 96)

    _, thresh = cv2.threshold(
        gray,
        threshold,
        255,
        cv2.THRESH_BINARY
    )

    # Remove tiny specks

    kernel = np.ones((3, 3), np.uint8)

    thresh = cv2.morphologyEx(
        thresh,
        cv2.MORPH_OPEN,
        kernel
    )

    contours, _ = cv2.findContours(
        thresh,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    hotspots = []

    print("\n====================================")
    print(f"Threshold Value : {threshold:.2f}")
    print(f"Contours Found  : {len(contours)}")

    for contour in contours:

        area = cv2.contourArea(contour)

        # Ignore tiny dots

        if area < 40:
            continue

        # Ignore giant blobs

        if area > 1500:
            continue

        x, y, w, h = cv2.boundingRect(contour)

        ratio = w / float(h)

        # Ignore long skinny reflections

        if ratio > 5:
            continue

        if ratio < 0.20:
            continue

        # Average brightness of hotspot

        mask = np.zeros(gray.shape, np.uint8)

        cv2.drawContours(
            mask,
            [contour],
            -1,
            255,
            -1
        )

        mean_value = cv2.mean(gray, mask=mask)[0]

        # Reject weak hotspots

        if mean_value < threshold + 2:
            continue

        hotspots.append({

            "x": x,
            "y": y,
            "w": w,
            "h": h,
            "area": area,
            "temperature": round(mean_value, 1)

        })

    print(f"Hotspots Kept   : {len(hotspots)}")

    return hotspots