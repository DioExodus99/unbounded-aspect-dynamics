"""Each phase is a profile-specific experiment. Generate its numerical report on demand."""
from model import *
def act(a):return ''.join({1:'K',-1:'I',0:'D'}[int(x)] for x in a)
def pct(x):return f'{x*100:.4f}%'
def points(x):return f'{x*100:+.4f}'
def word(p):return 'pass' if p else 'fail'
def report(n):
    d=solve(n)
    assert np.array_equal(mark(n),d['row'])
    p=d['p'];e=d['e']/4096;o=d['o']/20000
    a=d['a'];ok=d['ok'];stable=d['stable']
    gain=e[:,5]-e[:,0];gap=e[0,5]-e[0,:2].max()
    b=p[1,:4];k=b-p[1,4:]
    g,s,t=boundary(d);x,y,z=sphere(e[0,3],e[0,1]);u,v,w=sphere(g,s)
    mask,aa,extended,good=alternative(d)
    protected=(a[5][None,:]-1)*(p[1:4]/256-.5)
    worst=float(protected.min())
    failed=[WORLDS[j] for j in range(4,8) if gain[j]<0]
    conditions=', '.join(failed) if failed else 'none'
    val=(a[5]-1)/8
    se=np.sqrt(np.sum(val**2*(p[0]/256)*(1-p[0]/256)/1250))
    if not ok[5]:nextstep='Stop the success branch. Inspect the comparison against the stronger baseline before proposing another correction.'
    elif failed:nextstep='Reject transfer across all four shifts. Test a new rule on independently labeled conditions before using that rule elsewhere.'
    else:nextstep='Test the result on new labels and inspect every cell before extending the claim.'
    lines=[f"""# Phase {n:,} · Reliability profile {n-FIRST:08d}

**Question.** With unflagged probabilities {b.tolist()} divided by 256 and flagged reductions {k.tolist()} divided by 256, can pooled correction beat both original baselines by one point and keep the overall score under three specified changes?

**Parent.** Can a warning still guide decisions after a shared fault disappears? The earlier constant-reliability model failed this test with false alarms. This profile lets a warning signal ordinary errors. A rival account is that the warning identifies a fault specific to one setting. A change of meaning can separate these accounts.

**Design.** In each of ten conditions, eight cells contribute 1,250 test cases each. Calibration uses 64 other cases per cell in conditions 1–4 only. Each table entry gives expected percent / sampled percent. K keeps, I inverts and D defers for half credit. Cell order is all agree, local 1, 2 or 3 differs, first quiet and then flagged.

| Rule | Actions | Coverage | Primary | All four extra checks after primary |
|---|---|---:|---|---|"""]
    for j,rule in enumerate(RULES):
        lines.append(f'| {rule} | {act(a[j])} | {d["c"][j]/8:.1%} | {word(ok[j])} | {word(stable[j]) if ok[j] else "gate closed"} |')
    for group in (range(5),range(5,10)):
        lines+=['','| Condition | '+' | '.join(RULES[j] for j in group)+' |','|---|'+'---:|'*5]
        for i,title in enumerate(WORLDS):lines.append(f'| {title} | '+' | '.join(f'{100*e[i,j]:.3f} / {100*o[i,j]:.3f}' for j in group)+' |')
    lines+=['','### Four checks on the pooled rule','','| Check | Difference in percentage points | Exact decision |','|---|---:|---|',
            f'| Original against the better baseline, ≥1 point and ≥90% coverage | {points(gap)}, 100% coverage | {word(gap>=.01)} |']
    for j in range(1,4):lines.append(f'| {WORLDS[j]} against keep, ≥0 | {points(gain[j])} | {word(gain[j]>=0)} |')
    lines+=['',f"""**Decision.** {word(ok[5]).capitalize()} in this artificial setting. Changes that lower the pooled score below keeping the vote in additional tests are {conditions}. The worst change for a single cell in checks 2–4 is {points(worst)} points. The learned pooled rule has a primary result of {word(ok[8])} using this calibration draw.

**Sampling check.** The original simulated pooled gain over keep is {points(o[0,5]-o[0,0])} points, compared with {points(gain[0])} expected. The conditional standard error is {100*se:.4f} points under independent draws with the modeled rates. This excludes model and training uncertainty. The maximum absolute departure from 50% under the null is {max(abs(o[9]-.5))*100:.3f} points. The three saved ledger fields match.

### Eight perspectives

- **Who** provides the label? The generator supplies a balanced binary answer. No person supplies experience labels.
- **What** changes? The warning modifies the four clean reliabilities by {k.tolist()} units of 1/256. The fitted rule uses separate calibration outcomes.
- **Where** is the correction applied? Pooled reverses {int((a[5]<0).sum())} cells. The local guard reverses {int((a[4]<0).sum())}. Compare the actions above for losses hidden in the average.
- **Why** this verdict? The original margin over the better baseline is {points(gap)} points. The worst aggregate change in checks 2–4 is {points(min(gain[1:4]))} points.
- **When** does the evidence change? At half exchange the gain relative to keep is {points(gain[4])} points and at full exchange it is {points(gain[5])} points.
- **How** does sphere math compare? Square roots and direct likelihood give the same joint action. The original joint and pattern accuracies {pct(e[0,3])} and {pct(e[0,1])} map to ({x:.7f}, {y:.7f}, {z:.7f}). Divide X and Y by 1−Z to recover each score. Ranking is unchanged.
- **If** a fraction t of clean cases exchanges warning status, the gain in points is {100*g:.5f} − ({100*s:.5f})t. Its nonnegative region ends at {pct(t)} of the allowed interval. The exploratory sphere chart of fractional gain and slope is ({u:.7f}, {v:.7f}, {w:.7f}). Testing X ≥ tY recovers the same decision.
- **Can** the rule transfer? {nextstep} A hidden reversal takes the pooled score from {pct(e[0,5])} to {pct(e[8,5])} with the same observable distribution when labels are hidden.

**Exploratory follow-up.** Given the true laws of all seven transfers, searching again selects {act(aa)}. Its original score is {pct(extended[0]/4096)} and the stricter screen gives {word(good)}. This analysis used information beyond the original design. A human application remains closed until there is a separately verified target, a measured quality signal, and prospective evidence on new people. Subjective experience is unknown."""]
    return '\n'.join(lines).rstrip()+'\n'
