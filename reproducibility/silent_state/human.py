"""Two published aggregate tables. Distinct populations, no physiological ground truth."""
import csv
from model import OUT,np,chart

def write(name,head,rows):
    with (OUT/(name+'.tsv')).open('w') as fh:
        w=csv.writer(fh,delimiter='\t',lineterminator='\n')
        w.writerow(head.split())
        for line in rows:
            assert len(line)==len(head.split())
            w.writerow(['NA' if x is None else f'{x:.10f}' if isinstance(x,float) else x for x in line])

def human():
    # Bajwa et al., Sci Rep 15, 32746 (2025), table 3. Counts are attempts.
    m=np.array([[1,0,0,0],[4,16,0,8],[1,0,1,0],[2,4,2,1],[0,2,1,9]])
    assert m.sum()==52 and list(m.sum(0))==[8,22,4,18] and list(m.sum(1))==[1,28,2,9,12]
    write('questions','open_category directed_no directed_missing directed_maybe directed_yes total',
          [[name,*row,row.sum()] for name,row in zip(['nothing','missing','impression','vague','vivid'],m)])
    # Coding based on any impression in the first item, leave maybe separate on item two.
    a=m[2:].sum(); b=m[:,3].sum(); both=m[2:,3].sum()
    first=m[1]; second=m[:,1]
    rows=[['first_inconclusive_then_yes',first[3],first.sum()],['first_inconclusive_then_no',first[0],first.sum()],
          ['first_inconclusive_then_definite',first[0]+first[3],first.sum()],
          ['first_inconclusive_then_missing',first[1],first.sum()],
          ['directed_missing_open_positive',second[2:].sum(),second.sum()],
          ['open_positive_directed_no',m[2:,0].sum(),a],['open_positive',a,52],['directed_positive',b,52],
          ['positive_either',a+b-both,52],['positive_both',both,52],['positive_exactly_one',a+b-2*both,52],
          ['dual_missing',first[1],52]]
    write('question_comparisons','comparison count denominator fraction',[[k,x,n,x/n] for k,x,n in rows])
    # The first question was asked first. These are paired descriptions, not a randomized order test.
    # Bodien et al., NEJM 391 (2024), Tables 2 and 3. Each row is a different group.
    n=np.array([[61,101,79],[32,37,43]])
    hit=np.array([[11,13,36],[10,8,25]])
    assert list(n.sum(1))==[241,112] and list(hit.sum(1))==[60,43] and list(n.sum(0))==[93,138,122]
    labels=['no_observable_command','observable_command']
    rate=hit/n
    weights=n.sum(0)/n.sum()
    std=rate@weights
    raw=hit.sum(1)/n.sum(1)
    data=[];possible=[]
    for j,label in enumerate(labels):
        for k,x in enumerate(['fMRI_only','EEG_only','both_assessed']):
            data.append([label,x,hit[j,k],n[j,k],rate[j,k],weights[k]])
        data.append([label,'all',hit[j].sum(),n[j].sum(),raw[j],None])
        data.append([label,'standardized',None,None,std[j],None])
        u=hit[j,2]
        for left in range(u+1):
            for right in range(u-left+1):
                common=u-left-right
                possible.append([label,left,right,common,n[j,2]-u])
    write('command','behavior assessment positive total fraction weight',data)
    write('union_possibilities','behavior fMRI_unique EEG_unique intersection neither',possible)
    pairs=[]
    for k,v,t in [('open_vs_directed',a/52,b/52),('raw_command',raw[1],raw[0]),('standardized_command',std[1],std[0])]:
        x,y,z,_=chart(v,t)
        pairs.append([k,v,t,v-t,x,y,z])
    write('human_chart','pair a b gap X Y Z',pairs)
    print('first missing',first,'reported yes on either',a+b-both,'both',both,'directed missing',second[2:].sum())
    print('raw',raw,'standardized',std,'gaps',raw[1]-raw[0],std[1]-std[0])
if __name__=='__main__':human()
