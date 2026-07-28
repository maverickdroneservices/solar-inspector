import cv2
import numpy as np
from pathlib import Path

DEBUG = True


def save_debug(name, image):
    if not DEBUG:
        return

    out = Path("output")
    out.mkdir(exist_ok=True)

    cv2.imwrite(str(out / name), image)


def detect_panels(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    blur = cv2.GaussianBlur(gray, (5, 5), 0)

    edges = cv2.Canny(
        blur,
        40,
        120
    )

    kernel = cv2.getStructuringElement(
        cv2.MORPH_RECT,
        (3, 3)
    )

    edges = cv2.dilate(
        edges,
        kernel,
        iterations=1
    )

    save_debug("03_edges.jpg", edges)

    contours, _ = cv2.findContours(
        edges,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    debug = image.copy()

    rows = []

    for contour in contours:

        area = cv2.contourArea(contour)

        if area < 3000:
            continue

        rect = cv2.minAreaRect(contour)

        (cx, cy), (w, h), angle = rect

        if w < h:
            w, h = h, w

        ratio = w / h

        if ratio < 4:
            continue

        box = cv2.boxPoints(rect)
        box = np.int32(box)

        cv2.drawContours(
            debug,
            [box],
            0,
            (0, 255, 0),
            3
        )

        x, y, rw, rh = cv2.boundingRect(box)

        rows.append((x, y, rw, rh))

    rows.sort(key=lambda r: r[1])

    save_debug("05_rows.jpg", debug)

    print(f"Rows Found : {len(rows)}")

    return rows