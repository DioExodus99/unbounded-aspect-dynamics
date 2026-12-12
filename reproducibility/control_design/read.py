"""Produce a full experiment report from the exact protocol ID, including all tests."""
from verify import *
import sys

ACTIONS=['check recognition of the cue independently of obeying it',
         'record the intended act before scoring success',
         'ask which object was selected before revealing the target',
         'score change in the protected object separately',
         'compare a second reporting route at the same delay']

def report(n,d=None):
    if not START<=n<START+500000: raise ValueError('use phase 405205 through 905204')
    f,i=divmod(n-START,10000)
    a,b,k=family(f)
    ids=arms(i)
    cut,coeff,q=tables(f)
    if d is None: d=read(f)[i]
    s=d.sum(1,dtype=np.int32)
    x=s/200
    exact,mix=enumerate_cases(f,s,i)
    g,h,j,lo,hi,_=geometry(q,np.array(ids))
    X,Y,Z,_=chart(x[0,3]/100,x[0,1]/100)
    worst=x[:9].min(axis=0)
    ok=passes(s)
    movement=lambda z:'gain' if z>0 else 'loss' if z<0 else 'tie'
    result=lambda v:'met' if v else 'missed'
    d0=x[0,3]-x[0,1]
    d6=x[6,3]-x[6,1]
    contrast='a weak '+SHORT[a]+' step and a weak '+SHORT[b]+' step'
    protocol=', '.join(PROBES[t][0] for t in ids[1:])
    main=f"""# Experiment {n:,} · {SHORT[a].capitalize()} or {SHORT[b]}?

**Question.** Can the {FORMATS[k]} record distinguish {contrast} using {protocol}?

Imagine trying to change one object while keeping another unchanged. Under A the vulnerable point is **{CAUSE[a]}**. Under B it is **{CAUSE[b]}**. The neutral chance of a selective change with a report is identical under A and B (28.05% rounded). A single hit rate cannot decide this. The experiment changes four parts of the procedure and tests what else is learned. All numbers below describe a simulation.

## Protocol and observable information

The five records within a case are independent given the simulated cause and condition. The five numbers on each row shift log odds in the order cue, goal, selection, containment and report. The last two columns show the chance of the first recorded category under each nominal account, including missing cases in the denominator. This format uses **{READINGS[k]}**.

| Intervention | Cue | Goal | Selection | Containment | Report | A first | B first |
|---|---:|---:|---:|---:|---:|---:|---:|
"""
    for t in ids:
        main+='| '+PROBES[t][0]+' | '+' | '.join(f'{v:+.2f}' for v in SHIFTS[t])+f' | {q[0,t,0]:.2%} | {q[1,t,0]:.2%} |\n'
    main+="""
## Six rules tested on the same cases

Each row gives percent correct, with equal weighting of A and B and half credit for ties. Each condition has 10,000 simulated cases. Ordinary compares squared errors. Conditional uses the shape of observed answers. Joint also uses availability. Half blends both. The log columns use conventional likelihoods. The last column is the best possible expected accuracy if a decoder knows that row's true distributions.

| Condition | Ordinary | Conditional | Half | Joint | Full log | Conditional log | Ideal |
|---|---:|---:|---:|---:|---:|---:|---:|
"""
    for w,label in enumerate(WORLDS):
        main+=f'| {label} | '+' | '.join(f'{v:.3f}' for v in [*x[w],exact[w][3]])+' |\n'
    main+=f"""
## Four checks and their decisions

1. **Recovery, simulated.** Joint versus conditional yields a {movement(d0)} of {d0:+.3f} percentage points. Joint classifies {d[0,0,3]/100:.2f}% of A cases and {d[0,1,3]/100:.2f}% of B cases correctly with split ties.
2. **Robustness, simulated.** The worst of the nine informative settings for joint is {WORLDS[x[:9,3].argmin()]} at {worst[3]:.3f}%. Conditional reaches a minimum of {worst[1]:.3f}% and ordinary {worst[0]:.3f}%. The one-point rule in both nominal and worst accuracy is {result(ok[0][3])} against conditional and {result(ok[1][3])} against ordinary.
3. **Equal evidence, negative control.** Expected accuracy is exactly 50% for each method. The largest observed absolute departure is {abs(x[9]-50).max():.3f} points. The three-point alert is {'triggered' if abs(x[9]-50).max()>3 else 'clear'}.
4. **Mathematics, enumerated.** Summing over all {exact[0][2]:,} possible five-record sequences yields {exact[0][7]:.3f}% for joint and {exact[0][5]:.3f}% for conditional in the nominal world. Across all 60 entries, the largest simulation error relative to the same fixed rule is {max(r[-1] for r in exact):.3f} points. The optimum is a separate benchmark.

## Two spherical descriptions

Squared Hellinger separation is {j:.6f} for the joint record, {h:.6f} for availability alone, and {g:.6f} for content if all five answers were available. The last two do not add directly. These profiles bound nominal optimal accuracy between {lo:.3%} and {hi:.3%}. The UAD direct sphere maps nominal joint and conditional accuracy fractions to ({X:.6f}, {Y:.6f}, {Z:.6f}). Recover each value by dividing its first or second coordinate by one minus the third. The map preserves their order and adds no observations.

## Eight perspectives and the next branch

- **Who** supplies the labels? The generator assigns 5,000 cases per cause in each condition. No human label identifies these causes.
- **What** can be distinguished once those labels are fixed? The best nominal rule reaches {exact[0][3]:.3f}%. This is a ceiling under the specified probabilities.
- **Where** can evidence enter once a format is chosen? The record has {q.shape[2]} bins per observation. Only differences that survive this grouping can be used.
- **Why** investigate reporting after grouping? Availability alone has squared separation {h:.6f}. {'This supplies no class signal by itself.' if h<1.e-10 else 'The model gives the two causes unequal chances to answer.'}
- **When** does that assumption become consequential? After the decision rule is fixed, reversing response rates changes the joint advantage from {d0:+.3f} to {d6:+.3f} points.
- **How** can that dependence be checked? Matching response probabilities gives {x[8,3]:.3f}% for joint and {x[8,1]:.3f}% for conditional.
- **If** stable and reversed directions are equally likely, what remains? Exact mixture optimum {mix[1]:.3f}%, conditional likelihood {mix[2]:.3f}%. This exploratory calculation assumes the same content probabilities in both directions.
- **Can** we select joint for this design? The planned two-benchmark rule was **{result(ok[2][3])}**. Hold any causal interpretation until an independent study can {ACTIONS[a]} and {ACTIONS[b]}. If these cannot be measured separately, stop at the distribution comparison.
"""
    return main

