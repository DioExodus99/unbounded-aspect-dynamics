"""How do missing reports and mistaken recollection change the sedation inference?."""

from perspective_stats import run


def compute(root):
    yes,no,missing=24,5,23
    n=yes+no+missing
    out={"Attempted awakenings":n,"Uninformative attempts":missing}
    for false_yes in [0,3,6]:
        out[f"Lower experienced fraction with at most {false_yes} false affirmations"]=(yes-false_yes)/n
    out["Upper fraction if every explicit no is accurate"]=(yes+missing)/n
    out["Upper fraction if negative and missing reports can reflect forgetting"]=1.0
    return out


if __name__ == "__main__":
    run(compute)
