import cv2

BOX_COLORS = {
    "NORMAL": (0,255,0),
    "WARM": (0,255,255),
    "HOT": (0,165,255),
    "CRITICAL": (0,0,255)
}


def annotate_image(image, panels):

    annotated = image.copy()

    for panel in panels:

        x = panel["x"]
        y = panel["y"]
        w = panel["w"]
        h = panel["h"]

        status = panel["status"]

        color = BOX_COLORS.get(status, (255,255,255))

        cv2.rectangle(
            annotated,
            (x,y),
            (x+w,y+h),
            color,
            2
        )

        label = (
            f"P{panel['panel']} "
            f"{status} "
            f"D:{panel['delta']:.0f}"
        )

        cv2.putText(
            annotated,
            label,
            (x, max(20, y-8)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            color,
            2,
            cv2.LINE_AA
        )

    return annotated