def pages():
    directory=ROOT/'phases'
    links=[]
    for f in range(50):
        a,b,k=family(f)
        n=START+10000*f
        title=f'{SHORT[a].capitalize()} versus {SHORT[b]} · {FORMATS[k]}'
        links.append(f'| [{n:,}–{n+9999:,}]({block(f)}.md) | {title} |')
        prev=block(f-1) if f else '404205-405204'
        nxt=f' · [Next]({block(f+1)}.md)' if f<49 else ''
        text=f"""# Phases {n:,}–{n+9999:,} · {title}

[Previous]({prev}.md) · [Directory](README.md){nxt} · [Study results](../results/control_design/README.md) · [Methods](../reproducibility/control_design/README.md) · [All 10,000 score records](../results/control_design/ledgers/{block(f)}.u16.gz)

There are 10,000 designs on this page's ledger. Subtract {n} from your phase number. The four digits, with leading zeros, select the cue, intent, scene and reporting manipulations in that order. Each uses the zero-based position in its list. All 120 numerical entries for every experiment are retained. Read any full report with the [offline viewer](../results/control_design/Explorer.html) or run `python reproducibility/control_design/read.py {n+1}` with your chosen number. The first protocol is shown below as the planned example.

"""
        for t,name in enumerate(['Cue','Intent','Scene','Reporting']):
            text+='- **'+name+'** — '+', '.join(f'{j} {PROBES[1+10*t+j][0]}' for j in range(10))+'.\n'
        text+='\n'+report(n).replace('# Experiment','## Experiment',1).replace('\n## ','\n### ')
        if f==49: text+='\n---\n\n'+report(n+9999).replace('# Experiment','## Experiment',1).replace('\n## ','\n### ')
        (directory/(block(f)+'.md')).write_text(text)
    p=directory/'README.md'
    s=p.read_text().rstrip()
    if '| [405,205–415,204]' not in s:
        p.write_text(s+'\n'+'\n'.join(links)+'\n')
    else:
        assert '\n'.join(links) in s

if __name__=='__main__':
    if sys.argv[1]=='--pages': pages()
    else: print(report(int(sys.argv[1])))
