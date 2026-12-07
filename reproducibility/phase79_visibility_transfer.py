"""Read published within-person fMRI classification accuracies for stimulus visibility."""
from zipfile import ZipFile

import numpy as np

from phase73_sleep_windows import command, summarize, verified
from phase78_report_amplitude import REGIONS


def read_scores(archive, member):
    with archive.open(member) as data:
        scores = np.loadtxt(data, delimiter=",")
    if scores.shape != (20,) or not np.all((0 <= scores) & (scores <= 100)):
        raise ValueError(f"Invalid participant accuracies in {member}")
    return summarize(scores)


def compute(root):
    results = {}
    with (ZipFile(verified(root, "Decoding.zip")) as within,
          ZipFile(verified(root, "cross_decod.zip")) as cross):
        for region in REGIONS:
            results[region] = {}
            for task in ("rep", "norep"):
                file = f"Decoding/{task}/{region}_{task}_Beta_mask_1roi.csv"
                results[region][f"within_{task}"] = read_scores(within, file)
                file = f"cross_decod/{region}_CrossDecod_train_on_{task}_99var.csv"
                results[region][f"transfer_from_{task}"] = read_scores(cross, file)
    return results


if __name__ == "__main__":
    command(compute)
