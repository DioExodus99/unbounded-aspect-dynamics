"""Supplemental design examples, in dimensionless units only."""
import csv
from itertools import product,permutations
from pathlib import Path
import sys
import numpy as np
from inputs import OUT
from models import filt

folder=Path(sys.argv[1])/OUT
words="does order change memory".split()
orders=sorted(" ".join(p) for p in permutations(words))
assert len(set(orders))==24
(folder/"orders.txt").write_text("\n".join(orders)+"\n")

with (folder/"pairs.tsv").open("w") as dest:
    writer=csv.writer(dest,delimiter="\t",lineterminator="\n")
    writer.writerow(["mode","opening","finish",*(f"bin{i}" for i in range(1,9)),
                     "start_total","finish_total","peak","trough","state4","state8"])
    for name,c in [("simple",0),("point",.25),("range",2*.16*.36/(.16+.36))]:
        pulse=np.array([1,-1,-c,c])*.3
        traces={}
        for x,y in product([1,-1],repeat=2):
            d=np.r_[x*pulse,y*pulse]
            z=filt(d,.5)
            stream=1+d
            pm=stream.reshape(2,4).sum(axis=1)
            # The two halves have identical value multisets at either setting.
            for half in stream.reshape(2,4):
                np.testing.assert_allclose(sorted(half),sorted(1+pulse),atol=1e-12)
            assert np.allclose(pm,[4,4])
            traces[x,y]=z
            label=lambda v:"high first" if v==1 else "low first"
            writer.writerow([name,label(x),label(y),*[round(t,10) for t in [*stream,*pm,max(stream),min(stream),z[3],z[7]]]])
        if name=="point":
            for y in (1,-1):
                assert np.allclose(traces[1,y][4:],traces[-1,y][4:])
        for x in (1,-1):
            assert np.allclose(traces[x,1][:4],traces[x,-1][:4])
# Swapped linear stages give identical full traces in this model.
for r,s in product([.1,.3,.5,.7,.9],repeat=2):
    probe=np.r_[1.,-1.,-.25,.25,-1.,1.,.25,-.25]
    assert np.allclose(filt(filt(probe,r),s),filt(filt(probe,s),r),rtol=0,atol=1e-12)
print("12 paired designs and 25 two-stage order checks passed.")
