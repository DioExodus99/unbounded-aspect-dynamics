"""Unnumbered follow-up. A designed ambiguity, with dimensionless model units."""
import numpy as np
import sys
import csv
w = csv.writer(sys.stdout, delimiter='\t',lineterminator='\n')
w.writerow(['field_gain','offset_rms','max_baseline_gap','baseline_corr','direct_slope','common_slope','ideal_slope_gap'])
rng = np.random.default_rng(718)
x,h,e,d = rng.standard_normal((4,4096))
a,b,c = .7,.5,.6
# Make the artificial intervention orthogonal to all spontaneous inputs.
basis = np.stack([np.ones(len(x)),x,h,e],axis=1)
d -= basis@np.linalg.lstsq(basis,d,rcond=None)[0]
d /= np.sqrt(np.mean(d*d))
field = a*x+b*h
for g in [-.5,0,.25,.5,1]:
    direct = c*x+g*field+e
    shared = (c+g*a)*x+g*b*h+e
    gap = abs(direct-shared).max()
    assert gap < 1e-12
    for amp in [.1,.25,.5,1]:
        offset = amp*d
        s1 = np.dot(offset,c*x+g*(field+offset)+e)/np.dot(offset,offset)
        s2 = np.dot(offset,shared)/np.dot(offset,offset)
        assert abs(s1-g)<1e-11 and abs(s2)<1e-11
        w.writerow(['%.10g'%v for v in (g,amp,gap,np.corrcoef(field,direct)[0,1],s1,s2,g)])
