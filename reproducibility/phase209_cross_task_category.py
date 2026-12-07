"""Can category information be shared across a change in task relevance?."""

from perspective_stats import run


def compute(root):
    chance=.5
    return {"Two-category chance":chance,"Posterior accuracy reported above (approximate bound)":.95,"Prefrontal accuracy (approximate)":.70,"Prefrontal interval of reported generalization (seconds, approximate width)":.4-.2}


if __name__ == "__main__":
    run(compute)
