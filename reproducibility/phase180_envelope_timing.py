"""Do alpha envelopes rise and fall together at the scale of seconds?."""
import numpy as np
from perspective_stats import mean
from action_models import sed,pair,state_cv
from perspective_stats import run


def compute(root):
    d=sed(root);d["excess"]=d.envelope-d.null_envelope
    return {"Sedation corrected temporal alignment":mean(d[d.state=="SED"].groupby("person").excess.mean()),
            "Sedation minus eyes closed, alignment surplus":pair(d,"excess","SED","EC")}


if __name__ == "__main__":
    run(compute)
