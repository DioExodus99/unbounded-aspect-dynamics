"""Does the site effect exceed changes in control speech responses."""

from perspective_stats import run


def compute(root):
    return {"Experiment 1, McGurk site contrast minus audio-only contrast (points)":(43-97)-(3-6),"Experiment 2, McGurk site contrast minus congruent contrast (points)":(59-80)-(3-2)}


if __name__ == "__main__":
    run(compute)
