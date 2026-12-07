"""How steep is the loss of perceived simultaneity across delays."""
import numpy as np
from timing_behavior import field,per,mean,matched,heldout
from perspective_stats import run


def compute(root):
    d=field(root,2);out={}
    for low,high in [(0,60),(60,130),(130,260),(260,510)]:
        out[f"{low} to {high} ms decline"]=mean(per(d,d.soa.abs()==low)-per(d,d.soa.abs()==high))
    return out


if __name__ == "__main__":
    run(compute)
