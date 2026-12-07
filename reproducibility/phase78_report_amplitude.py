"""Compare visible-minus-masked amplitude with and without target reporting."""
from zipfile import ZipFile

import numpy as np
import pandas as pd

from phase73_sleep_windows import command, summarize, verified

REGIONS = ("Frontal", "Parietal", "Occipital", "Ventral")
CONDITIONS = ["Visible-mask rep", "Invisible-mask rep",
              "visible-mask norep", "Invisible-mask norep"]


def compute(root):
    results = {}
    with ZipFile(verified(root, "univariate_barplot.zip")) as archive:
        for region in REGIONS:
            with archive.open(f"univariate_barplot/{region}_barplotData.csv") as member:
                table = pd.read_csv(member)
            if list(table) != CONDITIONS or table.shape != (20, 4) or not np.isfinite(table).all().all():
                raise ValueError(f"Unexpected amplitude table for {region}")
            report = table.iloc[:, 0] - table.iloc[:, 1]
            no_report = table.iloc[:, 2] - table.iloc[:, 3]
            results[region] = {"report": summarize(report), "no_report": summarize(no_report),
                               "paired_difference": summarize(report - no_report)}
    return results


if __name__ == "__main__":
    command(compute)
