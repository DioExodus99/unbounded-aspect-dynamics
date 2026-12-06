"""Compare alternating pulse halves using the Phase 62 duration detector."""
import json
from statistics import median
from collections import Counter

from phase62_duration import args, durations, load_data


def compare(data):
    counts = Counter()
    widths = []
    for _, epochs in data:
        a, b = [durations(part, 12) for part in (epochs[::2], epochs[1::2])]
        for x, y in zip(a, b):
            counts[f"{int(x > 0)}{int(y > 0)}"] += 1
        widths.append([max(a), max(b)])
    intersection = counts["11"]
    union = intersection + counts["10"] + counts["01"]
    return {"site_pairs": {key: counts[key] for key in ("00","01","10","11")},
            "intersection_over_union": intersection / union if union else None,
            "median_absolute_difference_max_ms": median(abs(x-y) for x,y in widths),
            "run_maxima_alternating_halves_ms": widths}


if __name__ == "__main__":
    options = args()
    print(json.dumps(compare(load_data(options.bids, options.cache)), indent=2))
