"""Fixed comparisons, descriptive summaries and a small post-plan example."""
import csv
import numpy as np
from analysis import (SURVEY, N, CUTS, FIRST_ONLY, margins, weight_grid, VCQ,
                      TIMES, TOTAL, USABLE, THEME, DAY1, teams, inventory)


def summarize(dest, data):
    def write(name,head,rows):
        with (dest/(name+'.tsv')).open('w') as f:
            wr=csv.writer(f,delimiter='\t',lineterminator='\n')
            wr.writerow(head.split())
            wr.writerows(rows)

    a,b=margins(1,1)
    both=a-FIRST_ONLY
    other=b-both
    assert min(both,other,N-a-other)>0
    write('monthly','awareness_only both combined_only neither all',
          [(FIRST_ONLY,both,other,N-a-other,N)])
    write('cutoffs','A_at_least B_at_least A B min_A_only max_A_only min_B_only max_B_only',
          [(u,v,x,y,max(0,x-y),min(x,N-y),max(0,y-x),min(y,N-x))
           for i,u in enumerate(CUTS) for j,v in enumerate(CUTS) for x,y in [margins(i,j)]])
    write('weights','row self_determination planning enactment concentration self_access integration',
          [(i,*v) for i,v in enumerate(weight_grid())])
    write('ratings','component waking lucid nonlucid waking_minus_lucid',
          [(k,*v,round(v[0]-v[1],3)) for k,v in zip(
           ['self_determination','planning','enactment','concentration','self_access','integration'],VCQ.T)])
    z=np.array([v for _,v in data[1]])
    d=z[:,:,:,0]-z[:,:,:,1]
    write('rankings','weights awake_higher lucid_higher tied raw_to_sphere_flips_from_lucid raw_to_sphere_flips_from_wake',
          [(k,(m[:,0]>1e-10).sum(),(m[:,0]<-1e-10).sum(),(abs(m[:,0])<=1e-10).sum(),
            (m[:,6]*m[:,7]<0).sum(),(m[:,8]*m[:,9]<0).sum())
           for k,m in zip(['specified','half_uniform','omit_largest'],d.transpose(1,0,2))])
    assert all(np.array_equal(y.sum(1),v) for y,v in
               zip((TOTAL,USABLE,THEME),([195,214,238],[145,166,174],[13,19,16])))
    wr=[]
    for k,idx in [('all',[0,1,2]),('day1',[0]),('day2',[1]),('day3',[2])]:
        for t,m,u,h in zip(TIMES,*[x[idx].sum(0) for x in (TOTAL,USABLE,THEME)]):
            wr.append([k,t,m,u,h,h/u,h/m,(h+m-u)/m])
    write('timing_counts','day seconds included usable theme observed_share lower upper',wr)
    write('day1','condition included usable theme rate',
          [(key,m,u,h,h/u) for key,(m,u,h) in zip(['practice','no_game','anticipation'],DAY1)])
    a=teams()[0]
    assert list(a.sum(0))==[29,5,28,96]
    write('signals','sample correct wrong ambiguous silent per_attempt per_definite',
          [(k,c,w,x,y,c/(c+w+x+y),c/(c+w)) for k,(c,w,x,y) in zip(
           ['all','without_FR','USA','Germany','France','Netherlands'],
           [a.sum(0),a.sum(0)-a[2],*a])])
    write('report_counts','stratum missing people negative impression_only detail experiences_per_report experiences_per_person',
          [(k,m,n,*counts,sum(freq[1:]),sum(pp[1:])) for k,m,n,counts,freq,pp in inventory()])
    # Sandell et al., Results, 14 completers in two conditions.
    # Columns: during task, 0-5 s, 31-120 s, more than 120 s.
    times=np.array([[4,1,1,0],[1,2,1,4]])
    write('wake_task','task during within_5s_after after_31_to_120s after_120s through_5s_share',
          [(k,*v,v[:2].sum()/v.sum()) for k,v in zip(['visual','fist'],times)])
