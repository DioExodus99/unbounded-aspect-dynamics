"""Does covert command following predict later function in acute injury?."""

from perspective_stats import run


def compute(root):
    pos,alln=16,104
    good_pos,observed_pos=7,16
    good_neg,observed_neg=12,84
    return {"Acute EEG response fraction":pos/alln,"12-month favorable outcome among EEG-positive with follow-up":good_pos/observed_pos,
            "Same outcome among EEG-negative with follow-up":good_neg/observed_neg,"Observed difference in outcome fractions":good_pos/observed_pos-good_neg/observed_neg,
            "Missing 12-month outcomes":alln-observed_pos-observed_neg}


if __name__ == "__main__":
    run(compute)
