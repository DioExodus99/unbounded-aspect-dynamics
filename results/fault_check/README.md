# When should a warning change a decision?

**An alarm can improve the average score and still cause errors after the underlying problem disappears.** This matters for UAD because a brain recording can be misleading even when several readings agree. We tested a proposed way to correct a shared error and looked at what happens when the correction outlives the error.

[Interactive reader](Explorer.html) · [Phase directory](../../phases/README.md) · [Mathematics and replay](../../reproducibility/fault_check/README.md) · [Advance plan](../../reproducibility/fault_check/PLAN.md) · [Previous result](../orientation/README.md)

## A worked example

Imagine a pair of sensors that sometimes give reversed readings together. Three local clues can signal trouble by disagreeing. A separate reference gives a tentative answer. A warning light tries to flag the paired reversal. The joint rule looks at the light and the disagreement pattern to decide whether to keep the answer, reverse it or defer.

In phase **10,000,000** the fault affects 12.5% of cases. The light catches 75% of faults and lights up on 1.5625% of clean cases. Here the rule reverses every flagged answer. The scores below are expected percentages with the same rule throughout.

| What changes | Leave the answer alone | Use the joint rule | Difference in points |
|---|---:|---:|---:|
| Original conditions | 68.05% | 71.91% | +3.86 |
| Remove the fault | 74.07% | 73.32% | −0.75 |
| Remove the fault and add 6.25 points of false alarms | 74.07% | 70.31% | −3.76 |

