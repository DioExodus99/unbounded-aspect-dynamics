"""Apply the archived dual arithmetic to participant-level Phase 52 effects."""
import argparse
import hashlib
import io
import json
import math
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.io import loadmat

from phase52_trial_history import SOURCE_SHA256, subject_result


def dual_mean(pairs):
    # Encoded addition: [a|b] +D [c|d] = [a+c|b*d].
    # Dividing by encoded n = [n|2**n] takes the nth root on the right.
    left_sum = math.fsum(left for left, _ in pairs)
    right_product = math.prod(right for _, right in pairs)
    n = len(pairs)
    return left_sum / n, right_product ** (1 / n)


def analyze(path):
    with path.open("rb") as src:
        if hashlib.file_digest(src, "sha256").hexdigest() != SOURCE_SHA256:
            raise ValueError("Unexpected source archive")
    expected = json.loads((Path(__file__).resolve().parents[1] / "results/phase52_trial_history.json").read_text())
    effects = []
    with ZipFile(path) as zf:
        for sid in range(1, 25):
            source = io.BytesIO(zf.read(f"SCM1_Task/data/Subject{sid}.mat"))
            raw = loadmat(source, simplify_cells=True, variable_names=["BHV_SCM1"])
            effects.append(subject_result(raw["BHV_SCM1"]["DataChange"]))
    results = []
    for lag in range(3):
        # Use numeric magnitudes in fixed units (1 ms and 1 percentage point).
        pairs = [(row["rt_ms"][lag], math.exp2(row["accuracy_pp"][lag])) for row in effects]
        left, right = dual_mean(pairs)
        decoded = [left, math.log2(right)]
        benchmark = [expected["estimates"][key]["mean"][lag] for key in ("rt_ms", "accuracy_pp")]
        np.testing.assert_allclose(decoded, benchmark, atol=1e-10, rtol=0)
        results.append({"lag_trials": lag + 1, "encoded_pair": [left, right],
                        "decoded_pair_ms_pp": decoded})
    return {"participant_count": len(effects), "input_sha256": SOURCE_SHA256,
            "unit_scales": ["1 ms", "1 percentage point"], "lag_results": results}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    print(json.dumps(analyze(parser.parse_args().archive), indent=2, allow_nan=False))
