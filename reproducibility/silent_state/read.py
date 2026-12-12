"""Detailed report for any numbered experiment. No network or C++ compiler needed."""
from summary import *

def report(n):
    if not FIRST<=n<=LAST:raise ValueError('use phase 905205 through 1005204')
    f,i=divmod(n-FIRST,10000)
    b,j=divmod(n-FIRST,5000)
    y,z=decode(read(b)[j:j+1])
    probs,rules,e,c=experiment(f,[i])
    ok1,ok2=[criteria(e,c,m)[0] for m in [5,1]]
    need=bounds(e)[0]
    threshold=(f'To reach 60% expected accuracy, an independent reference must orient these same passive predictions correctly at least {need:.3%} of the time.' if np.isfinite(need) else
               'Even a perfectly oriented passive decision would fall below the 60% design target.')
    a,r,g,d=[x.item() for x in inputs(i)]
    p,q=[CHANNEL[t] for t in PAIRS[f]]
    e=e[0];c=c[0];y=y[0];z=z[0]
    X,Y,Z,_=chart(e[0,5],e[0,6])
    low=e[:5].min(0)
    gap=e[0,5]-e[0,0]
    mark=lambda b:'met' if b else 'missed'
    text=f"""# Experiment {n:,} · Shared failure of {p} and {q}

**Question.** With no measurable voluntary output during the target interval, could three passive readings and two later questions distinguish A (experience present in the model) from B (experience absent) if {p} and {q} fail together {d:.1%} of the time? In this design, the first answer is available with probability {a:.1%}, its assumed fidelity is {r:.1%}, and the strongest passive reading is high with probability {0.5+g:.1%} under A and {0.5-g:.1%} under B, before failures.

**Interpretation.** These labels and rates are assumptions. The passive readings do not stand for verified consciousness markers. A delayed answer can reflect recall or reconstruction. Events at the original time are not observed directly.

## Procedure

Generate 5,000 cases for each rival in each of ten settings. Record local, distributed and temporal traces and two later responses per case. The directed answer has availability {.1+.9*a:.2%} and fidelity {.5+.85*(r-.5):.2%} in the ordinary setting before failures. Each response has three outcomes. Blank and explicit no remain distinct. A single joint draw selects among 72 possible records. The decoder stays fixed when the test setting changes.

**Measured scores from this simulation, in percent.** A correct decision earns one, an incorrect one zero, and an undecided case half. The last column is the percentage where agreement actually selected A or B. A score of 50 with zero coverage means there was no decision.

| Setting | Ordinary | Reports | Passive | Independent | Marginal sphere | Joint sphere | Agreement | Mixture | Agreement coverage |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
"""
    for w,label in enumerate(WORLDS):
        text+='| '+label+' | '+' | '.join(f'{x*100:.2f}' for x in [*y[w],z[w,6]])+' |\n'
    text+="""
**Exact expectations, in percent.** Sum over all possible records with the model's probabilities. This removes random sampling error while retaining the assumptions. All scores use the same credit rule.

| Rule | Original | Lowest of first five | Lowest of nine | No recall | Reversed and silent | Original coverage |
|---|---:|---:|---:|---:|---:|---:|
"""
    for m,rule in enumerate(RULES):
        text+='| '+rule.replace('_',' ')+' | '+' | '.join(f'{x*100:.3f}' for x in [e[0,m],low[m],e[:9,m].min(),e[5,m],e[8,m],c[0,m]])+' |\n'
    text+=f"""
## Four checks

1. **Can the reference case be separated?** Under the model, the full likelihood and joint square-root rule agree exactly. Expected joint performance is {e[0,5]:.3%}, a {gap*100:+.3f} point difference from ordinary squared error. These methods see the same observations.
2. **What survives reversal?** Without later answers the passive rule scores {e[5,2]:.3%} in the assumed direction and {e[8,2]:.3%} in the opposite direction. The mean is 50%. {threshold}
3. **How often is a decision possible?** Requiring the two directions to agree gives a lowest coverage of {c[:5,6].min():.3%} in the first five settings. Its worst score there changes by {(low[6]-low[5])*100:+.3f} points versus joint. The combined improvement rule was **{mark(ok1)}** against joint and **{mark(ok2)}** against reports alone. With both reports unavailable the agreement rule always defers.
4. **Does the negative control behave?** Every rule has an expected null score of 50%. The largest observed departure was {abs(y[9]-.5).max()*100:.3f} points. The largest absolute discrepancy between an observed and exact score over all 80 entries was {abs(y-e).max()*100:.3f} points.

## Sphere calculation

The direct UAD chart for the expected original joint and agreement fractions is ({X:.7f}, {Y:.7f}, {Z:.7f}). Divide the first two coordinates by one minus the third to recover the fractions. The chart preserves ordering. The direction check adds a requirement that two models agree. It adds no new sensory evidence.

## Eight perspectives and the next branch

- **Who** supplies the truth labels? The simulator does. This permits the recovery check. Human labels for this interval remain unavailable.
- **What** observations remain if voluntary output is absent? The proposed record includes three passive traces and two later questions. This opens the comparison of channels.
- **Where** might the channels fail together? The model couples {p} and {q}. That shared risk motivates a redundancy check.
- **Why** distinguish copies from independent measurements? In the silent copy setting passive performance is {e[6,2]:.3%}, versus {e[5,2]:.3%} for the original silent setting.
- **When** can reports help? When at least one is available and informative. Report-only coverage here is {c[0,1]:.3%} under the original conditions.
- **How** can a misleading direction be exposed? Lock the rule and exchange the passive associations. Joint performance becomes {e[4,5]:.3%} with the report process retained.
- **If** neither answer can be obtained, what remains guaranteed? Across the exact swapped pair no fixed rule can guarantee better than 50%. More copies cannot name the states.
- **Can** this experiment establish an experience at a particular time? No. The next branch requires an independent calibration that transfers to the silent condition. Check transfer on a held-out group with delayed reports and independently monitored failures. Without such evidence leave the label unresolved.
"""
    return text

