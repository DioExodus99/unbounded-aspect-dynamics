# Phase 47 — Behavioral sensitivity versus response criterion in the UAD neural-phasing program

**Date:** December 6, 2026  
**Status:** Completed **exploratory secondary analysis of publicly available human behavioral event counts**. This is not an EEG signal analysis, a new behavioral experiment, a causal stimulation test, a preregistered discovery, or a demonstration of phenomenal consciousness.

## Research motivation

If the timing of alpha-band oscillations appears associated with reports of seeing a near-threshold stimulus, the mechanism could involve **sensory sensitivity**, **decision threshold / report criterion**, **attention**, or correlated third variables.

The original paper linked to OpenNeuro ds006171, Melcón et al. (2024), reported prestimulus alpha amplitude but not phase effects under its experimental conditions. In contrast, Pilipenko, McGowan and Samaha (2026) reported an alpha phase association with **behavioral sensitivity (d-prime) rather than decision criterion**, using a different experimental design with Gabor targets and noise, target-absent trials, and signal-detection modeling.

UAD can test how the evidence discriminates these models, but changing mathematical notation cannot itself establish why neural processes are accompanied by subjective experience.

## Data and analysis safeguards

- **Public source:** ds006171 / NEMAR on006171; de-identified behavioral event rows.
- **Development participants:** 01–24 only. All participant outcomes for IDs **25–36 remain uninspected**.
- **Task eligibility:** no-cue and informative-cue recordings only. The published event codebook documents 31/32 as absent-stimulus trial markers. The noninformative task's apparent 98/99 catch markers remain unverified and are **excluded**.
- **Response candidate recovery:** source trial-number-matched raw events 124=reported seen and 125=reported unseen, reconciled against all original labels as a separately flagged **post-hoc sensitivity analysis** in Phase 46. The original frozen Phase 46 complete-case sample remains unchanged. Authors have not yet confirmed all export/synchronization assumptions.
- **Inclusion for paired descriptive comparison:** at least **350** stimulus-present trials and **38** candidate catch trials with unique response markers in **both** conditions.
- **Analysis plan:** [Phase 47 specification committed before this calculation](PHASE_47_SDT_ANALYSIS_PLAN.md). This does not make the study blinded: publication, high-level counts and coding issues were known beforehand.

The eligible paired comparison contains **23 development participants** (subject 01 lacks an informative-cue file). The exact per-subject counts, source batch crosswalk and calculation outputs are published.

## Method: signal detection theory

For each participant and task:

- Hit: reported seen when stimulus present.
- Miss: reported unseen when stimulus present.
- False alarm: reported seen when stimulus absent (codes 31/32).
- Correct rejection: reported unseen when stimulus absent.

We computed loglinear-corrected rates, avoiding infinite probits for zero false alarms:

\[
H=\frac{\mathrm{hits}+0.5}{\mathrm{hits}+\mathrm{misses}+1},\qquad
F=\frac{\mathrm{false\,alarms}+0.5}{\mathrm{false\,alarms}+\mathrm{correct\,rejections}+1}.
\]

\[
d'=\Phi^{-1}(H)-\Phi^{-1}(F),\qquad
c=-\frac{\Phi^{-1}(H)+\Phi^{-1}(F)}2.
\]

The participant-mean value is presented for each task, not a pooled independent-trial inference. A 10,000-resample paired participant bootstrap with fixed seed 20261206 estimates descriptive 95% percentile bounds for the **informative-minus-no-cue** differences.

## Results (conditional on candidate-response crosswalk)

| Behavioral quantity | No cue | Informative cue (100%) |
|---|---:|---:|
| Mean reported hit rate, across participants | 47.21% | 49.08% |
| Mean false-alarm rate, across participants | 7.30% | 8.37% |
| Mean discrimination, d-prime | **1.429** | **1.438** |
| Mean criterion, c | **0.785** | **0.742** |

- **Mean paired d-prime difference:** informative minus no cue = **+0.0085**. Descriptive paired bootstrap 95% interval **[−0.1834, +0.2166]**.
- **Mean paired criterion difference:** informative minus no cue = **−0.0430**. Descriptive interval **[−0.1257, +0.0414]**.
- Both descriptive intervals include zero. This data summary is **insufficient to claim a robust advantage or absence of an effect**. It cannot identify effects of cueing without addressing contrast adjustments, task order, learning, fatigue and selection.

