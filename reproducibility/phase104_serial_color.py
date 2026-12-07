"""Does later serial position preserve a color?."""
import numpy as np
from perspective_color import color
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=color(root,3).query("task=='color'")
    out={}
    for size in (3,5):
        all_trials=d[d.setsize==size]
        label=f"Last minus first hue error, set size {size} (degrees)"
        out[label]=contrast(all_trials,"target","error_deg",size,1)
        out[label+" excluding practice"]=contrast(all_trials[all_trials.block==4],"target","error_deg",size,1)
    return out


if __name__ == "__main__":
    run(compute)
