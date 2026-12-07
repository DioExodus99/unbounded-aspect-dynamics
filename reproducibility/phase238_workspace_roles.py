"""Are the affected links confined to one functional role in the proposed workspace?."""
import numpy as np
from action_workspace import sheet
from perspective_stats import run


def compute(root):
    w=sheet(root,2,0)
    out={"Gateway parcels in the full cortical role map":int((w>0).sum()),"Broadcaster parcels in the full cortical role map":int((w<0).sum())}
    for k,name in [(0,"decreasing"),(1,"increasing")]:
        mat=sheet(root,5,k)
        pts=np.flatnonzero(np.any(mat!=0,axis=1));c=pts[pts<len(w)]
        for tag,mask in [("gateway",w>0),("broadcaster",w<0),("outside",w==0)]:
            out[f"{name} unique cortical endpoints, {tag}"]=int(mask[c].sum())
    return out


if __name__ == "__main__":
    run(compute)
