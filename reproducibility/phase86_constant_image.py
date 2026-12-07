"""Within-trial changes in reports while a physical image remains on screen."""
import argparse
import hashlib
from pathlib import Path
from collections import Counter

import numpy as np
import pandas as pd
from scipy.io import loadmat

from phase83_ion_gradient import output

DIGESTS = {
    "OnlineBehavioralData.mat": "a1bae3165222313c91a6a4fadf5e3d5dfa29ba54ef716d5574d1bcc6280dedb8",
    "Data.mat": "6580514cc076f0de40f728177488eb5032f69df8c89cade0cd67f6ab4c5b05a3",
    "EEG.zip": "d7fff1c81d59ef32c136b986d47f079eb11d2ac848c00429861a031f1fc1e496",
}


def checked(root, name):
    path = root / name
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != DIGESTS[name]:
            raise ValueError(f"Unexpected data version: {name}")
    return path


def command(fn):
    parser = argparse.ArgumentParser(description=fn.__doc__)
    parser.add_argument("data", type=Path)
    output(fn(parser.parse_args().data))


def summary(v):
    values = np.asarray(v, dtype=float)
    if not len(values) or not np.isfinite(values).all():
        raise ValueError("Expected one finite value per eligible person")
    draws = np.random.default_rng(8397).choice(values, (5000, len(values))).mean(axis=1)
    return {"n": len(values), "mean": float(values.mean()),
            "participant_bootstrap95": np.quantile(draws, [.025,.975]).tolist()}


def online(root):
    people = loadmat(checked(root, "OnlineBehavioralData.mat"), simplify_cells=True)["Subjects"]
    audit = Counter()
    trials = []
    spells = []
    for person, wrapper in enumerate(people):
        data = wrapper["data"]
        for block in ("size", "location"):
            for trial in data[block]["trial"]:
                name, placement = Path(trial["image"]).stem.rsplit("_",1)
                labels = np.atleast_1d(trial["responses"])
                times = np.atleast_1d(trial["responseTime"]) / 1000
                if len(times) != len(labels) or not np.isnan(labels[-1]) or np.any(np.diff(times) < 0):
                    raise ValueError("Unexpected response alignment")
                key = (person, int(trial["trialID"]))
                cube = name.startswith("ViewFromAbove")
                pure = ("GREEN","BLUE") if cube else ("VASE","FACE")
                if not all(x in (*pure,"UNSURE") for x in labels[:-1]):
                    audit["display_error"] += 1
                    continue
                if not 59.5 <= times[-1] <= 60.5:
                    audit["off_duration"] += 1
                    continue
                audit["retained"] += 1
                # Before the first report the percept is unobserved. A repeated identical key is not a switch.
                sequence = []
                for state, time in zip(labels[:-1], times[:-1]):
                    if not sequence or state != sequence[-1][0]:
                        sequence.append((state, time))
                durations = Counter()
                for i, (state, time) in enumerate(sequence):
                    next_time = sequence[i+1][1] if i+1 < len(sequence) else times[-1]
                    dur = next_time - time
                    durations[state] += dur
                    spells.append((*key,state,dur,i+1 < len(sequence)))
                clear = [s for s,_ in sequence if s in pure]
                switches = sum(x!=y for x,y in zip(clear,clear[1:]))
                trials.append({"person":person,"trial":key[1],"family":"Cube" if cube else "FaceVase",
                               "image":name,"place":placement,"block":block,"mapping":data["Spreadsheet"],
                               "switches":switches,"pure_s":sum(durations[x] for x in pure),
                               "first_pure_s":durations[pure[0]],"unknown_s":times[-1]-sum(durations.values()),
                               "unsure_s":durations["UNSURE"],"total_s":times[-1]})
    frame = pd.DataFrame(trials)
    if frame.duplicated(["person","trial"]).any():
        raise ValueError("Duplicated trial")
    return frame, pd.DataFrame(spells,columns=["person","trial","state","duration","ended"]), dict(audit)


def compute(root):
    df, spells, audit = online(root)
    ended = spells[spells.ended]
    rapid = ended.duration.lt(.25).groupby(ended.person).mean()
    flagged = set(rapid[rapid.gt(.10)].index)
    result = {"quality_counts":audit}
    for family,g in df.groupby("family"):
        switched = g.switches.gt(0)
        result[family] = {"people":g.person.nunique(),"trials":len(g),"both_interpretations":int(switched.sum()),
                          "switches":int(g.switches.sum()),"trials_without_pure_report":int(g.pure_s.eq(0).sum()),
                          "per_person_fraction_with_both":summary(switched.groupby(g.person).mean()),
                          "sensitivity_exclude_frequent_rapid_changes":summary(
                              switched[~g.person.isin(flagged)].groupby(g.person).mean())}
    return result


if __name__ == "__main__":
    command(compute)
