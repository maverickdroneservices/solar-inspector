import cv2
from pathlib import Path
from config import SUPPORTED_FORMATS


def load_images(folder):
    """
    Load all supported images from a folder.
    """
    images = []

    folder = Path(folder)

    for file in folder.iterdir():
        if file.suffix.lower() in SUPPORTED_FORMATS:
            img = cv2.imread(str(file))

            if img is not None:
                images.append({
                    "filename": file.name,
                    "path": str(file),
                    "image": img
                })

    return images