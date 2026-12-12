# Could someone have an experience without giving a voluntary signal?

**A missing response leaves the question open.** Some people who show no visible command response can perform a task detected by other means. Some initially uninformative interviews later yield an answer. Neither finding establishes what happened in the cases where every test and every later report remains silent.

[Read phase 1,000,000](../../phases/silent_state/Million.md) · [Download the offline explorer](https://raw.githubusercontent.com/DioExodus99/unbounded-aspect-dynamics/main/results/silent_state/Explorer.html) · [All phases](../../phases/README.md) · [Math and replay](../../reproducibility/silent_state/README.md)

## The milestone in plain language

Imagine finding two folders of signal patterns with the labels missing. You can sort more and more examples into the folders. How would you tell which folder meant someone experienced something? You would need a separate reason to trust the labels.

In the millionth experiment, **both later questions failed together 30% of the time** by design. We also tested the harder case where nobody could provide either later answer. Using just the three passive readings, a rule scored **78.5%** when their meaning matched the model, and **21.5%** when that meaning was reversed. These are exact expected scores. The two sampled scores were 78.61% and 21.24%. We deliberately built the reversal to expose an assumption. We have no evidence that the brain reverses these signals in this way.

![Accuracy as a function of independent direction reliability](direction.png)

An independent check that selected the right direction 67.54% of the time would take this specific rule to about 60% accuracy, assuming its other properties transfer unchanged. That is a design calculation. There is no demonstrated reference for identifying experience in a completely silent person here.

## What the published human observations add

### A second question sometimes recovers an answer

[Bajwa et al., 2025, Table 3](https://doi.org/10.1038/s41598-025-12695-z) reported 52 attempted awakenings from 20 people under propofol sedation. We returned to the paired answers behind the [earlier combined count](../../notes/PHASE_137_SEDATION_BOUNDS.md). The researchers asked for a description first, then asked whether there was an experience.

| After an uninformative first response | Attempts out of 28 |
|---|---:|
| Yes on follow-up | 8 |
| No on follow-up | 4 |
| Uncertain on follow-up | 0 |
| Still no information | 16 |

That is **12 definite replies out of 28**. Looking in the other direction, six of the 22 attempts with no usable second response had a positive first description. Three of the 23 first responses indicating at least an impression were followed by an explicit no. A first blank and an explicit no need their own categories.

**Coding matters.** Counting any affirmative indication gives 31 of 52. Requiring both questions to indicate experience gives 10 of 52. The authors used a combined classification yielding 24 positive, five negative and 23 uninformative attempts. The two simple recodings illustrate sensitivity to the rule. They cannot replace the authors' classifications or reveal the true number of experiences. The order was fixed, some individuals contributed multiple attempts and a later report cannot settle exactly when an experience occurred. [Counts](questions.tsv) · [Comparisons](question_comparisons.tsv)

### Another route can detect a task even when behavior does not

[Bodien et al., 2024, Tables 2 and 3](https://doi.org/10.1056/NEJMoa2400645) compared behavioral and brain-based command following. We separated people by the tests available to them.

| Behavioral assessment | fMRI only | EEG only | Both tests available, either positive | All |
|---|---:|---:|---:|---:|
| No observable response to commands | 11/61 | 13/101 | 36/79 | 60/241 |
| Observable response to commands | 10/32 | 8/37 | 25/43 | 43/112 |

Using the same mix of testing routes for both groups changes the descriptive gap from **13.50 to 11.25 percentage points**. Other differences between groups remain. The 36 among 79 count people positive on at least one test. The two tables alone permit anywhere from zero to 36 detections unique to the second modality. We enumerated those possibilities without guessing overlap. These are limits of this table, not a claim that other records cannot narrow them.

The studies used different populations and tasks. The brain-based tasks themselves require abilities such as understanding a command. Their successful use indicates that some task performance was possible. Assessments could occur at different times. These counts cannot establish ongoing experience after the loss of every voluntary ability. [Counts and adjusted results](command.tsv) · [Union possibilities](union_possibilities.tsv) · [Direct sphere comparisons](human_chart.tsv)

## What we tested in the model

The 100,000 experiments in phases **905,205–1,005,204** share ten possible pairs of channels that can fail together and 10,000 settings per pair. Each includes 100,000 simulated cases, five readings per case, ten conditions, two hypothetical states and eight methods. That gives 10 billion cases and 80 billion scored decisions. The phase count includes shared variations on one model. It does not count people, independent theories or confirmed discoveries.

All cases begin with no measured voluntary output at the time of interest. We assigned one label for experience and the other for its absence. We then generated three hypothetical passive signals and the outcomes of two later questions. We varied answer availability, fidelity, signal strength and shared failure. The human studies did not furnish these simulated states or calibrate the rates.

**The mathematical limit.** Suppose two possible worlds swap all the remaining evidence for A and B. Every fixed rule that scores 78.5% in one must score 21.5% in the other if ties split evenly. No rule can guarantee better than 50% across that exact pair. Random guessing can achieve 50% in each. With a known direction or other independent evidence, the limit changes. This is a statement about what the specified data can identify. It cannot rule out a future biological test.

### How did the sphere rules perform?

Scores below are exact percentages averaged equally over the grid. A deferral earns half credit. Coverage is the share of cases where a rule chose A or B. The worst column averages the lowest non-null score for each design.

| Rule | Original | No later answer | Reversed, no answer | Mean worst | Original coverage |
|---|---:|---:|---:|---:|---:|
| Ordinary squared error | 71.36 | 63.42 | 36.58 | 36.50 | 100.00 |
| Later answers only | 64.62 | 50.00 | 50.00 | 50.00 | 66.83 |
| Passive only | 64.44 | 64.44 | 35.56 | 35.56 | 100.00 |
| Joint sphere, same choice as full likelihood | 72.26 | 64.35 | 35.65 | 35.65 | 100.00 |
| Sphere requiring agreement in both directions | 62.12 | 50.00 | 50.00 | 50.00 | 43.45 |

The new agreement rule chose a side in 43.45% of original cases. On those decisions it was right 77.89% of the time. Without later answers **it always deferred**. Its 50% there reflects the scoring convention. It detected nothing in those cases.

When reports could return, agreement gained at least one point on the worst of five settings over the joint rule in 59,283 designs. None of these also kept coverage at 50% in all five. **Zero designs passed the complete improvement test** against either joint or reports alone. Retain agreement as a warning about assumptions. There is no evidence to recommend it as a better general classifier.

### What would improve the experiment?

We calculated the reliability a separate reference would need to determine which way the signal points. In 32,400 designs even the best correctly oriented passive rule could not reach the illustrative 60% target. In the remaining 67,600, the median required probability of picking the right direction was 77.03%. These design counts include repeated passive settings because changing a later interview cannot strengthen a passive signal when both answers are unavailable.

In an extra calculation, 101 independent calibration examples with perfectly accurate labels and no change of direction carried 67,200 designs to the 60% target. If the direction then changed with probability 25%, only 28,400 reached it. With a 50% swap probability all fell to chance. This hypothetical analysis assumes labels whose availability is itself the unresolved question. It is not a sample-size recommendation. [Calibration grid](calibration.tsv)

## Next branch

**Does the meaning of a candidate signal stay stable when the route for answering changes?** Begin in a setting where independently verifiable events and later reports are both available. Separate event detection, reported experience and ability to act.

1. Counterbalance the first question across people. Record both answers, including explicit negatives, disagreement, uncertainty and missingness. Mark the timing of every change in responsiveness.
2. Fix a decision rule on one group before testing it on new people and a different reporting route. Include the same physical events under instructions to act and to remain still. Voluntary stillness cannot stand in for inability to act.
3. If the relationship follows motor demands or prompt order, stop the transfer claim. If it survives, test it against recall delay and shared failures. Even success at this step would establish stability against those changes only. The completely silent cases stay unresolved until there is an independently defensible way to identify them.

## Inspect and reproduce

[Protocol](../../reproducibility/silent_state/PLAN.md) · [Seven Lean checks](../../reproducibility/silent_state/Proofs.lean) · [Audit](audit.json) · [Checksums](checksums.tsv) · [Raw score ledgers](ledgers) · [Viewer](Explorer.html)

[All methods](methods.tsv) · [All conditions](conditions.tsv) · [Families](families.tsv) · [Paired wins and losses](paired.tsv) · [Pass criteria](criteria.tsv) · [Worked cases](examples.tsv) · [Null flags](flags.tsv)

Prepared with AI assistance for Joe Lewis's UAD project. This study provides design tests and aggregate reanalysis. It supplies no diagnosis, validated consciousness detector, or inference about a particular human or AI.

[Continue to the next study](../orientation/README.md) for a test of reference errors, calibration transfer and the limits of a shared correction.
