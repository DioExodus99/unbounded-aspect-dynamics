"""Transfer the Phase 69 models to an independent N2 recall dataset without refitting."""
import argparse
from collections import Counter
import json
from pathlib import Path
import zipfile
import numpy as np
from phase69_sleep_recall import arrays, evaluate, extract, forecast, MODELS, verify

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    verify(args.archive, "f4fba4f3b78ce13d54ad424ed2c09aef")
    root = Path(__file__).resolve().parents[1]
    home = json.loads((root / "results/phase69_sleep_recall.json").read_text())["features"]
    with zipfile.ZipFile(args.archive) as z:
        records = z.read("Dream_YoungAdults/Records.csv").decode("utf-8-sig")
        lab,excluded = extract(z,records,home=False)
    x,y,people = arrays(home)
    lab_x,lab_y,lab_people = arrays(lab)
    pred = {name:forecast(x,y,people,lab_x,n) for n,name in enumerate(MODELS)}
    if len(set(lab_people)) != len(lab_people):
        raise ValueError("External participant bootstrap expects exactly one report per person")
    improvement = ((lab_y-pred["mean_alpha"])**2 - (lab_y-pred["mean_alpha_and_timing"])**2)
    sampled = np.random.default_rng(70001).choice(improvement,(10000,len(improvement)),replace=True)
    interval = np.quantile(sampled.mean(axis=1),[0.025,0.975]).tolist()
    print(json.dumps({"excluded":excluded,"subjects":len(set(lab_people)),"label_counts":Counter(int(v) for v in lab_y),
                      "scores":evaluate(lab_y,lab_people,pred),"brier_gain_from_timing":float(improvement.mean()),
                      "paired_bootstrap_95_percent_interval":interval,"features":lab},indent=2))
