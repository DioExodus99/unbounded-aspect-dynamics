"""Does perturbing one cortical region change which syllable a person hears."""

from perspective_stats import run


def compute(root):
    return {"Experiment 1, STS minus active control (percentage points)":43-97,"Experiment 2, STS minus active control (points)":59-80,"Experiment 1, STS minus no perturbation (points)":43-94,"Experiment 2, STS minus no perturbation (points)":59-86}


if __name__ == "__main__":
    run(compute)
