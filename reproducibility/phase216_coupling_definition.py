"""Does a phase-based test agree with a measure of co-varying amplitude?."""

from perspective_stats import run


def compute(root):
    return {"Preregistered prefrontal phase analysis, BF01 lower":2.62,"Preregistered prefrontal phase analysis, BF01 upper":5.32,"Preferred stimulus groups showing exploratory prefrontal amplitude coupling":2}


if __name__ == "__main__":
    run(compute)
