"""Check and sum the public paired-experiment ledgers. Recreate the tables and block links."""
from pathlib import Path
import csv,hashlib,json,sys
root=Path(__file__).resolve().parents[1]
labels={'recovery':'Can a weak finish reveal a strong opening?', 'visual_control':'Can two checks distinguish location from cue copying?', 'duration':'Does a finer grid help at a fixed duration?', 'observer_access':'Can these tasks reveal whose knowledge guided the answer?'}
def analyze(family):
    folder=root/'results'/family
    observer=family=='observer_access';visual=observer or family=='visual_control';dur=family=='duration'
    num=106496 if visual else 102400
    denom=2097152 if visual else 1048576
    cols=['joint','late','match','coverage'] if visual else ['joint','short','long','coverage','a_change_difference']
    if observer:cols=['joint','probe','move','coverage']
    pl=folder/'ledger'
    rec=[json.loads(x.read_text()) for x in sorted(pl.glob('*.json'))]
    n=sum(q['size'] for q in rec)
    ver=json.loads((folder/'verification.json').read_text())
    assert ver['settings']==n and ver['cases']==n*num and ver['blocks']==len(rec)
    hist=[sum(x['freq'][j] for x in rec) for j in range(256)]
    def count(rule):return sum(z for j,z in enumerate(hist) if rule(j))
    bits=[count(lambda j:j&1<<k) for k in range(8)]
    expected=rec[0]['first']
    assert sum(hist)==n and expected==ver['first']
    lines=['# '+labels[family],'',f'Phases {expected:,}–{ver["last"]:,} · {n:,} simulated designs · {num:,} cases per design.','',
       f'[Findings and assumptions](../../results/{family}/README.md) · [Plan](../../reproducibility/{family}/PLAN.md) · [Replay a single ID](../../reproducibility/{family}/README.md) · [Audit](../../results/{family}/verification.json)','',
       'Each link gives a block summary and its ordered decision bytes. Coverage counts responses on which the joint rule makes a choice. The pass counts below use the exact probabilities.','',
       '| Inclusive phase range | Design group | Pass count | Ordered bytes |','|---|---|---:|---|']
    for q in rec:
        start=q['first'];end=q['last'];stem=f'{start:010d}-{end:010d}'
        assert start==expected and end-start+1==q['size']
        expected=end+1
        design=f'{q["n"]} slots, k = {q["k"]}' if not visual else f'{q["offset"]:08d} to {q["offset"]+q["size"]-1:08d}'
        lines.append(f'| [{start:,}–{end:,}](../../results/{family}/ledger/{stem}.json) | {design} | {sum(q["freq"][1::2]):,} | [gzip](../../results/{family}/ledger/{stem}.bin.gz) |')
    assert expected-1==ver['last']
    page=root/'phases'/family;page.mkdir(parents=True,exist_ok=True)
    (page/'README.md').write_text('\n'.join(lines)+'\n')
    stats=dict(first=rec[0]['first'],last=expected-1,settings=n,cases=n*num,blocks=len(rec),exact_pass=bits[0],extra=bits[1],sample_pass=bits[2],
         exact_only=count(lambda j:j&5==1),sample_only=count(lambda j:j&5==4),both=count(lambda j:j&5==5),
         reversals=bits[5],independent_accuracy=bits[6],shared_accuracy=bits[7],
         both_dependence_accuracy=count(lambda j:j&192==192),conditional_primary_rate=bits[0]/n)
    if observer:stats.update(diagnostic=bits[3],diagnostic_pass=count(lambda j:j&9==9),worse_on_erosion=bits[4])
    elif visual:stats.update(intended=bits[3],intended_pass=count(lambda j:j&9==9),intended_extra=count(lambda j:j&10==10),
       worse_on_erosion=bits[4],intended_worse_on_erosion=count(lambda j:j&24==24))
    if dur:stats.update(longer=bits[3],fixed=bits[4],longer_only=count(lambda j:j&24==8),fixed_only=count(lambda j:j&24==16),
       both_times=count(lambda j:j&24==24),neither=count(lambda j:j&24==0))
    if not visual and not dur:stats.update(matched=bits[3],qualified=count(lambda j:j&9==9),balanced=bits[4],balanced_pass=count(lambda j:j&17==17))
    if not visual:
        def best(r):
            u=min([q['best'][r] for q in rec],key=lambda z:(-z[0],z[1],z[2]))
            return None if u[0]<0 else dict(phase=u[2],variation=u[1],worst=u[0]/denom)
        stats['best']=[best(j) for j in range(3)]
        if not dur:
            rows=json.loads((folder/'matched_ending.json').read_text())['by_group']
            assert sum(q['eligible'] for q in rows if q['restriction']=='variation')==stats['matched']
            assert sum(q['pass_full'] for q in rows if q['restriction']=='variation')==stats['qualified']
        assert bits[1]==0
    def totals(name):return [sum(v) for v in zip(*(r[name] for r in rec))]
    e=totals('exact');s=totals('sampled')
    if not visual:
        for v in (e,s):assert v[::5]==v[2::5]
    with (folder/'means.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['environment','law',*cols])
        for env in range(8):
            for name,v,d in [('exact',e,denom),('sample',s,num//4)]:
                w.writerow([env+1,name,*[v[len(cols)*env+c]*(4 if c==4 else 1)/(d*n) for c in range(len(cols))]])
    stats['mean_nominal_joint']=e[0]/(denom*n)
    stats['mean_nominal_coverage']=e[3]/(denom*n)
    stats['mean_absent_decision']=1-stats['mean_nominal_coverage']
    (folder/'summary.json').write_text(json.dumps(stats,indent=2)+'\n')
    print(family,stats)
if __name__=='__main__':
    for k in sys.argv[1:] or labels:analyze(k)
