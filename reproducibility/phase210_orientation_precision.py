"""Does decoding an object category guarantee access to its orientation?."""

from perspective_stats import run


def compute(root):
    chance=1/3
    return {"Three-way chance":chance,"Approximate posterior iEEG accuracy above chance":.95-chance,"Approximate posterior MEG accuracy above chance":.75-chance,"Approximate prefrontal MEG accuracy above chance":.35-chance}


if __name__ == "__main__":
    run(compute)
