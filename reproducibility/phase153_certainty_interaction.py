"""Does certainty about noticing change meaning with the answer given?."""
import numpy as np
from scipy.stats import norm
from action_ib import trials, rate, balanced
from perspective_stats import run


def compute(root):
    d=trials(root,3)
    p=d.groupby(["seen",d.certainty.eq(3)]).correct.mean()
    no=p.loc[(False,True)]-p.loc[(False,False)];yes=p.loc[(True,True)]-p.loc[(True,False)]
    return {"Maximal-minus-lower confidence, noticing yes":yes,"Maximal-minus-lower confidence, noticing no":no,"Difference of these two accuracy shifts":yes-no}


if __name__ == "__main__":
    run(compute)
