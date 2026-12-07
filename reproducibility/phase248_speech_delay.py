"""Does syllable fusion require simultaneous physical onsets."""

from perspective_stats import run


def compute(root):
    bounds={"ba voice and ga face":(-34,173),"pa voice and ka face":(-25,136)}
    return {name+" fitted plateau width (ms)":high-low for name,(low,high) in bounds.items()}


if __name__ == "__main__":
    run(compute)
