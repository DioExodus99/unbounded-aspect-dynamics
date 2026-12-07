"""Does adding prefrontal activity always improve decoding from posterior activity?."""

from perspective_stats import run


def compute(root):
    bf={"iEEG face vs object":1.94e4,"MEG face vs object":3.05,"iEEG face orientation":1205,"MEG face orientation":3.26}
    return {**{f"Bayes factor favoring no decoding increase, {k}":v for k,v in bf.items()},"Listed comparisons favoring no increase":sum(v>1 for v in bf.values())}


if __name__ == "__main__":
    run(compute)
