"""How often did brain-based command following appear without a bedside response?."""

from perspective_stats import run


def compute(root):
    positive,total=60,241
    return {"Positive task-based fMRI or EEG despite absent observable command response":positive,"People without observable command response":total,
            "Fraction showing covert command following":positive/total,"Without a detected task response in this group":total-positive}


if __name__ == "__main__":
    run(compute)
