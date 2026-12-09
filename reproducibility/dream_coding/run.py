"""Rescore previously published cross-cohort forecasts using protocol-specific labels."""
import argparse
import csv
from hashlib import sha256
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
PRIOR = ROOT / "results" / "ion_action"
SUBSETS = {"all": None, "wake": (0,), "N1": (1,), "N2": (2,), "N1+N2": (1, 2)}
VIEWS = ("late", "mean", "unsigned", "signed", "reversed")
VIEW_TEXT = {
    "late": "the late window",
    "mean": "the mean of the two windows",
    "unsigned": "the mean and magnitude of the change",
    "signed": "the mean and signed change",
    "reversed": "the mean and signed change after swapping target windows",
}
HASHES = {
    "eeg_inputs.tsv": "d1f01db67f2b4b3f8ce477cb457991e735214e39d337d51ba095b09d02a0647c",
    "forecasts.tsv": "d3d6553d12a6ec6edf6e4350a4e8e108765092d06918faa65c5445b63d5518e9",
}


def read_inputs():
    for name, expected in HASHES.items():
        if sha256((PRIOR / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Input changed: {name}")
    records = pd.read_csv(PRIOR / "eeg_inputs.tsv", sep="\t").set_index("phase")
    forecasts = pd.read_csv(PRIOR / "forecasts.tsv", sep="\t")
    assert records.index.is_unique and len(records) == 554
    assert (forecasts.target == forecasts.phase.map(records.study)).all()
    probabilities = {}
    for (target, endpoint), group in forecasts.groupby(["target", "endpoint"]):
        tables = {c: group.pivot(index="phase", columns="model", values=c)
                  for c in ("p", "reversed_target_p")}
        assert set(tables["p"].index) == set(records.index[records.study == target])
        probabilities[target, endpoint] = tables
    return records, probabilities


def forecast(tables, phases, geometry, view):
    model = "signed" if view == "reversed" else view
    column = "reversed_target_p" if view == "reversed" else "p"
    prediction = tables[column].loc[phases, f"{geometry}_{model}"].to_numpy()
    assert np.all((prediction >= 0) & (prediction <= 1))
    return prediction


def dne(a, b):
    denominator = 1 + a*a + b*b
    point = np.array([2*a, 2*b, a*a + b*b - 1]) / denominator
    np.testing.assert_allclose(np.dot(point, point), 1, atol=1e-14)
    np.testing.assert_allclose(point[:2] / (1 - point[2]), [a, b], atol=1e-14)
    return point


def inventory(study, subset, rows):
    obs = rows.report.dropna()
    content = int((obs == 2).sum())
    no_content_zhang = int((obs == 0).sum()) if study == "zhang" else 0
    a = content / len(obs)
    lower = (obs > 0).mean()
    upper = lower + no_content_zhang / len(obs)
    first, last = dne(a, lower), dne(a, upper)
    angle = np.degrees(np.arctan2(np.linalg.norm(np.cross(first, last)), first @ last))
    row = dict(study=study, subset=subset, records=len(rows), missing=len(rows)-len(obs),
               observed=len(obs), people_all=rows.group.nunique(),
               people_scored=rows.loc[obs.index, "group"].nunique(), content=content,
               experience_without_recall=int((obs == 1).sum()) if study == "oudiette" else None,
               coded_no_experience=int((obs == 0).sum()) if study == "oudiette" else None,
               no_recalled_content_undifferentiated=no_content_zhang if study == "zhang" else None,
               content_rate=a, any_lower=lower, any_upper=upper, dne_endpoint_angle_deg=angle)
    for name, point in (("lower", first), ("upper", last)):
        row.update({f"{name}_{axis}": value for axis, value in zip("xyz", point)})
    return row


def person_means(values, groups, counts):
    return np.bincount(groups, weights=values) / counts


def decision(lower, upper):
    if upper < 0:
        return "sphere_lower"
    if lower > 0:
        return "comparator_lower"
    return "no_strict_order"


def sharp_bounds(sphere, comparator, known_positive, weights):
    at_zero = sphere**2 - comparator**2
    at_one = (1-sphere)**2 - (1-comparator)**2
    lower = np.where(known_positive, at_one, np.minimum(at_zero, at_one))
    upper = np.where(known_positive, at_one, np.maximum(at_zero, at_one))
    return float(weights @ lower), float(weights @ upper)


def add_questions(row, result, conditional):
    is_score = row["analysis"] == "reported_content"
    question = "recalled content" if is_score else "a hypothetical affirmative report"
    who = f'{row["people"]} people supplied {row["episodes"]} usable reports.'
    method = VIEW_TEXT[row["view"]]
    how = ("Average squared probability errors within person, then average people equally."
           if is_score else "For each unresolved report, allow either binary answer for both forecasts together. Average the paired extrema within person, then across people.")
    pairs = (
        ("Who supplied the reports?", who),
        (f"What is being compared for {question}?", f'Sphere and {row["comparator"]} forecasts using {method}. {result}'),
        ("Where were the reports collected?", f'Held-out {row["target"]} cohort, subset {row["subset"]}.'),
        ("Why does the coding matter?", "Both cohorts separately record reportable content." if is_score else "The Zhang/Wamsley coding leaves experience without content unresolved."),
        ("When were the predictors measured?", "The available early and late EEG windows spanned 50–30 and 30–10 seconds before the probe. This comparison uses " + method + "."),
        ("How was performance assessed?", how),
        ("If this result changes interpretation, what follows?", conditional),
    )
    return [dict(phase=row["phase"], question=q, answer=a) for q, a in pairs]


def write(rows, path):
    pd.DataFrame(rows).to_csv(path, index=False, sep="\t", na_rep="NA",
                               float_format="%.12g", quoting=csv.QUOTE_MINIMAL)


def run(out):
    out.mkdir(parents=True, exist_ok=True)
    records, predictions = read_inputs()
    inv, measured, bounds, questions = [], [], [], []
    for study in ("zhang", "oudiette"):
        for subset, stages in SUBSETS.items():
            rows = records.loc[records.study == study]
            if stages is not None:
                rows = rows.loc[rows.stage.isin(stages)]
            inv.append(inventory(study, subset, rows))
            rows = rows.dropna(subset=["report"])
            people, groups, counts = np.unique(rows.group, return_inverse=True, return_counts=True)
            weights = 1 / (len(people) * counts[groups])
            assert np.allclose(np.bincount(groups, weights=weights), 1/len(people))
            content = (rows.report == 2).to_numpy()
            # Use the same paired resamples across models in a given subset.
            boot = np.random.default_rng(1405914158).integers(len(people), size=(5000, len(people)))
            common = dict(target=study, subset=subset, episodes=len(rows), people=len(people))
            for view in VIEWS:
                table = predictions[study, "detail"]
                flat = forecast(table, rows.index, "flat", view)
                sphere = forecast(table, rows.index, "sphere", view)
                base = table["p"].loc[rows.index, "nuisance"].to_numpy()
                delta = person_means((sphere-content)**2 - (flat-content)**2, groups, counts)
                low, high = np.quantile(delta[boot].mean(axis=1), [0.025, 0.975])
                row = dict(phase=14059+len(measured), analysis="reported_content", **common,
                           view=view, comparator="ordinary", ordinary_brier=weights @ (flat-content)**2,
                           sphere_brier=weights @ (sphere-content)**2, baseline_brier=weights @ (base-content)**2,
                           difference=delta.mean(), bootstrap_low=low, bootstrap_high=high)
                measured.append(row)
                questions.extend(add_questions(row, f'Paired difference {delta.mean():+.5f}.',
                                               "The sign ranks the frozen forecasts for this subset. The participant interval describes sampling variability conditional on these fits."))
                if study != "zhang":
                    continue
                table = predictions[study, "any"]
                sphere = forecast(table, rows.index, "sphere", view)
                comparators = {"ordinary": forecast(table, rows.index, "flat", view),
                               "stage_eye": table["p"].loc[rows.index, "nuisance"].to_numpy()}
                for name, other in comparators.items():
                    lo, hi = sharp_bounds(sphere, other, content, weights)
                    row = dict(phase=14109+len(bounds), analysis="any_report_bounds", **common,
                               view=view, comparator=name, unresolved=int((~content).sum()),
                               difference_lower=lo, difference_upper=hi, decision=decision(lo, hi))
                    bounds.append(row)
                    conclusion = {"sphere_lower":"The sphere has lower error under every permitted assignment.",
                                  "comparator_lower":"The comparator has lower error under every permitted assignment.",
                                  "no_strict_order":"The bounds do not support a strict winner across all assignments."}
                    questions.extend(add_questions(row, f'Paired bounds [{lo:+.5f}, {hi:+.5f}].', conclusion[row["decision"]]))
    assert [r["phase"] for r in measured + bounds] == list(range(14059, 14159))
    assert len(questions) == 700
    write(measured, out / "content_scores.tsv")
    write(bounds, out / "experience_bounds.tsv")
    write(inv, out / "coding_and_dne.tsv")
    write(sorted(questions, key=lambda q: q["phase"]), out / "questions.tsv")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "results" / "dream_coding")
    run(parser.parse_args().out)