Try changing the false-alarm rate in the [downloadable reader](https://raw.githubusercontent.com/DioExodus99/unbounded-aspect-dynamics/main/results/fault_check/Explorer.html). Save it as an HTML file and open it locally. You can replay any phase from 6,005,205 through 36,005,204. The slider only changes the clean-case comparison.

## How often did this work?

Each design had to gain at least one percentage point over **both** the uncorrected vote and disagreement alone, decide on at least 90% of cases and lose nothing against the uncorrected vote when the fault disappeared or fell to one eighth of its original rate. We then asked whether each successful design preserved that guarantee when false alarms increased by 6.25 points with the fault absent.

| Expected result across 30,000,000 settings | Joint rule | Guarded rule |
|---|---:|---:|
| Improved on disagreement alone under original conditions | 17,168,400 | 665,400 |
| Passed all primary requirements | 5,779,500 | 222,366 |
| Passed and kept the guarantee under extra false alarms | 0 | 0 |

All primary successes assumed a warning that never fires in error. For the joint rule, that assumption was necessary and sometimes insufficient. [Phase 6,614,695](../../phases/fault_check/06605205-07205204.md) inverts the unflagged answer in one of four disagreement patterns even with an ideal false-alarm rate. The guarded rule requires a warning and evidence that reversal still helps under a more pessimistic set of assumptions.

![At fixed 75 percent sensitivity, gains over disagreement persist with imperfect warnings while the share passing every primary check falls from 40.13 percent to zero.](warning.png)

The 5,779,500 initial joint successes also all fell below the separate vote when the warning was replaced with an equally frequent random alert. When we increased false positives while keeping the original fault rate, only 437,106 of those successes fell below the separate vote. The result depends on how the environment changes.

### Why the clean-case test was so strict

Our model makes the separate vote better than chance and equally reliable in every clean subgroup. Once false alarms are possible and some cases remain unflagged, **every** combination of pattern and warning can occur without a shared fault. Reversing any clean subgroup then costs accuracy on average. Deferring costs half as much under our scoring convention. Requiring literally zero loss rules out every change that could help. This mathematical restriction would no longer follow if a separate clue could identify subgroups where the original vote performs below chance on clean cases. [Derivation and checked algebra](../../reproducibility/fault_check/README.md)

**What if we allowed a small loss?** In a separate exploratory calculation we allowed a randomized correction on flagged cases only. With a maximum clean-case cost of half a percentage point under extra false alarms, 7,918,644 settings could gain at least one point over the uncorrected vote in the original environment. At zero allowed loss the count was zero. This comparison uses a different objective and assumes known probabilities. It supplies no recommendation for decisions about people. [Trade-offs](tradeoff.tsv) · [Examples](tradeoff_examples.tsv)

### Where did the improvement come from?

| Average expected score | Original | No fault | No fault with extra false alarms | Mean over nine conditions |
|---|---:|---:|---:|---:|
| Separate vote | 59.091% | 61.731% | 61.731% | 57.914% |
| Disagreement alone | 59.276% | 61.348% | 61.348% | 57.829% |
| Warning alone | 60.642% | 61.401% | 60.639% | 57.798% |
| Conditional independence | 60.695% | 61.373% | 60.624% | 57.820% |
| Joint sphere | 60.713% | 61.433% | 60.708% | 57.852% |
| Guarded | 59.195% | 61.731% | 61.727% | 57.935% |

The gain came from information in the warning. The square-root comparison and ordinary joint likelihood made identical decisions. The UAD sphere map preserved the ranking and recovered the original pair of scores. Averages weight each setting equally. The nine-condition mean excludes the null, includes the extreme reversal test and has no claim to represent real-world prevalence.

## Human EEG check

We revisited the [existing EEG averages](../eeg_no_report/README.md) from [Cohen et al. (2024)](https://doi.org/10.1093/cercor/bhae415). The question was whether three voltage features could warn us that a spatial EEG pattern had misidentified which stimulus condition had the longer delay between face and mask. The target was physical timing. We trained on the first 15 participants and used the same remaining 25 people in every row. These data had already been examined.

| Training task | Test task | Correct before | Errors caught | False alarms | Errors missed | Correct after reversing warnings |
|---|---|---:|---:|---:|---:|---:|
| Report a face | Report a face | 23 | 0 | 0 | 2 | 23 |
| Report a face | Watch for a ring | 10 | 0 | 0 | 15 | 10 |
| Watch for a ring | Report a face | 18 | 2 | 8 | 5 | 12 |
| Watch for a ring | Watch for a ring | 23 | 1 | 1 | 1 | 23 |

The warning never improved the number correct here. In the third row only two of ten warnings identified errors. The exact binomial 95% interval for that fraction spans 2.5% to 55.6% under a fixed rule. Omitting one training participant at a time moved the net change from six lost to six gained. In the second row 16 people had patterns absent from training, which defaulted to no warning. These are small, overlapping comparisons. The warning in this check comes from the same features and has no independent record of a paired fault.

**Next question for UAD.** Can an independently measured quality signal identify when a specific reading becomes unreliable, even on otherwise clean recordings? First check this on a known physical target with fresh participants and blinded error labels. Freeze the rule before testing. If a warning cannot distinguish errors reliably there, leave the experience question open. This study establishes no mechanism for a point of view in humans or AI.

## What the workload measured

One research question led to 10 channel pairs × 5 fault rates × 6 warning settings × 100,000 reliability combinations. Each phase ran 100,000 simulated cases across ten conditions. That is **3 trillion indexed cases**. Eight rules reused the same counts. The 30 million settings led to **39 distinct joint action tables** with fixed channel labels. Two tables alone account for 26,352,600 settings. Many designs change accuracy without changing the decision made on a given observation.

Sampling took 374.960 seconds with eight threads and 405.759 seconds on a seven-thread replay. Scoring took a separate 338.88 seconds and overlapped other work. Both runs agreed on all 50 file digests. This measures throughput for a small categorical model. It establishes neither a maximum workload nor credit usage. The replay adds no evidence.

## Browse the evidence

- [First 600,000 designs](../../phases/fault_check/06005205-06605204.md) · [Final 600,000](../../phases/fault_check/35405205-36005204.md) · [Worked scores](examples.tsv) · [Decision tables](tables.tsv)
- [Monitor summary](monitors.tsv) · [All 300 groups](groups.tsv) · [Eight methods](methods.tsv) · [Ten conditions](worlds.tsv) · [By rule](by_rule.tsv) · [Paired comparisons](comparisons.tsv)
- [EEG counts](eeg.tsv) · [Uncertainty](eeg_rates.tsv) · [Training stability](eeg_stability.tsv)
- [Primary scores](ledger) · [Checksums](checksums.tsv) · [Audit](audit.json) · [Timings](runtime.json) · [Null exceptions](null_flags.tsv)

Prepared with AI assistance for Joe Lewis's UAD project. This is exploratory research.
