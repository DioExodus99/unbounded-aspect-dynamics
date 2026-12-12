"""Unnumbered follow-up. Three known-chemistry explanations for one reading."""
from models import voltage,work
from math import isclose
import csv
import sys

k,d,n,p = 3.5,.4,145.,.04
ratio = (k+d+p*n)/(140+12*p)
q = (140*ratio-k)/(n-12*ratio)
states = [('external K changed',k+d,n,p),
          ('external Na changed',k,n+d/p,p),
          ('relative permeability changed',k,n,q)]
v = [voltage(a,b,c) for _,a,b,c in states]
assert all(isclose(x,v[0],abs_tol=1e-10) for x in v)
assert len({round(voltage(a,b,c/2),6) for _,a,b,c in states})==3
w = csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
w.writerow(['scenario','K_out_mM','Na_out_mM','PNa_over_PK','voltage_mV','work_kJ_per_mol','half_ratio_voltage_mV'])
for label,a,b,c in states:
    w.writerow([label,a,b,f'{c:.12g}',f'{voltage(a,b,c):.9f}',f'{work(a,b,voltage(a,b,c)):.9f}',
                f'{voltage(a,b,c/2):.9f}'])
