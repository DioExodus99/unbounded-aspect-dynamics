"""How much does the net integration score depend on one connection?."""
import numpy as np
from action_workspace import sheet, edges
from perspective_stats import run


def compute(root):
    a=edges(sheet(root,5,0));b=edges(sheet(root,5,1))
    v=np.r_[a[a!=0],b[b!=0]];total=v.sum();deleted=total-v
    return {"Original selected-edge score sum":float(total),"Minimum sum after deleting one edge":float(deleted.min()),"Maximum sum after deleting one edge":float(deleted.max()),"Deletions reversing the original sign":int((np.sign(deleted)!=np.sign(total)).sum()),"Distinct deletions":len(v)}


if __name__ == "__main__":
    run(compute)
