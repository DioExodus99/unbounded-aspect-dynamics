"""What changes a perspective, and what makes one possible?."""
from phase107_matched_visibility import compute as visibility
from phase142_covert_command import compute as command
from perspective_stats import run


def compute(root):
    clarity=visibility(root)["High minus low visibility, accuracy fraction"]["estimate"]
    observed=command(root)["Fraction showing covert command following"]
    # Two possible capacity/detection-rate pairs yield the same observable positive fraction.
    a=(observed,1.0)
    b=(1.0,observed)
    assert a[0]*a[1]==b[0]*b[1]==observed
    return {"First reading: clarity-associated accuracy difference (percentage points)":100*clarity,
            "Second reading: covert command following among bedside nonresponders (percent)":100*observed,
            "Positive fraction if capacity is limited and detection perfect":a[0]*a[1],
            "Positive fraction if capacity is universal and detection limited":b[0]*b[1]}


if __name__ == "__main__":
    run(compute)
