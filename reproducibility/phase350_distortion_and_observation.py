"""Measure how collapsing visibility ratings changes the fraction called seen."""
import math

from perspective_mask import trials
from perspective_stats import run


def visual_angle_degrees(width, distance):
    """Angular width of a centered, front-facing target using the same length units."""
    return math.degrees(2 * math.atan2(width / 2, distance))


def report_summary(frame):
    counts = frame.groupby(["person", "pas"]).size().unstack(fill_value=0)
    counts = counts.reindex(columns=[1, 2, 3, 4], fill_value=0)
    fractions = counts.div(counts.sum(axis=1), axis=0)
    return {
        "participants": len(counts),
        "rated_trials": int(counts.to_numpy().sum()),
        "glimpse_trials": int(counts[2].sum()),
        "any_glimpse_or_clearer_person_mean": float(fractions[[2, 3, 4]].sum(axis=1).mean()),
        "some_identifiable_detail_or_clearer_person_mean": float(fractions[[3, 4]].sum(axis=1).mean()),
        "person_mean_glimpse_only": float(fractions[2].mean()),
        "participants_reporting_a_glimpse": int((counts[2] > 0).sum()),
    }


def compute(root):
    """Apply both reporting thresholds to each scored and rated trial from the two tasks."""
    all_trials = trials(root)
    selected = all_trials[all_trials.task.isin(["a", "c"])]
    rated = selected.dropna(subset=["pas"])
    summaries = {task: report_summary(group) for task, group in rated.groupby("task")}
    summaries["combined"] = report_summary(rated)
    for result in summaries.values():
        difference = (result["any_glimpse_or_clearer_person_mean"]
                      - result["some_identifiable_detail_or_clearer_person_mean"])
        assert math.isclose(difference, result["person_mean_glimpse_only"], abs_tol=1e-12)
    distances = (500, 1000)
    angles = [visual_angle_degrees(10, d) for d in distances]
    assert all(math.isclose(a, visual_angle_degrees(1, d / 10)) for a, d in zip(angles, distances))
    return {"reports": summaries, "scored_trials_missing_a_rating": int(selected.pas.isna().sum()),
            "hypothetical_geometry": {"width_mm": 10, "distances_mm": list(distances),
                                      "angular_width_degrees": angles}}


if __name__ == "__main__":
    run(compute)
