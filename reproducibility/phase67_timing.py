"""Assess overlap in recording-to-rest delay and the sole within-person report contrast."""
import json
import numpy as np
from phase66_prediction import load_features, held_out, person_brier


if __name__ == "__main__":
    runs, y, people, network, duration = load_features()
    delay = np.array([float(r["seconds_last_pulse_to_final_rest"]) for r in runs])
    ranges = {str(label): {"min":float(np.min(delay[y==label])), "median":float(np.median(delay[y==label])),
                           "max":float(np.max(delay[y==label]))} for label in (0,1)}
    low = max(v["min"] for v in ranges.values())
    high = min(v["max"] for v in ranges.values())
    both = (low <= delay) & (delay <= high)
    crossovers = []
    for person in sorted(set(people)):
        idx = np.where(people == person)[0]
        if len(set(y[idx])) == 2:
            crossovers.append([{"report":int(y[i]),"delay_s":float(delay[i]),
                                "max_duration_ms":round(200*duration[i,0])} for i in idx])
    x = (delay/300)[:, None]
    errors = {name:person_brier(y,held_out(m,y,people),people) for name,m in
              {"delay":x,"delay_spread_duration":np.c_[x,network[:,:1],duration]}.items()}
    print(json.dumps({"delay_by_report":ranges,"shared_range_s":[low,high],
                      "in_shared_range_by_report":[int(sum(both & (y == k))) for k in (0,1)],
                      "within_person_contrasts":crossovers,"brier":errors}, indent=2))
