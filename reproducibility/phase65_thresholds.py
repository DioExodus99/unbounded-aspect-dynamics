"""Evaluate a fixed threshold grid and check whether response orders can be compared."""
import json
from collections import defaultdict
import numpy as np
from phase62_duration import args, load_data


def pattern(epochs, k):
    positive, negative = (epochs > 0).sum(axis=0) >= k, (epochs < 0).sum(axis=0) >= k
    sustained = (positive[1:] & positive[:-1]) | (negative[1:] & negative[:-1])
    sites = [int(np.flatnonzero(col)[0]) for col in sustained.T if col.any()]
    return len(sites), len(set(sites)) > 1


def audit(data):
    result = []
    for k in range(20, 27):
        strata = defaultdict(set)
        informative = [0, 0]
        for row, ep in data:
            spread, ordered = pattern(ep, k)
            if ordered:
                label = int(row["experience"])
                strata[spread].add(label)
                informative[label] += 1
        result.append({"votes_of_32": k, "ordered_no_reported_experience": informative[0],
                       "ordered_reported_experience": informative[1],
                       "ordered_spreads_with_both_labels": sorted(n for n, v in strata.items() if len(v) == 2)})
    return result


if __name__ == "__main__":
    options = args()
    print(json.dumps(audit(load_data(options.bids, options.cache)), indent=2))
