"""Can people report different clarity at the same display settings?."""
import numpy as np
from perspective_color import color
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=color(root).query("task=='visibility'")
    cells=d.groupby(["person","setsize","encoding"]).response
    varied=cells.nunique().ge(2)
    return {"Fraction of conditions with multiple ratings":mean(varied.groupby(level=0).mean()),
            "Typical within-condition rating SD":mean(cells.std().groupby(level=0).mean())}


if __name__ == "__main__":
    run(compute)
