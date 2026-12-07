"""Rebuild all 100 analyses from the source data and compare the deposited outputs."""
import argparse
import importlib
import json
from pathlib import Path

from prepare_action_sedation import prepare as prepare_sedation
from prepare_perspective_eeg import prepare as prepare_dream
from verify_perspective_series import same


def verify(data):
    here = Path(__file__).resolve().parent
    prepare_sedation(data)
    prepare_dream(data)
    for number in range(148, 248):
        script, = here.glob(f"phase{number}_*.py")
        expected = json.loads((here.parent / "results" / (script.stem + ".json")).read_text())
        actual = importlib.import_module(script.stem).compute(data)
        if not same(actual, expected):
            raise ValueError(f"Output differs for Phase {number}")
        print(f"Phase {number} reproduced", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", type=Path)
    verify(parser.parse_args().data)
