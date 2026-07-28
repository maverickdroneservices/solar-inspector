from pathlib import Path
import cv2


class Orthomosaic:

    def __init__(self):

        self.image = None

    def load(self, filename):

        filename = Path(filename)

        self.image = cv2.imread(str(filename))

        if self.image is None:

            raise RuntimeError(
                f"Unable to load {filename}"
            )

        print("\nOrthomosaic Loaded")
        print(f"Resolution : {self.image.shape[1]} x {self.image.shape[0]}")

        return self.image