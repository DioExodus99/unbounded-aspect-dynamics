"""Compare observed durations with a trial-level random polarity control."""
import json
from collections import Counter

import numpy as np
from phase62_duration import args, durations, load_data


def evaluate(data, repeats=1999):
    rng = np.random.default_rng(64001)
    counts = Counter(row["participant"] for row, _ in data)
    weights = np.array([1 / counts[r["participant"]] / len(counts) for r, _ in data])
    observed = weights @ [max(durations(ep, 23)) for _, ep in data]
    null = np.zeros(repeats)
    for w, (_, epochs) in zip(weights, data):
        # One sign for an entire pulse preserves its cross-site and temporal relationships.
        signs = rng.choice([-1, 1], size=(repeats, len(epochs)))
        for i, flip in enumerate(signs):
            null[i] += w * max(durations(epochs * flip[:, None, None], 23))
    tail = np.count_nonzero(null >= observed - 1e-9)
    return {"observed_equal_person_max_ms": float(observed), "repeats": repeats,
            "null_median_ms": float(np.median(null)), "null_95th_percentile_ms": float(np.quantile(null, .95)),
            "at_least_observed": int(tail), "one_sided_reference_fraction": (1+int(tail))/(1+repeats)}


if __name__ == "__main__":
    options = args()
    print(json.dumps(evaluate(load_data(options.bids, options.cache)), indent=2))
