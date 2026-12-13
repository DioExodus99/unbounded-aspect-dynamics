# When does a warning make a reading more trustworthy?

**Protecting each subgroup cost less than one percentage point in the share of settings that passed.** The rule that protected the overall average passed in 85.42% of settings. The rule that protected each subgroup passed in 84.51%. Both struggled when a warning changed meaning.

[Two-page brief](UAD_100M_Report.pdf) · [Replay any phase](Explorer.html) · [Phase 100,000,000](../../phases/quality/099005205-100005204.md#phase-100000000--reliability-profile-63994795) · [Methods and proofs](../../reproducibility/quality/README.md) · [Advance plan](../../reproducibility/quality/PLAN.md) · [Phase directory](../../phases/README.md)

## A concrete example

Imagine a sensor that answers a yes-or-no question. Three nearby sensors give another clue. They may agree, or one may disagree with the other two. A separate warning can turn on in either case. Should we reverse the answer when a warning appears?

In [the previous study](../fault_check/README.md), the sensor was equally reliable in every group once a shared fault disappeared. That assumption penalized every correction on clean cases. This time, a warning can also identify ordinary errors. We tested whether that change lets a correction keep working after the shared fault is removed.

In phase **100,000,000** the pooled rule reverses a flagged vote when any one of the three nearby sensors disagrees. The local rule only reverses it when sensor 1 or 2 disagrees. All numbers below are expected accuracies for this setting.

| Condition | Keep the vote | Protect each subgroup | Protect the average |
|---|---:|---:|---:|
| Original | 57.76% | 63.53% | 63.72% |
| Remove the shared fault | 57.81% | 70.31% | 69.53% |
| Exchange 25% of clean cases between warning states | 57.81% | 64.06% | 61.33% |
| Exchange 50%, erasing the warning signal | 57.81% | 57.81% | 53.13% |
| Exchange 100%, reversing the signal | 57.81% | 45.31% | 36.72% |

Look at the flagged cases where sensor 3 disagrees. At 25% exchange the vote is right **60.94%** of the time. Reversing it cuts accuracy to **39.06%**. Gains in the other groups conceal that loss. In this study a subgroup is a combination of sensor readings and warning state. These groups are artificial.

For a check you can try yourself, [download the reader](https://raw.githubusercontent.com/DioExodus99/unbounded-aspect-dynamics/main/results/quality/Explorer.html), open it locally and move the slider past **35.71%**. The original pooled correction then lowers the overall score. We extended the UAD sphere comparison to record the starting gain and how quickly it erodes. Ordinary arithmetic and sphere coordinates give the same cutoff. [Derivation](../../reproducibility/quality/README.md#how-much-change-can-the-rule-tolerate)

## What the tests required

Each rule had to beat **both** the unchanged vote and a rule using only the disagreement pattern by at least one percentage point in the original setting. It had to answer at least 90% of cases. Its average score could never fall below keeping the vote in three checks involving removal of the fault, a rare fault and 25% exchange. The local rule imposed that last protection separately in every subgroup. The exact rules used known probabilities. The learned versions estimated them from 64 extra labeled cases per cell and training condition.

| Rule | Primary passes | Of those, any subgroup loss in the three checks | Of those primary passes, kept the average in all four further tests |
|---|---:|---:|---:|
| Warning alone | 38,826,798 | 30,977,395 | 0 |
| Pattern and warning together | 74,585,677 | 28,867,472 | 0 |
| Local | 84,513,500 | 0 | 0 |
| Pooled | 85,419,647 | 31,708,677 | 0 |
| Learned joint | 65,511,547 | 30,024,881 | 1,023,473 |
| Learned local | 76,773,314 | 3,101,420 | 34,658 |
| Learned pooled | 72,777,844 | 30,696,613 | 1,045,566 |
| Defer on disagreement between learned joint and local | 30,351,790 | 1,572,932 | 17,388 |

The two baselines cannot beat themselves. The pooled rule added **906,147** primary successes over the local rule. Its average original accuracy was 62.50%, compared with 62.24% for local and 56.79% for keeping the vote. Across the first eight environments, the averages were 60.62%, 61.41% and 57.61%, respectively. The best rule depends on what changes are expected and who must be protected.

A second question asks whether the lowest score among the 32 cells in the original and three protected conditions improved. The pooled rule raised this minimum in 69,153,697 settings and lowered it in 167,888. The local rule raised it in 69,021,384 and never lowered it. Raising a minimum and protecting every subgroup are different goals. [All ten rules](methods.tsv) · [Individual conditions](worlds.tsv)

## Where the guarantee breaks

Among 85,419,647 pooled passes, 45,695,419 retained the average guarantee when the flag lost its meaning, 29,461 when it reversed, 61,055,767 when the shared fault moved and 78,846,073 when the instrument improved. **Zero passed all four together.** Every test used the same action table chosen for the original problem.

![Of the initial 85.42 million passing pooled rules, 45.70 million still match or beat keeping the vote at half exchange and 29,461 do so at full exchange.](exchange.png)

The learned pooled rule passed all four extra tests in 1,045,566 settings. Small training samples sometimes select a different combination of reversals. Learning lost 12,641,803 initial passes and added none relative to the exact pooled rule. A single training draw per setting cannot establish whether a particular learned solution will persist. The sharp difference between calibrated and exact rules motivated the following additional analysis.

### Could another fixed rule do better?

**Exploratory, chosen after seeing the results.** We searched the same 256 possible ways to keep or reverse answers again. This time we supplied the true probabilities for all seven changed environments and required no overall loss in any of them. There was a solution meeting the original one-point improvement in **17,797,715** settings. Every one sacrificed accuracy in at least one subgroup in a changed environment. The first example occurs in [phase 36,005,468](../../phases/quality/036005205-037005204.md). It gives up some original accuracy by also reversing an unflagged group. The stronger average guarantee comes from knowing the possible changes in advance. It has no independent validation.

There is a reason subgroup protection is harder. Without a shared fault, every quiet group is better than chance. After a complete exchange, each flagged group inherits one of those better-than-chance rates. Reversing a quiet group hurts it in the first situation. Reversing a flagged group hurts it in the second. A fixed rule that protects every cell in both must keep every vote. That rules out a one-point improvement under this model. [Algebra](../../reproducibility/quality/Proofs.lean) · [Exploratory decisions](exploratory_masks.tsv) · [Exchange thresholds](thresholds.tsv)

### What if the direction itself is hidden?

When every original correctness probability is complemented, the observable answers for a random balanced case have the same distribution, but each rule's expected score changes to one minus its previous score. No rule using only those observations can guarantee better than chance across that pair. In the separate random-vote control every expected score is 50%. Eight sampled results across two settings differed from chance by more than three points. They reproduced exactly. The largest departure of any rule after pooling the null cases was 0.000149 percentage points, below the 0.1-point stop threshold. [Exceptions](null_flags.tsv) · [Audit](audit.json)

## What happened with human EEG?

We reanalyzed [existing N2 scalp maps](../eeg_no_report/README.md) from [Cohen and colleagues (2024)](https://doi.org/10.1093/cercor/bhae415). We asked which of two averaged conditions had the longer delay between face and mask. A weak match to a training pattern might flag a wrong answer. The 15 training participants and 25 evaluation participants were the same people used previously. Each row uses the same 25 evaluation participants.

| Train → evaluate | Errors among weak matches | Errors among stronger matches | Correct before → after |
|---|---:|---:|---:|
| Report → report | 2/10 | 0/15 | 23 → 23 |
| Report → ring | 11/15 | 4/10 | 10 → 10 |
| Ring → report | 4/15 | 3/10 | 18 → 18 |
| Ring → ring | 2/17 | 0/8 | 23 → 23 |

Only 2 of 8 weak matches were wrong in report training and 4 of 8 in ring training. The rule required **more than half** to be wrong, so it made no reversals. The 11/15 result appeared in evaluation. Its exact 95% binomial interval runs from 44.9% to 92.2%. Using that result to decide the rule would reuse the answers it is meant to predict.

Removing one training person at a time changed the decision to reverse in 1 of 15 report fits and 9 of 15 ring fits. The net effect ranged from 13 answers lost to 5 gained across the four comparisons. These checks share people. The physical delay is known, but the EEG averages do not tell us what someone experienced in an individual trial. This is a retrospective check with no new participants. [Rates and uncertainty](eeg_rates.tsv) · [Training sensitivity](eeg_sensitivity.tsv) · [All deletions](eeg_deletions.tsv) · [Counts](eeg.tsv)

**Next question for UAD.** Can an independent quality measure predict errors on a known physical target in new people, then retain its meaning across tasks? A useful follow-up would freeze the rule before examining a fresh group, repeat calibration, and report the worst subgroup alongside the average. Until an observable target is independently linked to experience, this method cannot identify a point of view in a person or an AI.

## What the workload measured

The range **36,005,205–136,005,204** contains 100,000,000 distinct probability profiles within one simulation family. Each profile used 100,000 test cases plus 2,048 calibration cases. The total is **10 trillion test cases and 204.8 billion calibration cases**. The ten rules share the same test cases. The exact pooled rule produced only 33 distinct action tables. Replays contribute no additional evidence.

Sampling took 85.69 seconds with eight threads, 96.92 with seven and 93.33 with six. Scoring on the latter two runs took 69.10 and 67.01 seconds separately. This is throughput for a compiled, vectorized binary simulation. The run does not measure conversation capacity, credits or a maximum possible workload.

[Ordered results](ledger) · [Block counts](blocks.tsv) · [Full reductions](block_counts.tsv) · [Sample comparisons](sample_comparisons.tsv) · [Action tables](tables.tsv) · [Independent replays](replay.tsv) · [Timings](runtime.json) · [Hashes](checksums.tsv) · [Lean audit](lean.log)

Prepared with AI assistance for Joe Lewis's Unbounded Aspect Dynamics project. Exploratory research, pending independent review.
