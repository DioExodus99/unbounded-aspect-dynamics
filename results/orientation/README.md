# Can disagreement tell us when to distrust a signal?

**Sometimes. We have to know which readings can go wrong together.** If three local clues change direction at the same time, the odd one out stays the odd one out. That disagreement can warn us about an error in a separate reference. The warning becomes misleading when the assumed source of error disappears.

[Phase 6,000,000](../../phases/orientation/5905205-6005204.md#phase-6000000--when-local-3-and-separate-flip-together) · [Download the offline explorer](https://raw.githubusercontent.com/DioExodus99/unbounded-aspect-dynamics/main/results/orientation/Explorer.html) · [All phase ranges](../../phases/README.md) · [Mathematics and replay](../../reproducibility/orientation/README.md)

## A concrete example

Imagine three instruments pointing left, left and right. A wiring change flips all three to right, right and left. Instrument three still disagrees with the others. If that instrument and a fourth reference sometimes share a fault, its disagreement could tell us when to double-check the fourth one.

In **phase 6,000,000**, the third local reading and separate reference flip together in 31.25% of cases by assumption. When local three is the odd one out, the separate vote is wrong in 14.86% of all cases and right in 8.18% of all cases. The difference, **6.68 percentage points**, is what we gain by reversing that vote just in those cases.

| What happens to the shared fault? | Separate reference alone | Correction using disagreement |
|---|---:|---:|
| Present at the assumed rate | 59.03% | 65.71% |
| Absent | 74.07% | 70.86% |

![The example correction falls behind the separate reference when shared errors become uncommon](transfer.png)

The correction helps above a shared flip rate of about 10.14% here. That threshold applies only to this simulated example with all other inputs held fixed. The chart illustrates an important trap. Fixing a hardware problem can make an old statistical correction counterproductive.

## What the five million phases test

Phases **1,005,205 through 6,005,204** are 5,000,000 configurations of one model. The project phase count is cumulative. The ten different pairs of channels, five shared failure probabilities and five individual reliability settings with ten levels each give 50 blocks of 100,000 designs. Some variants are equivalent under a relabeling of channels.

Each phase contains 100,000 pseudorandom cases, split equally across ten conditions and two hypothetical states. Eight methods score the same cases. Across the batch that represents **500 billion cases**. Each case is a single draw from the joint distribution of the four comparisons implied by five readings. We also computed every outcome probability directly. These designs test the assumptions of an experiment. They add no new participants, independent biological theories or validated markers of consciousness.

### The strongest result and the cost

The symmetric rule averages the two possible local directions before comparing square-root probability profiles. Its two expected scores are identical. In this model it attains the highest possible worst score across the original and local-reversed conditions. It can still lose when the process generating the data changes.

| Rule | Original | Local signs reversed | All four references reversed |
|---|---:|---:|---:|
| Separate vote | 59.09% | 59.09% | 40.91% |
| Ordinary squared error | 65.89% | 40.45% | 34.11% |
| Joint likelihood | 66.20% | 40.98% | 33.80% |
| Symmetric rule | 59.28% | 59.28% | 40.72% |

These are equally weighted averages of exact expected accuracy. Half credit is given to deferrals. The symmetric rule decided in 99.992% of the original cases in expectation. The symmetric rule's mean gain over the separate vote in the main comparison was **0.184 percentage points**. Accounting for local reversals costs substantial accuracy when the original direction is trustworthy.

- **609,600 designs** improved on the separate reference. The remaining 4,390,400 tied it, with no losses in the two specified directions.
- **251,010 designs** gained at least one point against both the separate and joint rules on the worse of the two directions.
- **40,887 designs** also stayed within five points of the original joint score and retained 90% coverage in both directions. That is about 0.82% of the grid. These are model candidates only.
- **All 609,600 gains became losses** when we eliminated the paired flip without changing the correction. This includes all 40,887 candidates. In a further test, distributing the fault uniformly among the nine other possible pairs also made all those gains negative on average over fault locations.

The gains occurred only when one local reference shared an error with the target or with the separate reference. When the two affected channels were both local, or the target and separate reference failed together, this correction offered no strict gain over the separate vote.

### What changed in sphere math?

The direct UAD sphere still preserves the two original accuracy values. A square-root representation also preserves the likelihood ordering. **The useful change was deciding which observations belong together before applying those representations.** We put patterns into four groups according to which local reading disagrees, counting unanimity as its own group. The new [algebra and Lean checks](../../reproducibility/orientation/README.md#why-the-correction-works) show why this works for a two-direction uncertainty set and why a complete reversal restores the earlier chance limit. The score is equivalent to conventional likelihood on those grouped observations.

## Additional tests after the planned run

**Timing matters for copies.** Copying one local reading to the other two before a paired error lets a later disagreement expose the error. Copying after the error erases disagreement. In the latter case the correction exactly tied the separate vote across all designs. The advantage depends on knowing when duplication and failure arise.

**How confident must we be about the fault?** Among the 609,600 winning designs the median break-even probability was 71.24% that the assumed paired model applies, if its only alternative is no paired error. Only 118,200 kept a strict gain when those two models were equally likely. This probability of which model applies differs from the per-case flip rate. [Transfer sensitivity](reliance.tsv) · [Wrong pair analysis](drift.tsv) · [Milestones](markers.tsv)

## What did the human EEG show?

We used the previously archived averages from [Cohen et al. (2024)](https://doi.org/10.1093/cercor/bhae415). The same people performed a face-report task and a task watching for a green ring. We used the first 15 people to set each rule, and the remaining 25 to ask which condition had the longer physical gap between a face and its mask. This is a retrospective comparison on public averages. Earlier project work had already inspected these data.

| Feature tested on the same 25 ring-task participants | Trained on face reports | Trained on ring task |
|---|---:|---:|
| P1 amplitude | 23/25 | 23/25 |
| N2 amplitude | 22/25 | 22/25 |
| P3b amplitude | 9/25 | 16/25 |
| Centered N2 pattern across 14 electrodes | 10/25 | 23/25 |
| Majority of three amplitudes | 22/25 | 23/25 |

For the spatial pattern, 14 people's orderings changed from wrong to right and one from right to wrong. The observed difference was 52 percentage points. Resampling test participants alone gave a 95% percentile interval of +28 to +72 points. An **additional** analysis refitted after resampling both training and test people. The interval widened to **−8 to +64 points**. We do not have a stable estimate of the training advantage.

We also tried learning when to reverse the spatial vote using the three amplitude features. With face-report calibration, 16 of the 25 test cases fell into patterns unseen in the 15 internal training comparisons. The correction left the 10/25 score unchanged. With ring calibration it corrected one error and introduced one, leaving 23/25 unchanged. These EEG features share electrodes and participants. They do not instantiate independent references or establish the assumed simulation fault.

**What remains open?** The EEG exercise predicts a physical ordering, with one pair of condition averages per person. A ring-task participant was able to act. The data cannot tell us what was experienced in a completely silent interval. The next useful test is to document, independently, which channels share preprocessing or measurement errors. Freeze a correction using those known relationships, then ask whether it holds on a new group after a known change in the measurement process. If the error relationship cannot be verified, keep the result unclassified.

## Evidence and verification

- [Advance plan](../../reproducibility/orientation/PLAN.md) · [Simulation code](../../reproducibility/orientation/sample.cpp) · [Proofs](../../reproducibility/orientation/Proofs.lean) · [Full report reader](../../reproducibility/orientation/read.py)
- [Eight rules](methods.tsv) · [All conditions](worlds.tsv) · [All 50 blocks](families.tsv) · [Per-rule block scores](by_rule.tsv) · [Pairwise comparisons](paired.tsv) · [Worked examples](examples.tsv)
- [EEG counts](eeg.tsv) · [Training estimates](eeg_training.tsv) · [Paired comparisons](eeg_paired.tsv) · [Shared errors](eeg_errors.tsv) · [Exploratory correction](eeg_exploratory.tsv) · [Training uncertainty](refit.tsv)
- [Primary ledgers](ledger) · [Checksums](checksums.tsv) · [Null flags](null_flags.tsv) · [Audit](audit.json) · [Offline viewer](Explorer.html)

Prepared with AI assistance for Joe Lewis's UAD project. The findings describe a mathematical model and a secondary analysis of human data. They do not establish a consciousness detector in humans or AI.

[Next study · Can a warning tell us when to stop correcting?](../fault_check/README.md)
