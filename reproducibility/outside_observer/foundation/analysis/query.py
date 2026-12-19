"""Exact outside-observer criterion, static complete-cycle model. Standard library only."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import csv, argparse
ROOT=Path(__file__).resolve().parents[1]
def sensitive(c):return c[0]+3*c[1]+2*c[2]
def dot(c,x):return sum(a*b for a,b in zip(c,x))
def evaluate(c,a=F(9),b=F(4)):
    d=sensitive(c)
    base=max(F(0),a/3,b/2)
    first=d*base-c[1]*a-c[2]*b
    if d>0:return first,'+infinity'
    if d<0:return '-infinity',first
    return first,first
def audit():
    n=0; recover=0
    with (ROOT/'results'/'queries.csv').open('w') as out:
        w=csv.writer(out,lineterminator='\n')
        w.writerow('p_coeff u_coeff v_coeff response_to_unit_hidden_change value_at_p8 value_at_p13 lower upper'.split())
        for c in product(range(-4,5),repeat=3):
            x=dot(c,(8,15,12));y=dot(c,(13,30,22))
            lo,hi=evaluate(c)
            assert y-x==5*sensitive(c)
            assert (x==y)==(lo==hi)
            if x==y:assert x==lo
            if x!=y:
                assert (x+9*c[1]+4*c[2])/F(sensitive(c))==8
                assert (y+9*c[1]+4*c[2])/F(sensitive(c))==13
            n+=1; recover+=int(x==y)
            w.writerow([*c,sensitive(c),x,y,lo,hi])
    # Analogue for the previous W=S+U model. Compare two exact twins using
    # supplemental response M=a S + b U with a declared unit reading tolerance.
    with (ROOT/'results'/'taste_link.csv').open('w') as out:
        w=csv.writer(out,lineterminator='\n')
        w.writerow('a b twin1 twin2 separation worst_S_error_at_exact_W_if_M_error_1 twins_disjoint'.split())
        for a,b in [(1,1),(2,2),(1,F(9,10)),(1,F(4,5)),(1,F(1,2)),(1,0)]:
            x=5*b;y=10*a-5*b
            assert abs(y-x)==10*abs(a-b)
            w.writerow([a,b,x,y,abs(y-x),1/F(abs(a-b)) if a!=b else 'unidentified',int(abs(y-x)>2)])
    print(n,'linear queries,',recover,'invariant including the zero query,',n-recover,'sensitive to the hidden cycle.')
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--query',type=F,nargs=3,metavar=('P','U','V'),help='coefficients of p, u, v')
    ap.add_argument('--net',type=F,nargs=2,default=[F(9),F(4)],metavar=('A','B'))
    args=ap.parse_args()
    if args.query:
        lo,hi=evaluate(args.query,*args.net)
        print('Response to one extra hidden unit:',sensitive(args.query))
        print('Compatible values:',lo,'to',hi)
    else:audit()