def pages():
    base=ROOT/'phases'
    pages=base/'silent_state'
    pages.mkdir(exist_ok=True)
    links=[]
    for f in range(10):
        n=FIRST+f*10000
        title=' and '.join(CHANNEL[x] for x in PAIRS[f])
        links.append(f'| [{n:,}–{n+9999:,}](silent_state/{name(f)}.md) | Joint failure of {title} |')
        prev=name(f-1) if f else '../895205-905204'
        tail=f' · [Next]({name(f+1)}.md)' if f<9 else ''
        s=f"""# Phases {n:,}–{n+9999:,} · {title}

[Previous]({prev}.md) · [Phase directory](../README.md){tail} · [Findings](../../results/silent_state/README.md) · [Methods](../../reproducibility/silent_state/README.md)

Subtract {n} from any number in this block and keep four digits, including leading zeros. They set response availability, fidelity, passive separation and paired failure. Read any experiment in the [offline explorer](../../results/silent_state/Explorer.html) or run `python reproducibility/silent_state/read.py {n+1}` with the desired number.

"""
        for b in [2*f,2*f+1]:
            s+=f'- [Scores and coverage for {block(b)}](../../results/silent_state/ledgers/{block(b)}.u16.gz)\n'
        s+='\nEach block shows its first experiment. The last block also shows phase 1,000,000 and the final experiment.\n'
        for ex in [n]+([1000000,LAST] if f==9 else []):
            s+='\n---\n\n'+'\n'.join(('#'+l if l.startswith('#') else l) for l in report(ex).splitlines())+'\n'
        (pages/(name(f)+'.md')).write_text(s)
    index=base/'README.md'
    old=index.read_text()
    if links[0] not in old:index.write_text(old.rstrip()+'\n'+'\n'.join(links)+'\n')
    else:assert '\n'.join(links) in old
    (pages/'Million.md').write_text(report(1000000))

if __name__=='__main__':
    if sys.argv[1]=='--pages':pages()
    else:print(report(int(sys.argv[1])))
