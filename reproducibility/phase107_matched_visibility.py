"""Does visibility distinguish accuracy at matched mask delays?."""
import numpy as np
from perspective_mask import trials, fits
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=trials(root).dropna(subset=["pas"]).copy()
    d["clear"]=(d.pas>=3).astype(int)
    return {"High minus low visibility, accuracy fraction":contrast(d,"clear","correct",1,0,["task","contrast","soa"])}


if __name__ == "__main__":
    run(compute)
