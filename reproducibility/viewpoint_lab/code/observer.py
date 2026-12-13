from pathlib import Path
import csv,json,math,collections,hashlib
root=Path(__file__).resolve().parents[1]
for path in (root/'plan').glob('Observer*.sha256'):
    for r in path.read_text().splitlines():
        digest,name=r.split()
        assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest
items=list(csv.DictReader((root/'inputs/observer_items.csv').open()))
replies=(root/'inputs/session_choices.txt').read_text().split()
assert len(items)==len(replies)==48
def task(row,rule):
    dist=[int(row[x]) for x in ['north','east','south','west']]
    if (row['saw']=='Y' and rule!='ignore_signal') or rule=='narrator':dist['NESW'.index(row['excluded'])]=0
    h='NESW'.index(row['heading']) if rule!='north_only' else 0
    w=dist[h:]+dist[:h]
    total=sum(w);p=[w[0]+w[2],w[0]+w[1],w[0]]
    g=[abs(total-2*a) for a in p]
    def info(x):return -sum(t*math.log2(t) for t in (x,1-x) if t>0)
    value=[info(x/total) for x in p]
    arg=g.index(min(g))
    assert abs(value[arg]-max(value))<1e-12
    return ('3' if rule=='front_probe' else str(arg+1))+'FRBL'[w.index(max(w))],value,[x/total for x in w]
def enumerate_answer(row):
    # Independent solution by duplicating possible tokens, moving indices and
    # minimizing expected residual entropy after each yes/no partition.
    tokens=[]
    for i,k in enumerate(['north','east','south','west']):
        if row['saw']=='Y' and k[0].upper()==row['excluded']:continue
        tokens.extend([(i-'NESW'.index(row['heading']))%4]*int(row[k]))
    def remaining(mask):
        counts=collections.Counter(bool((1<<d)&mask) for d in tokens)
        return sum(n*math.log2(n) for n in counts.values())/len(tokens)
    response=min([1,2,3],key=lambda i:remaining([5,3,1][i-1]))
    return str(response)+'FRBL'[max(range(4),key=tokens.count)]
answers=[]
for r,ans in zip(items,replies):
    target,info,util=task(r,'algorithm')
    d=dict(item=r['item'],world=r['world'],saw=r['saw'],turned=r['turned'],correct=target,
           session=ans,algorithm=enumerate_answer(r),**{m:task(r,m)[0] for m in ['ignore_signal','narrator','north_only','front_probe']})
    assert d["algorithm"]==target
    d['missed_bits']=max(info)-info[int(ans[0])-1]
    d['lost_capture_probability']=max(util)-util['FRBL'.index(ans[1])]
    answers.append(d)
stats={}
for name in ['session','algorithm','ignore_signal','narrator','north_only','front_probe']:
    x=[(q['correct'],q[name]) for q in answers]
    stats[name]={k:sum(a[i]==b[i] for a,b in x) for i,k in enumerate(['probe','move'])}
    stats[name]['joint']=sum(a==b for a,b in x)
    for varying in ['saw','turned']:
        cells=collections.defaultdict(list)
        for q in answers:cells[q['world'],q['turned' if varying=='saw' else 'saw']].append(q)
        eligible=[g for g in cells.values() if g[0]['correct']!=g[1]['correct']]
        stats[name][varying]=[sum(all(a['correct']==a[name] for a in g) for g in eligible),len(eligible)]
stats['mean_regret']={k:sum(a[k] for a in answers)/len(answers) for k in ['missed_bits','lost_capture_probability']}
with (root/'results/observer_scores.csv').open('w',newline='') as file:
    w=csv.DictWriter(file,fieldnames=list(answers[0]));w.writeheader();w.writerows(answers)
(root/'results/observer_summary.json').write_text(json.dumps(stats,indent=2)+'\n')
print(stats)
print('errors',[a['item'] for a in answers if a['correct']!=a['session']])
