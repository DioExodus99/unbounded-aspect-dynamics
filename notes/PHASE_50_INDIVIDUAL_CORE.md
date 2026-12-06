# Phase 50 — Does a person's early EEG phase pattern predict their later visual reports?

**Finding.** Allowing each person a different relationship between 10 Hz phase and visual reports did not improve average prediction on their later trials. The question of what makes experience belong to an individual remains open.

## The proposed core

Joe Lewis asked whether the apparent privacy of conscious experience points to a core within each individual. Privacy, persistence, and anatomical location are three distinct claims. A person could have a private point of view even if the underlying mechanism worked the same way in everyone. Conversely, a distinctive EEG pattern can arise from attention, response strategy, sensory processing, or recording geometry. The present experiment tests one candidate for a repeatable individual difference within a session.

The motivating statistical possibility is straightforward. Two participants could have opposite phases associated with reporting a target. A single group estimate could then be close to zero even when each individual's association is repeatable. Studies using another temporal-prediction task have investigated participant-specific optimal phase. The [Phase 50 plan](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/e01599782dca7a257d093f1940b69bbf5bb366a2/notes/PHASE_50_INDIVIDUAL_CORE_PLAN.md) fixed our comparisons before this run. For the other experimental design see [Samaha et al., 2015](https://pmc.ncbi.nlm.nih.gov/articles/PMC4500260/).

## Early-to-late prediction

We used all 6,552 eligible no-cue trials from [Phase 49](PHASE_49_TIMING_SENSITIVITY.md), split chronologically within each of 24 development participants. The pooled early halves supplied the shared coefficients for contrast, trial time, alpha power, phase, and the specified interactions. Each person’s early trials calibrated their tendency to report seeing a target and the average difference between their responses to targets and catch trials. This calibrated baseline already includes the same shared phase terms for everyone. We then tested the additional value of fitting person-specific phase coefficients.

Calibration used 3,270 trials. Evaluation used the remaining 3,282, including 347 catch trials and 25 false alarms. Each person had one session. The code checked that the EEG windows on either side of each split did not overlap. Subjects 25–36 remained reserved. These are exploratory tests on a previously studied development cohort.

| Comparison on later trials | Mean gain in nats/trial | Descriptive 95% interval | Participants improved |
|---|---:|---:|---:|
| Personal phase terms over calibrated baseline (primary) | −0.00254 | [−0.00701, +0.00153] | 11/24 |
| Additional personal phase-by-target terms over personal shared phase terms | −0.00120 | [−0.00277, −0.00005] | 10/24 |
| Own phase coefficients over the average score using each of the 23 other people's coefficients | +0.00162 | [−0.00282, +0.00577] | 16/24 |

Positive gain means better prediction. In the identity comparison only the four phase adjustments were exchanged. Each person kept their own calibrated baseline. The own-coefficient model scored slightly better on average than borrowing from other people, but its score was worse on average than leaving those adjustments out. Both the primary and the identity-comparison intervals span zero. The intervals resample participants and condition on the fitted shared parameters. The design measures same-session prediction; it cannot establish stability across days.

## Check and interpretation

A positive-control simulation assigned known, different preferred phases to 24 artificial participants. The personalized model beat the baseline for all 24, by 0.155 nats/trial on average. This verifies that the procedure can recover a strong inserted signal. It does not establish power to detect a small one. Even the extra phase-by-target terms had a small predictive gain in this simulation, although the simulated personal effect was shared across targets and catches. Penalization and finite samples make a predictive gain insufficient to identify the generating mechanism.

The human data give no reliable support here for a stable individual 10 Hz phase marker. Single-session EEG during a visual task cannot distinguish a localized core from a distributed process or establish first-person privacy. A more direct follow-up would define which function a proposed core maintains (for example, binding separate sensory contents into one reported percept), and test its stability across tasks or sessions while measuring ordinary detection and reporting separately.

## Reproduction

Recreate the development feature files using the [Phase 49 instructions](PHASE_49_TIMING_SENSITIVITY.md). The script checks the recorded source digests and cohort size, fits all models, runs the positive control, and prints the [aggregate and participant-level scores](../results/phase50_individual_phase.json).

```bash
OPENBLAS_NUM_THREADS=1 python reproducibility/phase50_individual_phase.py development/revised49
```
