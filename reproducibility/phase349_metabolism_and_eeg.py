"""Compare complementary metabolic and electrical measurements in Hermann et al. (2021)."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold
from sklearn.preprocessing import StandardScaler

from perspective_stats import checked, run


def threshold_counts(frame, inclusive=False):
    high_pet = frame.pet.ge(3.18) if inclusive else frame.pet.gt(3.18)
    high_eeg = frame.eeg_label.eq("MCS")
    positive = frame.state.ne("VS/UWS")
    return {name: {"MCS_above": int((flag & positive).sum()),
                   "UWS_above": int((flag & ~positive).sum())}
            for name, flag in (("PET", high_pet), ("EEG", high_eeg),
                               ("either", high_pet | high_eeg), ("both", high_pet & high_eeg))}


def held_out_scores(frame):
    signals = frame[["pet", "eeg"]].to_numpy()
    label = frame.state.ne("VS/UWS").to_numpy(dtype=int)
    columns = {"PET": [0], "EEG": [1], "additive": [0, 1], "additive_and_product": [0, 1, 2],
               "curved_additive": [0, 1, 3, 4], "curved_additive_and_product": [0, 1, 2, 3, 4]}
    losses = {name: [] for name in columns}
    for seed in range(349, 359):
        folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=seed)
        replicate = {name: np.empty(len(label)) for name in columns}
        for train, test in folds.split(signals, label):
            scaler = StandardScaler().fit(signals[train])
            x_train = scaler.transform(signals[train])
            x_test = scaler.transform(signals[test])
            x_train = np.column_stack((x_train, x_train[:, 0] * x_train[:, 1], x_train ** 2))
            x_test = np.column_stack((x_test, x_test[:, 0] * x_test[:, 1], x_test ** 2))
            for name, indices in columns.items():
                model = LogisticRegression(C=1, solver="lbfgs", max_iter=300)
                model.fit(x_train[:, indices], label[train])
                prediction = model.predict_proba(x_test[:, indices])[:, 1]
                replicate[name][test] = (prediction - label[test]) ** 2
        for name in columns:
            losses[name].append(float(np.mean(replicate[name])))
    return {name: {"mean_Brier": float(np.mean(scores)),
                   "split_repeat_range": [min(scores), max(scores)]}
            for name, scores in losses.items()}


def summarize(frame):
    return {"participants": len(frame), "MCS": int(frame.state.ne("VS/UWS").sum()),
            "UWS": int(frame.state.eq("VS/UWS").sum()), "above_threshold": threshold_counts(frame),
            "held_out": held_out_scores(frame)}


def compute(root):
    """Recalculate aggregate comparisons using the released patient-level supplement."""
    path = checked(root, "mmc2.csv",
                   "2821daa5ab3815fe8e8148d38d6093b9601cbfbca5793c8a2571e51df8a2f15e")
    raw = pd.read_csv(path, sep=";", header=1, encoding="latin1")
    raw.columns = [" ".join(col.split()) for col in raw.columns]
    data = raw.rename(columns={"State of consciousness": "state",
        "Metabolic index of the best preserved hemisphere": "pet",
        "Out-of-sample SVM prediction": "eeg", "Out-of-sample SVM classification": "eeg_label",
        "Successful preprocessing": "preprocessing", "EEG/PET delay (days)": "delay"})
    eligible = data[data.state.isin(["VS/UWS", "MCS-", "MCS+"])]
    paired = eligible.dropna(subset=["pet", "eeg", "eeg_label"])
    assert (paired.eeg.ge(0.5) == paired.eeg_label.eq("MCS")).all()
    days = paired.delay.abs()
    assert days.notna().all()
    return {"source_records": len(data), "eligible": len(eligible), "paired": summarize(paired),
            "absolute_separation_days": {"minimum": int(days.min()), "median": float(days.median()),
                "maximum": int(days.max()), "same_day": int(days.eq(0).sum())},
            "records_on_PET_cutoff": int(paired.pet.eq(3.18).sum()),
            "inclusive_PET_cutoff_sensitivity": threshold_counts(paired, inclusive=True),
            "source_preprocessing_yes_sensitivity": summarize(paired[paired.preprocessing.eq("Yes")])}


if __name__ == "__main__":
    run(compute)
