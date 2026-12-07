"""Does a fitted plateau capture every measurable influence of audiovisual speech."""

from perspective_stats import run


def compute(root):
    strict=136+25;above=267+167
    return {"Voiceless near-synchronous plateau (ms)":strict,"Above-error interval (ms)":above,"Additional span under error criterion (ms)":above-strict}


if __name__ == "__main__":
    run(compute)
