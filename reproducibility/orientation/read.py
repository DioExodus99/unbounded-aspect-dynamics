"""Generate a full report for any experiment from its case numbers and score ledger."""
from model import *
import sys
def report(n):
    if n<FIRST or n>LAST:raise ValueError('Choose 1005205 through 6005204 inclusive')
    f,i=divmod(n-FIRST,100000)
    a,b=[CHANNELS[t] for t in PAIRS[f//5]]
    p,d,delta=specs(f,i)
    src=profiles(f,i)
    votes=decisions(src[:,0])
    s,c=metrics(src,votes)
    gain,ok=passes(s,c)
    hist=sample([n-FIRST],src)
    hits,cov=decode(hist,votes)
    assert np.array_equal(encode(hits,cov)[0],stored(f)[i])
    e=s[0];live=hits[0]/20000
    intent=live[9]
    worst=np.minimum(e[0],e[6])
    chart3=chart(e[0,6],e[0,0])
    q=src[0,0]
    correct=q[8:12]+q[15:11:-1]
    wrong=q[:4]+q[7:3:-1]
    diff=e[:,6]-e[:,0]
    advance='passes' if ok[0] else 'misses'
    if diff[0]>EPS:
        needed=-diff[1]/(diff[0]-diff[1])
        threshold=f'When the only other possibility is complete absence of this fault, the paired model must apply more than {needed:.3%} of the time to beat the separate vote in expectation.'
    else:
        threshold='There is no strict gain over the separate vote under the original distribution. A transfer threshold is not warranted.'
    note=f"""# Phase {n:,} · When {a} and {b} flip together

**Question.** Given a shared sign flip affecting {a} and {b} with probability {d:.2%}, does accounting for both possible directions of three local references improve the worse of the two scores compared with using a separate reference alone?

Consider a silent target with two hypothetical states. A positive sign could point toward A or toward B. Three local references share an interpretation that may reverse after calibration. A fourth reference is separate in role but may share a fault. This is a model of interpretation, with no biological truth labels.

## Setup

The initial chance of a correct sign before any shared error is {p[0,0]:.4%} for the target, {p[0,1]:.4%}, {p[0,2]:.4%} and {p[0,3]:.4%} for the local references, and {p[0,4]:.4%} for the separate reference. Each target is multiplied by each reference. Together these four comparisons have 16 possible outcomes. We sample that joint record, keeping the errors together.

There are 5,000 cases per hypothetical state per condition. The same cases test eight rules. Half credit goes to ties and deferrals. The symmetric rule gives the two local directions equal weight. Agreement answers only if both models choose the same side.

## Replayed scores in percent

| Condition | Separate | Ordinary | Local majority | Ind. log | Marginal sphere | Joint | Symmetric | Agreement | Agreement coverage |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
"""
    for j,label in enumerate(WORLDS):
        note+='| '+label+' | '+' | '.join(f'{x*100:.3f}' for x in [*live[j],cov[0,j,7]/10000])+' |\n'
    note+="""
## Exact percentages over all possible outcomes

| Rule | Original | Local reversal | Worse of two | Worst of nine | Original coverage |
|---|---:|---:|---:|---:|---:|
"""
    for j,rule in enumerate(RULES):
        note+='| '+rule+' | '+' | '.join(f'{x*100:.4f}' for x in [e[0,j],e[6,j],worst[j],e[:9,j].min(),c[0,0,j]])+' |\n'
    note+="""
## Which disagreements carry evidence?

Reversing every local sign keeps the identity of the odd one out. Entries are shares of *all* cases. For each pattern, prefer the more probable column. This is the symmetric decision in ordinary probability terms.

| Pattern | Separate correct | Separate wrong | Action |
|---|---:|---:|---|
"""
    for j,label in enumerate(['all agree','local 1 differs','local 2 differs','local 3 differs']):
        decision='keep' if correct[j]>wrong[j] else 'reverse' if wrong[j]>correct[j] else 'defer'
        note+=f'| {label} | {correct[j]:.6%} | {wrong[j]:.6%} | {decision} |\n'
    return note+f"""
## Four checks

1. **Reference.** The symmetric score is {e[0,6]:.4%}. When the three local signs reverse together it is {e[6,6]:.4%}. Its gain over the stronger of the two benchmarks on minimum accuracy is {gain[0]*100:+.4f} percentage points.
2. **Transfer.** If the paired fault vanishes, the change from the separate vote is {diff[1]*100:+.4f} points. When locals are copied before failure it is {diff[4]*100:+.4f} points. {threshold}
3. **Limits.** With all four references reversed, expected symmetric accuracy becomes {e[8,6]:.4%}. The three-reference protection does not cover a global reversal.
4. **Null and replay.** Expected null score is 50% for every rule. The largest sampled departure is {abs(intent-.5).max()*100:.3f} points. Across the 80 scores the largest sample-to-expectation difference is {abs(live-e).max()*100:.3f} points. The ten archived primary entries matched the fresh replay.

## Sphere comparison

The UAD direct chart for symmetric and separate accuracy fractions gives ({chart3[0]:.7f}, {chart3[1]:.7f}, {chart3[2]:.7f}). Divide each of the first two coordinates by one minus the third to recover the two fractions. It preserves their order. Comparing the joint square-root coordinates gives the same decision as ordinary likelihood. Averaging the two distributions *before* taking square roots is the change under test.

## Eight perspectives and the next branch

- **Who** knows the true state? The simulator assigns both labels. This permits a recovery test only in the model.
- **What** information survives a shared local reversal? Once signs are grouped, four local agreement patterns remain. Their probabilities are above.
- **Where** can a joint fault enter? At {a} and {b}, after individual errors. This opens the dependence check.
- **Why** might local disagreement matter? It can warn that the separate vote is wrong. In {int((wrong>correct).sum())} of four patterns the wrong mass exceeds the correct mass.
- **When** could a change of procedure matter? If the strongest local reference is replaced by a coin, symmetric performance is {e[3,6]:.3%}.
- **How** sensitive is this comparison? Increasing the paired flip rate by 12.5 points yields {e[2,6]:.3%} for symmetric and {e[2,0]:.3%} for separate.
- **If** the separate reference weakens after local reversal, can the score hold? It becomes {e[7,6]:.3%}. This sensitivity check does not establish calibration in people.
- **Can** we advance the design? It **{advance}** the planned model filter. The human branch still requires an independent measurement of which channels fail together. Where that measurement is unavailable, stop at the simulation result.
"""

def pages():
    path=ROOT/'phases/orientation'
    path.mkdir(exist_ok=True)
    links=[]
    for f in range(50):
        n=FIRST+100000*f
        a,b=[CHANNELS[t] for t in PAIRS[f//5]]
        title=f'{a.capitalize()} with {b} at {(f%5+1)/16:.2%}'
        links.append(f'| [{n:,}–{n+99999:,}](orientation/{block(f)}.md) | {title} |')
        prev=block(f-1) if f else '../silent_state/0995205-1005204'
        tail=f' · [Next]({block(f+1)}.md)' if f<49 else ''
        text=f"""# Phases {n:,}–{n+99999:,} · {title}

[Previous]({prev}.md) · [Directory](../README.md){tail} · [Findings](../../results/orientation/README.md) · [Math](../../reproducibility/orientation/README.md) · [Primary scores](../../results/orientation/ledger/{block(f)}.u16.gz)

Each of the 100,000 experiments in this block has its own five input rates. Subtract {n} from the phase number. Read the five digits including leading zeros as levels for the target, locals 1 through 3 and separate reference. Level j means (34 + 3j)/64.

Open the [offline explorer](../../results/orientation/Explorer.html) or run `python reproducibility/orientation/read.py {n+1}` with the desired ID. The first design in each block is shown. Milestones and the last design are included when in range.
"""
        cases=sorted({n}|{k for k in [2000000,3000000,4000000,5000000,6000000,LAST] if n<=k<n+100000})
        for k in cases:
            text+='\n---\n\n'+'\n'.join(('#'+l if l.startswith('#') else l) for l in report(k).splitlines())+'\n'
        (path/(block(f)+'.md')).write_text(text)
    index=path.parent/'README.md'
    original=index.read_text()
    if links[0] not in original:index.write_text(original.rstrip()+'\n'+'\n'.join(links)+'\n')
    else:assert '\n'.join(links) in original

if __name__=='__main__':
    if sys.argv[1]=='--pages':pages()
    else:print(report(int(sys.argv[1])))
