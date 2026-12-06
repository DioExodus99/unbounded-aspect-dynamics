# Phase 53 — Can experience elsewhere change the next route choice?

At least **34 of 88 people** switched their starting choice when a different route became best and kept their usual choice in the control block. That lower bound follows from the published totals even without knowing which people switched in both blocks. This is a new calculation on Momennejad and colleagues’ 2017 experiment. The original authors had already established the difference between conditions. [Experiment 2, Figure 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC6941356/) · [Phase 53 analysis plan, recorded after the published rates were known](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/0cf6a83de52826652b1f0eb125a370a4e8d167fb/notes/PHASE_53_TRANSFER_PLAN.md)

## What the participants could use

Participants learned how to reach a high reward from the first room of a virtual castle. They then experienced nine trials elsewhere. In one block, the connections near the goal changed. In the control block, the reward at the best destination increased and its route stayed optimal. Everyone in the analysis completed both blocks, with block order counterbalanced across participants. At the first room again, they chose an action once. This isolates an important feature of preparation: during the intervening trials nobody could practice taking the revised first action from that room. The two blocks also differed in which rooms participants visited during those trials. [Original task and exclusion criteria](https://pmc.ncbi.nlm.nih.gov/articles/PMC6941356/)

| On return to the first room | Switched first action | Kept learned first action |
|---|---:|---:|
| A different route now led to the best reward | 41 of 88 (46.6%) | 47 of 88 |
| The usual route still led to the best reward | 7 of 88 (8.0%) | 81 of 88 |

The difference in switch rates is $(41-7)/88=17/44$, or **38.6 percentage points**. A switch favored the better route in the changed block and abandoned the better route in control. The contrast measures switching. Each count is the unique integer compatible with the original four-decimal proportion and the sample size. Of 112 people originally recruited, 88 met the authors’ initial learning criterion in every block. [Published results and methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC6941356/)

## What the totals reveal about individuals

Let $x$ count people who switched in both blocks. From the two totals alone, $x$ can be any integer from 0 to 7. Exactly $41-x$ switched only when the route changed, $7-x$ switched only in control, and $40+x$ stayed in both. Every such table contains 88 people and reproduces the two published counts. In particular, even if all seven control switchers also switched when the route changed, **34 other people still switched only when the route changed**. At the opposite extreme the count is 41. These are exact bounds on the observed sample from the two totals. Generalizing to a new group introduces sampling uncertainty.

For Joe Lewis’s dual numerical calculation, the first reading counts change-only switchers and the second counts control-only switchers. In the encoded form each change-only switch adds one on the left and each control-only switch multiplies the right by two. The aggregate pair is $[41-x\mid 2^{7-x}]$. At one extreme $[41\mid128]$ decodes to 41 and 7. At the other $[34\mid1]$ decodes to 34 and 0. In all eight possibilities subtracting the decoded readings gives the same net count of 34. The representation preserves both directions of disagreement even though the net difference alone loses them. [Phase 52 arithmetic convention](PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md)

## How far the result reaches

People can use experience acquired elsewhere to revise the first step of a familiar plan. In this sample 47 people still chose the old first step when the new one would have paid more. A single choice cannot tell us whether those 47 lacked the information, failed to retrieve it, or had it and chose differently for another reason. The experiment did not measure a person’s private experience.

The unresolved detour question requires an intervening return to the old routine. One direct test would randomly assign practice on an alternative route or equal time on an unrelated route, reopen the familiar route for everyone, then block it again after a fixed delay. Both groups would have the same destination and receive no directions on the final probe. The first unprompted detour choice and the fraction reaching the destination would show whether earlier practice helped after the familiar routine resumed.

## Reproduce the calculation

The Python script uses the two published proportions and sample size. It enumerates the tables and verifies the decoded difference in each one. The authors list participant-level source data as available on request. This analysis uses the published summaries. [Python script](../reproducibility/phase53_transfer_bounds.py) · [Computed tables and bounds](../results/phase53_transfer_bounds.json) · [Original article, DOI](https://doi.org/10.1038/s41562-017-0180-8)

```bash
python3 reproducibility/phase53_transfer_bounds.py
```
