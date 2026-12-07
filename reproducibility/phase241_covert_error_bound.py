"""Could a small false-positive rate account for every covert command response?."""
from phase142_covert_command import compute as source_counts
from perspective_stats import run


def compute(root):
    d=source_counts(root);q=d["Fraction showing covert command following"]
    out={"Observed positive fraction":q,"False-positive rate needed if all lacked task capacity":q}
    for f in (0.01,0.05,0.10):
        out[f"Lower capacity fraction if false positives at most {f:.0%}"]=max(0.,(q-f)/(1-f))
    return out


if __name__ == "__main__":
    run(compute)
