"""Combine the two recall contrasts and calculate an exact sign-test design for a new cohort."""
import json
from pathlib import Path
from scipy.stats import binom

ROOT = Path(__file__).resolve().parents[1]


def first_design(probability):
    for n in range(2, 1001):
        # Equal binomial tails under the null. Extreme rejection counts are symmetric.
        lower = next((k for k in range(n//2, -1, -1) if binom.cdf(k,n,.5) <= .025), None)
        if lower is None:
            continue
        upper = n-lower
        power = binom.cdf(lower,n,probability) + binom.sf(upper-1,n,probability)
        if power >= .80:
            return {"assumed_fraction_better":probability,"independent_non_tied_people":n,
                    "upper_rejection_count":upper,"power":float(power)}
    raise ValueError("Target power not reached in search range")


if __name__ == "__main__":
    names = ["phase69_sleep_recall.json","phase70_external_sleep.json"]
    gains = []
    for name in names:
        models = json.loads((ROOT/"results"/name).read_text())["scores"]
        gains.append(models["mean_alpha"]["brier"] - models["mean_alpha_and_timing"]["brier"])
    print(json.dumps({"timing_brier_gain_home_lab":gains,
                      "design":[first_design(p) for p in (.65,.70,.75)]},indent=2))
