"""Constructed examples for the proposed two-feature experiment. No human observations."""
import csv
import sys
from fractions import Fraction as F

def examples():
    # Conditional on a reported attempt. Four patterns plus image loss and unknown.
    for label,t,o,b,z,l,u in [('selective',11,1,1,4,2,1),('global',1,1,11,4,2,1),
                             ('uncertain',4,0,8,0,4,4)]:
        n=t+o+b+z+l+u
        assert n==20 and t+b==12
        assert F(t+b,n)-F(o+b,n)==F(t-o,n)
        yield (label,n,t,o,b,z,l,u,(t+b)/n,(t-o)/n,(t-o-u)/n,(t-o+u)/n)

if __name__=='__main__':
    w=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
    w.writerow('example attempts target_only other_only both neither scene_lost unknown target_hits selectivity low high'.split())
    w.writerows(examples())
