"""Does task ease track clarity across serial positions?."""
import numpy as np
from perspective_color import color
from perspective_stats import mean, contrast
from perspective_stats import run


def compute(root):
    d=color(root,3).query("setsize==5 and task in ['visibility','difficulty']")
    c=d.groupby(["person","task","target"]).response.mean().unstack()
    g=(c[5]-c[1]).unstack()
    return {"Last minus first clarity (points)":mean(g.visibility),
            "Last minus first ease (points)":mean(g.difficulty),
            "Clarity shift minus ease shift (points)":mean(g.visibility-g.difficulty)}


if __name__ == "__main__":
    run(compute)
