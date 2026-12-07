"""Summarize ATP, blood flow and electrical measures in Natsubori et al. (2020)."""
import numpy as np
from openpyxl import load_workbook

from perspective_stats import checked, run


def cells(sheet, row, first, last):
    return [sheet.cell(row, column).value for column in range(first, last + 1)]


def compute(root):
    """Read source data for the sleep-state, transition and stimulation comparisons."""
    path = checked(root, "42003_2020_1215_MOESM6_ESM.xlsx",
                   "ddfe18610f04af23929fee94f5b5babb2d12d3ded8f8709d29796a95c2e4452f")
    book = load_workbook(path, data_only=True)
    atp, flow, transitions = (book[name] for name in ("Fig.2D", "Fig.2E", "Fig.2F"))
    animal_ids = cells(atp, 5, 3, 6)
    assert len(set(animal_ids)) == 4 and cells(flow, 5, 3, 6) == animal_ids
    state_changes = []
    for sheet in (atp, flow):
        assert [sheet.cell(row, 2).value for row in (6, 8)] == ["Wake", "REMS"]
        state_changes.append(np.subtract(cells(sheet, 8, 3, 6), cells(sheet, 6, 3, 6)))
    assert transitions["B4"].value == "Wake-to-NREMS"
    transition_changes = []
    for start, name in ((6, "ATP (Z-score)"), (26, "EEG delta power (Z-score)")):
        assert transitions.cell(start, 2).value == name
        assert cells(transitions, start, 3, 14) == list(range(1, 13))
        rows = range(start + 1, start + 5)
        assert [transitions.cell(r, 2).value for r in rows] == animal_ids
        window = np.array([cells(transitions, r, 3, 10) for r in rows])
        transition_changes.append(window[:, 4:].mean(axis=1) - window[:, :4].mean(axis=1))

    def paired_summary(first, second):
        return {"first_mean": float(first.mean()), "second_mean": float(second.mean()),
                "first_falls_and_second_rises": int(np.sum((first < 0) & (second > 0))),
                "animal_differences": [[round(float(x), 6), round(float(y), 6)]
                                       for x, y in zip(first, second)]}

    stim = book["Fig.1I"]
    latencies = {}
    for label, row, count in (("ATP_trough", 10, 7), ("calcium_peak", 20, 6),
                              ("blood_flow_peak", 30, 7)):
        assert stim.cell(row, 2).value == "50Hz"
        values = cells(stim, row, 3, 2 + count)
        assert stim.cell(row, 3 + count).value == count
        latencies[label] = {"n": count, "mean_seconds": float(np.mean(values))}
    return {"n_sleep_mice": len(animal_ids),
            "REM_minus_wake_ATP_and_flow_z": paired_summary(*state_changes),
            "wake_to_NREM_first16s_minus_last16s_ATP_and_EEG_delta_z":
                paired_summary(*transition_changes),
            "stimulation_marker_latencies": latencies}


if __name__ == "__main__":
    run(compute)
