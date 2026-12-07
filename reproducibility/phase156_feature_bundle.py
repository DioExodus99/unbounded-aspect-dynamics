"""Does remembering several features require treating an object as all-or-none?."""
import numpy as np
from scipy.stats import norm
from action_ib import trials, rate, balanced
from perspective_stats import run


def compute(root):
    d=trials(root,5).query("present and not seen")
    k=d[["shape","location","color"]].sum(axis=1)
    return {**{f"Fraction with {i} of three features correct":rate(k==i) for i in range(4)},"All-three under independent guesses":.125,"All-three under independent observed marginal accuracies":float(d[["shape","location","color"]].mean().prod())}


if __name__ == "__main__":
    run(compute)
