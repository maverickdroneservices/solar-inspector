from pathlib import Path
import pandas as pd


def generate_report(results, report_path):
    """
    Generate a panel inspection report.
    """

    rows = []

    for image in results:

        filename = image["filename"]

        panels = image["panels"]

        if len(panels) == 0:

            rows.append({
                "Image": filename,
                "Panel": "",
                "Average": "",
                "Maximum": "",
                "Minimum": "",
                "Delta": "",
                "Status": "No Panels Found"
            })

            continue

        for p in panels:

            rows.append({

                "Image": filename,

                "Panel": p["panel"],

                "Average RAW": round(p["average"], 2),

                "Maximum RAW": round(p["maximum"], 2),

                "Minimum RAW": round(p["minimum"], 2),

                "Delta": round(p["delta"], 2),

                "Status": p["status"]

            })

    df = pd.DataFrame(rows)

    report_path = Path(report_path)

    report_path.parent.mkdir(exist_ok=True)

    df.to_excel(report_path, index=False)

    print(f"Report saved to: {report_path}")