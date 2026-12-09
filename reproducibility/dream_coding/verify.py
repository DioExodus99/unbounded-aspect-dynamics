"""Check published results independently of the analysis implementation."""
import argparse
from collections import Counter
from itertools import product
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
PRIOR = ROOT / "results/ion_action"
ARCHIVES = {
    "zhang": ("00b17e29bd1776a4b77fa978b018a21969b3ad588fd76b0a15998126ef90b64c",
              "b0eea781486d929544c73e0bd5537d52d301c6b423f5710c09b9e3e5583e784f"),
    "oudiette": ("238450b2ad7653d6b82ab2b30ae0f3a150dde75ec4fbbded93b5fee99e58a0e6",
                "d4a38c8df70d2d9b50075736a673250cae1d05188648427b945b1ae9887abb3e"),
}


def verify_archives(folder, records):
    for study, (archive_hash, description_hash) in ARCHIVES.items():
        path = folder / (study + ".zip")
        digest = sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(chunk)
        assert digest.hexdigest() == archive_hash
        with ZipFile(path) as z:
            names = {Path(n).name: n for n in z.namelist() if "__MACOSX" not in n}
            assert sha256(z.read(names["ExperimentalDescription.txt"])).hexdigest() == description_hash
            raw = pd.read_csv(BytesIO(z.read(names["Records.csv"])))
        ours = records[records.study == study]
        assert Counter(zip(raw["Last sleep stage"], raw.Experience.fillna(-1))) == Counter(zip(ours.stage, ours.report.fillna(-1)))
        assert raw["Subject ID"].nunique() == ours.group.nunique()


def verify(out, archives):
    def read(path):
        return pd.read_csv(path, sep="\t")
    records = read(PRIOR / "eeg_inputs.tsv")
    measured, bounds, inv, questions = [read(out / (name+".tsv")) for name in (
        "content_scores", "experience_bounds", "coding_and_dne", "questions")]
    assert list(measured.phase) + list(bounds.phase) == list(range(14059, 14159))
    assert list(measured.groupby(["target", "subset", "view"]).size().unique()) == [1]
    assert list(bounds.groupby(["subset", "view", "comparator"]).size().unique()) == [1]
    assert questions.phase.nunique() == 100 and len(questions) == 700
    for _, q in questions.groupby("phase"):
        assert tuple(x.split()[0] for x in q.question) == ("Who","What","Where","Why","When","How","If")
        assert q.answer.notna().all()
    if archives:
        verify_archives(archives, records)
    archive_scores = read(PRIOR / "scores.tsv").query("endpoint == 'detail'").set_index(["target", "model"])
    for r in measured[measured.subset == "all"].itertuples():
        for model, score in [("flat", r.ordinary_brier), ("sphere", r.sphere_brier)]:
            reversed_time = r.view == "reversed"
            model += "_" + ("signed" if reversed_time else r.view)
            score_col = "reverse_target_brier" if reversed_time else "brier"
            assert abs(score - archive_scores.loc[(r.target, model), score_col]) < 2e-10
        assert abs(r.baseline_brier - archive_scores.loc[(r.target,"nuisance"),"brier"]) < 2e-10

    # Each of the six unresolved N1 records can be assigned independently (64 cases).
    # Here the full loss is computed afresh for each assignment.
    group = records.query("study == 'zhang' and stage == 1").set_index("phase")
    unknown = np.flatnonzero(group.report.to_numpy() == 0)
    assert len(unknown) == 6
    probs = read(PRIOR / "forecasts.tsv").query("target == 'zhang' and endpoint == 'any'")
    for r in bounds[bounds.subset == "N1"].itertuples():
        rev = r.view == "reversed"
        view = "signed" if rev else r.view
        values = "reversed_target_p" if rev else "p"
        table = probs.pivot(index="phase", columns="model", values=values).loc[group.index]
        p = table["sphere_"+view].to_numpy()
        if r.comparator == "ordinary":
            other = table["flat_"+view].to_numpy()
        else:
            other = probs[probs.model == "nuisance"].set_index("phase").loc[group.index, "p"].to_numpy()
        results = []
        for assignment in product((0, 1), repeat=len(unknown)):
            labels = np.ones(len(group))
            labels[unknown] = assignment
            delta = pd.Series((p-labels)**2 - (other-labels)**2, index=group.index)
            results.append(delta.groupby(group.group).mean().mean())
        np.testing.assert_allclose([min(results), max(results)], [r.difference_lower, r.difference_upper], atol=2e-11)
    for r in inv.itertuples():
        pts = []
        for prefix, truth in [("lower", r.any_lower), ("upper", r.any_upper)]:
            point = np.array([getattr(r, f"{prefix}_{axis}") for axis in "xyz"])
            np.testing.assert_allclose(np.linalg.norm(point), 1, atol=2e-11)
            np.testing.assert_allclose(point[:2] / (1-point[2]), [r.content_rate, truth], atol=2e-11)
            pts.append(point)
        expected = 2*np.degrees(np.arcsin(np.linalg.norm(pts[0]-pts[1])/2))
        assert abs(expected-r.dne_endpoint_angle_deg) < 1e-9
    print("Verified 100 phases, 700 questions, all-stage published scores, ten exhaustive N1 bounds and ten DNE pairs.")
    if archives:
        print("Both original archives, coding documents and stage-by-report counts verified.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "results/dream_coding")
    parser.add_argument("--archives", type=Path, help="Directory with the original zhang.zip and oudiette.zip")
    args = parser.parse_args()
    verify(args.out, args.archives)
