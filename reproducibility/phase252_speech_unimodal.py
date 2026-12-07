"""How much apparent fusion could come from errors on one sensory channel."""

from perspective_stats import run


def compute(root):
    audio=.05;visual=.48
    return {"Largest mixture of the two reported unimodal error rates":max(audio,visual),"Sum-of-errors reference used in the paper":audio+visual,"Gap between the reference rates (percentage points)":100*(audio+visual-max(audio,visual)),"Width above summed reference (ms)":267+167}


if __name__ == "__main__":
    run(compute)
