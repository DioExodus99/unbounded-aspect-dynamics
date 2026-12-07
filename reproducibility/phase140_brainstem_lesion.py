"""Do focal brainstem lesions constrain where arousal is supported?."""

from perspective_stats import run


def compute(root):
    coma_hit,coma_n=10,12
    control_edge,control_n=1,24
    return {"Coma lesions involving identified region":coma_hit/coma_n,"Control lesions involving region, including peripheral overlap":control_edge/control_n,
            "Difference in overlap fractions":coma_hit/coma_n-control_edge/control_n,"Coma lesions sparing identified region":coma_n-coma_hit}


if __name__ == "__main__":
    run(compute)