The numerical result is sensitive to choosing an event-code crosswalk, so any later change in source validation should be treated as an explicit amendment with separate analysis outputs.

### What this does and does not say about the UAD mechanism

The recorded behavior can be summarized by a signal-discrimination measure and a response-bias measure. That is **standard signal detection theory**, not newly invented UAD mathematics.

An apparent change in seen/unseen reporting does not imply that the brain's alpha **phase** changed at all, much less that it *caused* an experience. There are **no EEG waveform or alpha-phase measurements in this phase**. Likewise, even a causally demonstrated change in visual access would not by itself explain why neural activity has phenomenal character.

The two task-wide d-prime/criterion estimates are not direct tests of Pilipenko et al. (2026), which focused on variations **across prestimulus phase** within a task. They merely identify the right behavioral distinctions for such a future test.

## Proposed next physical/biological research

1. Obtain lawful raw EEG waveforms for ds006171 (on006171), which are many gigabytes and were not accessible through this current workspace's runtime.
2. Validate stimulus-onset photodiode event alignment (code 128), ambiguous noninformative cue codes and the trial-number response-marker mapping with the original authors; preserve the original Phase 46 complete-case analysis.
3. Estimate genuine posterior 8–12 Hz oscillations with a **strictly pre-event** filter or phase estimator; prevent post-event leakage, inspect EOG, sensor reference, oscillatory episodes, and bad-trial rates.
4. Fit participant-grouped models controlling for **actual contrast, alpha power, trial order, attention cue, behavioral decision criterion**, and full prestimulus EEG history.
5. Test whether neural phase adds reproducible predictive value and whether effects are on *hit and false-alarm rates in opposite or equal directions*. The existing 2024 phase-null report is an explicit rival finding to replicate, not ignore.
6. For causal interpretation, pursue **physically selective, ethically approved neural perturbations** with verified mediator isolation and independently replicated findings.

A positive predictive effect alone cannot identify a phase-specific causal mechanism; a phase-dependent d-prime effect is a sensory/perceptual process correlate, not direct access to the unresolved UAD phenomenal variable.

## Calculation correction log

An initial calculation write used an incorrect field name for candidate-catch response counts, producing unusable null summary values and zero eligible paired participants. It was immediately replaced **before drawing or reporting scientific interpretations**. The corrected program explicitly checks the response-count schema, requires a minimum eligible paired cohort, and validates probit values; the Git commit history preserves both versions. The published current result JSON contains 23 paired participants and finite values. This is a software-error correction, not a finding about the biology.

## Software, verification and source artifacts

- [Descriptive participant-level SDT output, including trial counts and bootstrap](../results/phase47_sdt_behavioral_sensitivity.json)
- [Standard-library reference Python reproducer](../reproducibility/phase47_behavioral_sdt.py). The numerical analysis was executed on the published Phase 46 connected GitHub record and passed internal count/quantile checks; **no claim is made that the standalone Python file was independently executed in this environment**.
- [Phase 46 original event-integrity audit](PHASE_46_REAL_EEG_EVENT_INTEGRITY.md)
- [Phase 46 candidate response-marker recovery addendum](PHASE_46_EVENT_LABEL_RECOVERY_AND_SDT_READINESS.md)
- Source provenance is preserved in six Phase 46 recovery batch JSONs (01_04 through 21_24), each with underlying source GitHub blob identifiers.

**Sources**
1. Melcón et al. 2024, *Psychophysiology*, https://doi.org/10.1111/psyp.14525
2. Melcón et al. dataset, NEMAR on006171, https://doi.org/10.82901/nemar.on006171
3. Pilipenko, McGowan & Samaha 2026, *eLife* 15 RP110000, https://doi.org/10.7554/eLife.110000.3
4. Green & Swets (1966), *Signal Detection Theory and Psychophysics*, standard framework.

**Disclosure:** AI-assisted calculations and documentation; not peer-reviewed, and no external scientist has endorsed this analysis.
