"""Summarize the published face-distortion counts, retaining their unit of observation."""
import json

from scipy.stats import binomtest, fisher_exact


def compute():
    # Parvizi et al. (2012), Results, "EBS and distortion of conscious visual face perception".
    case = {"selected_right_site": [7, 7], "same_site_sham": [0, 4], "nearby_site": [0, 3]}
    # Rangarajan et al. (2014), Results, Figure 3 and Table 1. Participant S2 is the earlier case.
    series = {"right": [5, 5], "left": [0, 5]}
    fractions = {}
    for side, (affected, total) in series.items():
        ci = binomtest(affected, total).proportion_ci(confidence_level=0.95, method="exact")
        fractions[side] = {"people_reporting_face_change": affected, "people_examined": total,
                           "fraction": affected / total, "exact95": [ci.low, ci.high]}
    return {"case_trials_changed_then_examined": case,
            "case_fraction_difference_selected_minus_sham": case["selected_right_site"][0] /
                case["selected_right_site"][1] - case["same_site_sham"][0] / case["same_site_sham"][1],
            "case_series_people": fractions,
            "overlapping_people": 1, "distinct_people_across_reports": sum(v[1] for v in series.values()),
            "hemisphere_table_two_sided_fisher_p": float(fisher_exact(
                [[positive, total - positive] for positive, total in series.values()]).pvalue)}


if __name__ == "__main__":
    print(json.dumps(compute(), indent=2, allow_nan=False))
