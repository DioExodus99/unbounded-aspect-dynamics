"""Compare two explicit necessity claims and reproduce the clinical counts."""

import json
from fractions import Fraction
from itertools import product


def frequency(count, total):
    return {"count": count, "total": total, "percent": float(100 * Fraction(count, total))}


def main():
    rows = []
    for core, activity in product((0, 1), repeat=2):
        fixed_core = core * activity
        transferable = activity
        # The second coordinate is the positive-coordinate encoding from Phase 52.
        pair = [fixed_core, 2 ** transferable]
        decoded = [pair[0], pair[1].bit_length() - 1]
        if decoded != [fixed_core, transferable]:
            raise ArithmeticError("Encoded predictions did not round-trip")
        rows.append({
            "core_available": core,
            "process_active": activity,
            "core_and_process_predict_experience": fixed_core,
            "process_alone_predicts_experience": transferable,
            "dual_encoded_model_predictions": pair,
        })

    # Leave process activity unknown in the clinical case. Find all model
    # completions consistent with experience, conditional on accepting the report.
    no_insula = [r for r in rows if r["core_available"] == 0]
    result = {
        "model_truth_table": rows,
        "which_process_states_fit_reported_feeling_after_bilateral_insula_loss": {
            model: [r["process_active"] for r in no_insula if r[model] == 1]
            for model in ("core_and_process_predict_experience", "process_alone_predicts_experience")
        },
        "sources_and_descriptive_counts": {
            "pain_reports_after_insular_stimulation": {
                "doi": "10.1016/j.pain.2009.07.014",
                "stimulations_eliciting_pain": frequency(49, 472),
                "participants_reporting_evoked_pain": frequency(38, 142),
            },
            "feeling_reports_after_bilateral_insula_loss": {
                "doi": "10.1093/cercor/bhs077",
                "cases_examined_here": 1,
                "process_assay_in_this_case": None,
            },
            "pontine_target_overlap_by_selected_lesion_group": {
                "doi": "10.1212/WNL.0000000000003404",
                "coma_lesions": frequency(10, 12),
                "noncoma_lesions_including_peripheral_overlap": frequency(1, 24),
            },
        },
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