def pages():
    path=ROOT/'phases/quality'
    path.mkdir(exist_ok=True,parents=True)
    with (OUT/'blocks.tsv').open() as f:groups=list(csv.DictReader(f,delimiter='\t'))
    toc=[]
    for i,r in enumerate(groups):
        start=FIRST+i*1000000;end=start+999999
        prev=(block(i-1) if i else '../fault_check/35405205-36005204')
        nxt=f' · [Next]({block(i+1)}.md)' if i<99 else ''
        toc.append(f'| [{start:,}–{end:,}](quality/{block(i)}.md) | Reliability prefix {i:02d} · {int(r["pooled_pass"]):,} pooled passes |')
        page=f"""# Phases {start:,}–{end:,}

[Previous]({prev}.md) · [Directory](../README.md){nxt} · [Results](../../results/quality/README.md) · [Replay](../../reproducibility/quality/README.md) · [Explorer](../../results/quality/Explorer.html)

The unflagged reliabilities in the first two cells are {144+8*(i//10)}/256 and {144+8*(i%10)}/256. The six other digits specify the remaining two reliabilities and four warning effects. Each of these 1,000,000 profiles has 100,000 synthetic test cases. Read any profile with `python reproducibility/quality/read.py {start}` using the desired phase ID.

| Block outcome | Settings |
|---|---:|
| Pooled passes | {int(r['pooled_pass']):,} |
| Pooled passes with a subgroup loss | {int(r['pooled_pass_subgroup_loss']):,} |
| Local passes | {int(r['local_pass']):,} |
| Learned pooled passes | {int(r['learned_pooled_pass']):,} |
| Pooled passes retaining all four additional guarantees | {int(r['pooled_all']):,} |
| Learned pooled passes retaining all four | {int(r['learned_pooled_all']):,} |
| Exploratory redesign passing every transfer | {int(r['exploratory_all']):,} |

[First 500,000 rows](../../results/quality/ledger/{ledger(start).name}) · [Second 500,000 rows](../../results/quality/ledger/{ledger(end).name})
"""
        for n in sorted({start}|{x for x in [36005468,97125512,97152576,100015054,LAST,*range(40000000,LAST,10000000)] if start<=x<=end}):
            page+='\n---\n\n'+'\n'.join(('#'+s if s.startswith('#') else s) for s in report(n).splitlines())+'\n'
        (path/(block(i)+'.md')).write_text(page)
    index=path.parent/'README.md'
    old=index.read_text()
    if toc[0] not in old:index.write_text(old.rstrip()+'\n'+'\n'.join(toc)+'\n')
    else:assert '\n'.join(toc) in old
if __name__=='__main__':
    if sys.argv[1]=='--pages':pages()
    else:print(report(int(sys.argv[1])))
