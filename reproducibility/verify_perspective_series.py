"""Re-run each of Phases 98–147 and compare the complete outputs with the deposited results."""
import argparse
import importlib
import json
import math
from pathlib import Path

from prepare_perspective_eeg import prepare


def same(actual,reference):
    if isinstance(reference,dict):
        return actual.keys()==reference.keys() and all(same(actual[k],v) for k,v in reference.items())
    if isinstance(reference,list):
        return len(actual)==len(reference) and all(same(a,b) for a,b in zip(actual,reference))
    if isinstance(reference,(float,int)):
        return math.isclose(actual,reference,abs_tol=1e-8,rel_tol=1e-6)
    return actual==reference


def verify(data):
    here=Path(__file__).resolve().parent
    prepare(data)
    for n in range(98,148):
        script,=here.glob(f"phase{n}_*.py")
        recorded=json.loads((here.parent/"results"/(script.stem+".json")).read_text())
        actual=importlib.import_module(script.stem).compute(data)
        if not same(actual,recorded):
            raise ValueError(f"Output differs for Phase {n}")
        print(f"Phase {n} reproduced",flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data",type=Path)
    verify(parser.parse_args().data)
