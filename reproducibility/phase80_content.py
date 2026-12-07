"""Summarize decoding of animals versus objects for visible images."""
from zipfile import ZipFile

from phase73_sleep_windows import command, verified
from phase78_report_amplitude import REGIONS
from phase79_visibility_transfer import read_scores


def compute(root):
    results = {}
    with ZipFile(verified(root, "AO_decode.zip")) as archive:
        for region in REGIONS:
            results[region] = {}
            for directory, task in (("rep", "rep"), ("noreport", "norep")):
                file = f"AO_decode/{directory}/{region}_{task}_Beta_mask_1roi_ao.csv"
                results[region][task] = read_scores(archive, file)
    return results


if __name__ == "__main__":
    command(compute)
