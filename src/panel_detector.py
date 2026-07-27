import cv2
import numpy as np


def detect_panels(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    blur = cv2.GaussianBlur(gray, (5,5), 0)

    edges = cv2.Canny(blur, 40, 120)

    kernel = cv2.getStructuringElement(
        cv2.MORPH_RECT,
        (3,3)
    )

    edges = cv2.dilate(edges, kernel, iterations=1)

    contours, _ = cv2.findContours(
        edges,
        cv2.RETR_LIST,
        cv2.CHAIN_APPROX_SIMPLE
    )

    panels = []

    for contour in contours:

        x, y, w, h = cv2.boundingRect(contour)

        area = w * h

        if area < 500:
            continue

        ratio = w / float(h)

        if ratio < 0.4 or ratio > 3.5:
            continue

        panels.append((x, y, w, h))

    print(f"Modules Found : {len(panels)}")

    return panels