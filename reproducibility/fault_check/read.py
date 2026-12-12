"""Replay any phase and compare all five stored primary differences before reporting."""
from model import *
from tradeoff import rates,allocate
import sys

def report(n):
    if not FIRST<=n<=LAST:raise ValueError('use phase 6005205 through 36005204')
    index=n-FIRST
    f,i=divmod(index,600000)
    h,j=divmod(index,300000)
    p,d,s,r,mask=specs(f,i)
    p,s,r=p[0],s[0],r[0]
    q,v,y,c=solve(f,i)
    hits,active=sampled(replay([index],q),v)
    assert np.array_equal(pack(hits)[0],read(h)[j])
    e,c,m,g=y[0],c[0],hits[0]/20000,active[0]/10000
    ok,stable=classify(y,c[None],5)
    label=lambda x:'met' if x else 'missed'
    action=lambda x:'keep' if x>0 else 'invert' if x<0 else 'defer'
    a,b=[CHANNELS[k] for k in PAIRS[f//5]]
    z=chart(e[0,5],e[0,1])
    groups=q[0,0].reshape(2,2,4)
    correct=groups[:,1];wrong=groups[:,0]
    harm=(e[1,0]-e[1,5])*100
    chance=p[0]*p[4]+(1-p[0])*(1-p[4])
    val,cost=rates(f,i)
    extra,loss,_,_=allocate(val,cost,.005)
    txt=f"""# Phase {n:,} · {a.capitalize()} with {b}

**Question.** If {a} and {b} both change sign in {d:.2%} of cases, how much can an alarm with {s:.3%} sensitivity and {r:.4%} false positives improve on disagreement alone? Will it leave the separate vote unharmed after the shared problem disappears?

## Rival accounts and procedure

In the model the target is either A or B, with no voluntary answer to check it against. A separate reference supplies a tentative vote. Three local observations give a pattern of agreement. The extra flag sees only whether a shared flip happened, with errors. It has no direct access to the label. These are hypothetical measurements.

Before any paired flip, the target and fourth reference have reliabilities {p[0]:.4%} and {p[4]:.4%}. The three local settings are {p[1]:.4%}, {p[2]:.4%} and {p[3]:.4%}. The separate vote is correct if the two signs agree in their correctness. Its expected accuracy without the event is {chance:.4%}. A simultaneous flip of this pair {'changes' if mask&4 else 'preserves'} that vote.

Each of ten conditions has 5,000 cases per label. The same cases test eight methods, all frozen before the stress comparisons. Each case draws a joint record representing the disagreement pattern, alert and correctness of the separate vote. Decisions use only the pattern and alert to keep, invert or defer. Scoring gives half credit for deferral or a tie.

## Sampled scores in percent

| Condition | Separate | Pattern | Alarm | Flip on relevant alarm | Independent | Joint sphere | Guarded | Agreement | Agreement coverage |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
"""
    for k,name in enumerate(WORLDS):
        txt+='| '+name+' | '+' | '.join(f'{z0*100:.3f}' for z0 in [*m[k],g[k,7]])+' |\n'
    txt+="""
## Exact scores in percent

| Rule | Original | Absent | Rare | Absent, extra alerts | Wrong pair | Mean of nine | Worst of nine | Original coverage |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
"""
    for k,name in enumerate(RULES):
        txt+='| '+name+' | '+' | '.join(f'{x*100:.4f}' for x in [e[0,k],e[1,k],e[2,k],e[3,k],e[6,k],e[:9,k].mean(),e[:9,k].min(),c[0,k]])+' |\n'
    txt+="""
## What the rule sees

The entries are shares of all nominal cases. Compare the two masses within each row. The joint square-root score and ordinary likelihood make the same choice. A record that had zero probability in training falls back to the separate vote.

| Pattern | Warning | Right | Wrong | Joint | Guarded |
|---|---|---:|---:|---|---|
"""
    for k in range(8):
        t,u=divmod(k,4)
        desc='all agree' if u==0 else f'local {u} differs'
        txt+=f"| {desc} | {['off','on'][t]} | {correct[t,u]:.6%} | {wrong[t,u]:.6%} | {action(v[0,k,5])} | {action(v[0,k,6])} |\n"
    txt+=f"""
## Four checks

1. **Information gain.** Joint changes the nominal score by {(e[0,5]-e[0,1])*100:+.4f} points against pattern and {(e[0,5]-e[0,0])*100:+.4f} against separate. Nominal decision coverage is {c[0,5]:.3%}.
2. **Retirement of the correction.** Removing the shared problem costs the joint rule {harm:.6f} points versus separate. Raising false alarms during that absence changes the cost to {(e[3,0]-e[3,5])*100:.6f} points. The primary model filter was **{label(ok[0])}**, and the added no-loss check together with that filter was **{label(stable[0])}**.
3. **Transfer.** When another pair is affected the joint score is {e[6,5]:.4%}. Completely reversing the separate vote yields {e[8,5]:.4%}. A correct alarm location cannot be inferred from success on original cases.
4. **Control and replay.** The exact null score is 50% for every method. The largest sampled null departure is {abs(m[9]-.5).max()*100:.3f} points. The largest sample-to-expectation gap among all 80 scores is {abs(m-e).max()*100:.3f} points. The five archived differences matched the fresh replay.

## Sphere and ordinary arithmetic

The UAD chart of nominal joint and pattern fractions is ({z[0]:.8f}, {z[1]:.8f}, {z[2]:.8f}). Divide each of the first two coordinates by one minus the third to recover the input pair. It preserves their order. The extra information comes from recording a warning when it changes the preferred action.

## Eight perspectives and the next branch

- **Who** supplies the labels? The generator alone. This opens an accuracy test inside the model.
- **What** distinction remains? The flag can split four local patterns into eight observations. Inspect the table for a change in the preferred vote.
- **Where** might errors arise together? The selected pair is {a} and {b}. Their simultaneous change {'alters' if mask&4 else 'does not alter'} the separate vote.
- **Why** compare a flag with one of equal frequency? Its rate alone may be uninformative. An unrelated flag gives {e[5,5]:.4%} with the original rule.
- **When** is a quiet warning system insufficient? Joint still inverts in {int((v[0,:4,5]<0).sum())} of four unflagged patterns. Guarded never inverts an unflagged pattern.
- **How** much does a rarer event matter? At one eighth of the nominal frequency the joint score changes by {(e[2,5]-e[0,5])*100:+.4f} points.
- **If** a half-point expected loss were acceptable when the fault is gone, how much could an alarm-only intervention gain? An exploratory constrained calculation allows {extra[0]*100:.4f} nominal points at {loss[0]*100:.4f} points of loss under extra false alarms. This assumes the stated error law.
- **Can** we apply this to a person? No. A future study would first have to verify the fault, test the flag on known clean cases and check transfer on new participants. If those checks are unavailable, stop at a conditional design result.
"""
    return txt
def pages():
    path=ROOT/'phases/fault_check'
    path.mkdir(parents=True,exist_ok=True)
    rows=[]
    for f in range(50):
        start=FIRST+f*600000
        a,b=[CHANNELS[k] for k in PAIRS[f//5]]
        title=f'{a.capitalize()} with {b} at {(1+f%5)/16:.2%}'
        rows.append(f'| [{start:,}–{start+599999:,}](fault_check/{block(f)}.md) | {title} |')
        prev=block(f-1) if f else '../orientation/5905205-6005204'
        nxt=f' · [Next]({block(f+1)}.md)' if f<49 else ''
        text=f"""# Phases {start:,}–{start+599999:,} · {title}

[Previous]({prev}.md) · [Phase directory](../README.md){nxt} · [Results](../../results/fault_check/README.md) · [Methods](../../reproducibility/fault_check/README.md) · [Offline explorer](../../results/fault_check/Explorer.html)

Every phase represents 100,000 simulated cases. Run `python reproducibility/fault_check/read.py {start+1}` with your chosen number for its full report. The five inputs below each monitor setting vary in base ten. Ordered scores are stored in [first half](../../results/fault_check/ledger/{sub(2*f)}.i16.gz) and [second half](../../results/fault_check/ledger/{sub(2*f+1)}.i16.gz).

| Phases | Sensitivity | False positives |
|---|---:|---:|
"""
        for h,(s,r) in enumerate(MON):
            n=start+100000*h
            text+=f'| {n:,}–{n+99999:,} | {s:.3%} | {r:.4%} |\n'
        for n in sorted({start}|{k for k in [6614695,10000000,20000000,30000000,LAST] if start<=k<start+600000}):
            note='\n*This additional audit example was identified after the plan was fixed.*\n' if n==6614695 else ''
            text+='\n---\n'+note+'\n'+'\n'.join(('#'+s if s.startswith('#') else s) for s in report(n).splitlines())+'\n'
        (path/(block(f)+'.md')).write_text(text)
    home=path.parent/'README.md'
    old=home.read_text()
    if rows[0] not in old:home.write_text(old.rstrip()+'\n'+'\n'.join(rows)+'\n')
    else:assert '\n'.join(rows) in old

if __name__=='__main__':
    if sys.argv[1]=='--pages':pages()
    else:print(report(int(sys.argv[1])))
