"""Post-plan count bounds for paired retrospective ratings. All arithmetic is exact."""
from fractions import Fraction as F
from math import ceil
import csv,sys
from itertools import combinations

n=10
def bound(t):
    return ceil(n*t*t/(n-1+t*t))


def cap(k):
    # Largest possible t squared at k positive differences, positive total difference.
    return F((n-1)*k,n-k)


def sem_bound(mean_gap, sem_sum):
    # Sample SD of a difference is at most the sum of the two sample SDs.
    return bound(mean_gap/sem_sum)


def evaluate():
    for name,pl,act in [('printed','6.5','3.9'), ('rounded_down','6.45','3.85'),
                        ('minus_0.10','6.4','3.8'),('minus_0.25','6.25','3.65')]:
        a,b=map(F,[pl,act])
        x,y=bound(a),bound(b)
        assert cap(x-1)<a*a<=cap(x) and cap(y-1)<b*b<=cap(y)
        # Independent overlap check, enumerate which participants can be in both sets.
        overlap=min(len(set(i)&set(j)) for i in combinations(range(n),x)
                    for j in combinations(range(n),y))
        assert overlap==max(x+y-n,0)
        yield (name,pl,act,x,y,overlap)
    # More conservative cross-check using only means and standard errors,
    # allowing ±0.005 on every printed mean and SEM.
    x=sem_bound(F('1.40'),F('.34'))
    y=sem_bound(F('.99'),F('.36'))
    yield ('means_and_SEM_only','1.40/.34','.99/.36',x,y,max(x+y-n,0))

if __name__=='__main__':
    w=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
    w.writerow('case planning_t_lower enactment_t_lower min_planning min_enactment min_both'.split())
    w.writerows(evaluate())
