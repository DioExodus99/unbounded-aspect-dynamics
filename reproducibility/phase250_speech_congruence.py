"""Does stimulus agreement affect apparent simultaneity at zero delay."""

from perspective_stats import run


def compute(root):
    return {"Voiced congruent minus incongruent (percentage points)":98-74,"Voiceless congruent minus incongruent (points)":95-80}


if __name__ == "__main__":
    run(compute)
