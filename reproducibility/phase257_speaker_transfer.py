"""Do cues from one talker transfer across the others without a baseline adjustment."""
import numpy as np
from perspective_stats import run


def compute(root):
    # Rows are auditory fast/normal/clear. Columns are talker, then visual style.
    v=np.array([[16,11.3,10,16.7,10,6.7,36.7,22,25.7],
                [23.3,11,9,30.7,18,17.3,30,18,19.3],
                [22,9,5,37,24,12.3,62.3,39,41]]).reshape(3,3,3)

    out={}
    for j,k in enumerate(("M.J.","P.B.","L.J.")):
        pred=np.delete(v,j,axis=1).mean(1);target=v[:,j,:]
        out[k+" mean absolute error across 9 cells (percentage points)"]=float(np.abs(pred-target).mean())
        out[k+" mean signed prediction error"]=float((pred-target).mean())
    return out


if __name__ == "__main__":
    run(compute)
