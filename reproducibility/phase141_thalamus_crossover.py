"""Can central thalamic stimulation change behavior within the same person?."""

from perspective_stats import run


def compute(root):
    # Table 3 of the published secondary analysis, human datasets 7–9.
    scores={"oral feeding":(329,310),"limb movement":(217,209),"arousal":(227,222)}
    return {"Independent people in these three comparisons":1,**{f"DIC reduction after adding stimulation, {k}":a-b for k,(a,b) in scores.items()}}


if __name__ == "__main__":
    run(compute)
