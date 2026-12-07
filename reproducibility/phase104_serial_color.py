"""Does later serial position preserve a color?."""
import numpy as np
from perspective_color import color
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=color(root,3).query("task=='color'")
    return {f"Last minus first hue error, set size {s} (degrees)":contrast(d[d.setsize==s],"target","error_deg",s,1) for s in (3,5)}


if __name__ == "__main__":
    run(compute)
