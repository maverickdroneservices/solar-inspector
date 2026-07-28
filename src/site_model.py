from pathlib import Path
import zipfile
import xml.etree.ElementTree as ET


class SiteModel:
    """
    Loads a KML or KMZ file and extracts solar array polygons.
    """

    def __init__(self):

        self.arrays = []

    def load(self, filename):

        filename = Path(filename)

        if filename.suffix.lower() == ".kmz":
            self._load_kmz(filename)
        else:
            self._load_kml(filename)

        print(f"\nLoaded {len(self.arrays)} array(s)")

    def _load_kmz(self, filename):

        with zipfile.ZipFile(filename, "r") as kmz:

            kml_name = None

            for name in kmz.namelist():

                if name.endswith(".kml"):
                    kml_name = name
                    break

            if kml_name is None:
                raise RuntimeError("No KML found inside KMZ.")

            data = kmz.read(kml_name)

        self._parse_kml(data)

    def _load_kml(self, filename):

        with open(filename, "rb") as f:

            data = f.read()

        self._parse_kml(data)

    def _parse_kml(self, data):

        root = ET.fromstring(data)

        namespace = {
            "kml": "http://www.opengis.net/kml/2.2"
        }

        for placemark in root.findall(".//kml:Placemark", namespace):

            name = placemark.find("kml:name", namespace)

            polygon = placemark.find(".//kml:coordinates", namespace)

            if polygon is None:
                continue

            coords = []

            for point in polygon.text.strip().split():

                lon, lat, *_ = point.split(",")

                coords.append((float(lat), float(lon)))

            self.arrays.append({

                "name": name.text,

                "coordinates": coords

            })

    def summary(self):

        print("\n==============================")
        print("SITE MODEL")
        print("==============================")

        for array in self.arrays:

            print(f"\n{array['name']}")
            print(f"Vertices : {len(array['coordinates'])}")