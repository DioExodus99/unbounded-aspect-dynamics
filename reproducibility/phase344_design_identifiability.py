"""Does a study with both cues on every trial identify the Phase 245 interaction."""
from itertools import product
import numpy as np
from perspective_stats import run


def compute(root):
    cells=list(product((0,1),repeat=3))
    def row(a,b,t):return [1,a,b,t,a*b,a*t,b*t,a*b*t]
    x=np.array([row(*cell) for cell in cells])
    both=[i for i,(a,b,t) in enumerate(cells) if a*b==1]
    contrast=np.array([(-1)**(3-sum(cell)) for cell in cells])
    mask=np.zeros(8,dtype=int);mask[both]=1
    return {"Eight-cell design matrix rank":int(np.linalg.matrix_rank(x)),"Rank with only both-present timing cells":int(np.linalg.matrix_rank(x[both])),"Unmeasured cell means carrying nonzero contrast weight":int(((mask==0)&(contrast!=0)).sum()),"Largest change in contrast if one missing probability shifts by 0.1":float(max(abs(contrast[mask==0]))*.1)}


if __name__ == "__main__":
    run(compute)
