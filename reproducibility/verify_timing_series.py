"""Recalculate Phases 248–347, including feature extraction from original EEG."""
import argparse
import importlib
import json
from pathlib import Path

from timing_waveforms import prep_sed, prep_dream
from verify_perspective_series import same


def verify(data):
    here=Path(__file__).resolve().parent
    prep_sed(data)
    prep_dream(data)
    for number in range(248,348):
        script,=here.glob(f"phase{number}_*.py")
        expected=json.loads((here.parent/"results"/(script.stem+".json")).read_text())
        actual=importlib.import_module(script.stem).compute(data)
        if not same(actual,expected):
            raise ValueError(f"Output differs for Phase {number}")
        print(f"Phase {number} reproduced",flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data",type=Path)
    verify(parser.parse_args().data)
