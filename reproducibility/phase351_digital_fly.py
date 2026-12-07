"""Recalculate feeding-screen performance from Fig. 2c of Shiu et al. (2024)."""
import json


def summarize():
    # Counts of distinct cell types. "Positive" means rostrum extension.
    true_positive, false_positive = 10, 1
    false_negative, true_negative = 4, 91
    positive = true_positive + false_negative
    negative = true_negative + false_positive
    total = positive + negative
    sensitivity = true_positive / positive
    specificity = true_negative / negative
    return {
        "source": "https://doi.org/10.1038/s41586-024-07763-9",
        "source_panel": "Figure 2c, 50 Hz computational activation",
        "counting_unit": "cell type",
        "cell_types": total,
        "true_positive": true_positive,
        "false_positive": false_positive,
        "false_negative": false_negative,
        "true_negative": true_negative,
        "accuracy": (true_positive + true_negative) / total,
        "always_predict_no_extension_accuracy": negative / total,
        "positive_predictive_value": true_positive / (true_positive + false_positive),
        "sensitivity": sensitivity,
        "specificity": specificity,
        "balanced_accuracy": (sensitivity + specificity) / 2,
    }


if __name__ == "__main__":
    print(json.dumps(summarize(), indent=2))
