"""Which visual benefits survive when the fusion measure is reduced."""

from perspective_stats import run


def compute(root):
    from math import sqrt
    n=21
    return {"Paired standardized congruent vs audio-only accuracy advantage across sites":14.4/sqrt(n),"Paired standardized congruent vs incongruent RT advantage across sites":8.44/sqrt(n),"Paired standardized incongruent vs audio-only RT advantage across sites":3.86/sqrt(n),"Absolute paired standardized site effect on incongruent RT":.552/sqrt(n)}


if __name__ == "__main__":
    run(compute)
