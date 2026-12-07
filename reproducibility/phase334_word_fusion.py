"""Are prior findings about one syllable selective enough to generalize to words."""

from perspective_stats import run


def compute(root):
    from math import sqrt
    from scipy.stats import t
    n=21;stat=2.16
    return {"Standardized within-person reduction in word fusion":stat/sqrt(n),"Two-sided p using published rounded t":float(2*t.sf(abs(stat),n-1)),"Standardized congruent-accuracy site contrast from reported t=0":0.0}


if __name__ == "__main__":
    run(compute)
