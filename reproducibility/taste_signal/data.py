"""Load and verify the authors' processed tasting files from OSF."""
import argparse
import hashlib
import json
import re
import urllib.request
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
RECIPES = [(soup, salt) for soup in ("Egg", "Corn") for salt in ("Reduced-salt", "Regular")]
CUES = ["Label free", "Regular package", "Reduced-salt package"]
TARGETS = ["Saltiness", "Palatability"]
MODELS = ["HbO", "HbR", "linear_pair", "DNE", "quadratic_pair"]
NODES = ["all_cues", "regular_minus_unlabeled", "reduced_minus_unlabeled",
         "regular_minus_reduced", "paired_vs_rotated"]
IDS = np.arange(1, 31)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fetch(folder, manifest="sources.json"):
    folder.mkdir(exist_ok=True, parents=True)
    for name, info in json.loads((HERE / manifest).read_text()).items():
        path = folder / name
        if path.exists() and digest(path) == info["sha256"]:
            continue
        with urllib.request.urlopen(info["url"], timeout=90) as response:
            data = response.read()
        if hashlib.sha256(data).hexdigest() != info["sha256"]:
            raise ValueError(f"Source changed: {name}")
        path.write_bytes(data)


@dataclass
class Recipe:
    context: np.ndarray
    reports: np.ndarray
    signals: np.ndarray


def load(folder):
    sources = json.loads((HERE / "sources.json").read_text())
    for name, info in sources.items():
        if digest(folder / name) != info["sha256"]:
            raise ValueError(f"Unexpected SHA-256 for {name}")
    neural = pd.read_csv(folder / "Neural_behavior_Exp2.csv")
    behavior = pd.read_csv(folder / "BehavioralData_Exp2.csv").rename(columns={
        "sub": "Sub", "order": "Order", "Visual cue": "Visual_cue", "Deliciousness": "Palatability"})
    trial_key = ["Sub", "trigger"]
    neural_key = ["Sub", "Cond"]
    columns = ["file_No", "Order", "Soup", "Salty", "Visual_cue", *TARGETS]
    checked = [df.set_index(trial_key, verify_integrity=True).sort_index() for df in (neural, behavior)]
    pd.testing.assert_frame_equal(checked[0][columns], checked[1][columns])
    mismatches = int((checked[0]["Cond"] != checked[1]["Cond"]).sum())
    joined = neural.set_index(neural_key, verify_integrity=True).sort_index()
    sites = [s for s in neural if re.fullmatch(r"S\d+D\d+", s)]
    assert len(sites) == 34
    tables = []
    for kind in ("HbO", "HbR"):
        table = pd.read_csv(folder / f"allbeta{kind}.csv").rename(columns={"conditions": "Cond"})
        table = table.set_index(neural_key, verify_integrity=True).sort_index()
        assert table.index.equals(joined.index) and list(table) == sites
        tables.append(table)
    np.testing.assert_allclose(tables[0], joined[sites], rtol=5.1e-7, atol=1e-18, equal_nan=True)
    assert np.array_equal(tables[0].isna(), tables[1].isna())
    assert len(joined) == 360 and np.array_equal(neural.Sub.unique(), IDS)
    assert neural[TARGETS].isin(range(1, 8)).all().all()
    assert all(list(sorted(rows.Order)) == list(range(1, 13)) for _, rows in neural.groupby("Sub"))
    neural = neural.sort_values(["Sub", "Order"]).set_index(neural_key)
    neural["regular"] = (neural.Salty == "Regular").astype(int)
    contexts = ["regular_cue", "reduced_cue", "Order"]
    neural[contexts[0]] = neural.Visual_cue == CUES[1]
    neural[contexts[1]] = neural.Visual_cue == CUES[2]
    for label, group in [("previous", "Sub"), ("previous_same_soup", ["Sub", "Soup"])]:
        lag = neural.groupby(group)["regular"].shift()
        neural[label + "_regular"] = lag.fillna(0)
        neural[label + "_exists"] = lag.notna()
        contexts.extend([label + "_regular", label + "_exists"])
    names = ["median", *sites, *[sites[i] + "-" + sites[i+1] for i in range(0, 30, 2)]]
    recipes = []
    for soup, salt in RECIPES:
        trials = neural[(neural.Soup == soup) & (neural.Salty == salt)].copy()
        trials["cue_number"] = trials.Visual_cue.map(CUES.index)
        trials = trials.sort_values(["Sub", "cue_number"])
        assert np.array_equal(trials.index.get_level_values("Sub"), np.repeat(IDS, 3))
        assert np.array_equal(trials.cue_number, np.tile(np.arange(3), len(IDS)))
        native = np.stack([table.loc[trials.index].to_numpy() for table in tables], axis=-1)
        median = np.nanmedian(native, axis=1)
        median[np.isfinite(native).sum(axis=1) < 17] = np.nan
        spread = native[:, :30:2] - native[:, 1:30:2]
        signal = np.concatenate((median[:, None], native, spread), axis=1).reshape(30, 3, 50, 2)
        recipes.append(Recipe(trials[contexts].to_numpy(float).reshape(30, 3, -1),
                              trials[TARGETS].to_numpy(float).reshape(30, 3, 2), signal))
    audit = {"people": len(IDS), "matched_trials": len(neural), "native_sites": len(sites),
             "different_condition_codes": mismatches,
             "missing_values_per_chromophore": int(tables[0].isna().sum().sum()),
             "input_sha256": {name: info["sha256"] for name, info in sources.items()}}
    return recipes, names, audit


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    directory = parser.parse_args().directory
    fetch(directory)
    print(json.dumps(load(directory)[2], indent=2))
