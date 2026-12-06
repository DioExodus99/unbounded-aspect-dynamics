# UAD Phase 46 — Real behavioral event audit and response-marker discrepancy

**Date:** December 6, 2026  
**Status:** Completed exploratory audit of published human **behavioral event metadata**, no raw EEG analysis. No novel neural mechanism, physical consciousness detector, or experimental manipulation established.

## Question and source

The question is whether any future neural phase predictor of *reported seeing* could instead be tracking stimulus contrast, response behavior, experimental conditions, or missing data.

Source: [OpenNeuro ds006171](https://openneuro.org/datasets/ds006171), [NEMAR on006171](https://nemar.org/dataset/on006171), DOI 10.82901/nemar.on006171; CC0. Associated study: Melcón et al., *Psychophysiology* (2024), DOI [10.1111/psyp.14525](https://doi.org/10.1111/psyp.14525). The original investigators **already reported** alpha-amplitude associations but no reliable alpha-phase effect under their three cueing paradigms. We do **not** claim their findings as UAD discoveries.

Dataset mirrored 36 subject directories, but we accessed only **sub-01 through sub-24**, and only their **no-cue** event records for outcomes. Subjects **sub-25 through sub-36 remain uninspected and reserved** for a fixed internal holdout. Published study results are already known, so any UAD secondary analysis is *exploratory*, not independent preregistration.

### Frozen analysis and amendments

- [Initial event-audit plan](PHASE_46_PREDECLARED_EVENT_AUDIT.md) committed **before** inspecting participant outcome rows.
- [Amendment A](PHASE_46_AMENDMENT_A_CODEBOOK.md) logged after finding cued-task stimulus codes (e.g., 103, 112, 114) not explained by the generic event JSON. The cross-condition analysis was **paused**, rather than guessing the codes.
- [Addendum B](PHASE_46_ADDENDUM_B_RESPONSE_MARKERS.md) and [Addendum C](PHASE_46_ADDENDUM_C_MARKER_CONCORDANCE.md) explicitly mark **post hoc quality-control** investigations. They do not retroactively alter primary counts.

In no-cue records, stimulus-present codes 11, 12, 21, 22 and catch codes 31, 32 are documented. The explicit subjective_r field gives seen=1 and unseen=0. We required exactly one unambiguous stimulus/catch class, a consistent explicit response, and a unique finite contrast for stimulus-present trials. We did not impute missing reports.

## 1. Observed primary event-audit results

| Quantity | Count |
|---|---:|
| Development participants with parsed no-cue TSVs | **24** |
| Public event rows inspected | **30,126** |
| Distinct numbered event-trial groups (includes unclassified records) | **9,615** |
| Usable stimulus-present trials | **6,788** |
| Seen reports among eligible stimulus-present trials | **3,217** |
| Unseen reports | **3,571** |
| Pooled reported-seen proportion | **47.39%** |
| Valid catch/no-stimulus trials | **748** |
| Seen reports on catch trials (false alarms) | **52** |
| Pooled catch false-alarm proportion | **6.95%** |
| Unclassified groups with no recognized event type | **20** |
| Trial groups with missing explicit subjective response | **2,059** |
| Conflicting explicit response labels | **0** |
| Labeled stimulus-present trials with missing/conflicting contrast | **0** |
| Participants with >=355 usable present and >=35 usable catch trials | **16 of 24** |

All figures above are about published behavioral event metadata, **not EEG phase, neural causality or measured phenomenal experience**.

### Prespecified stimulus-contrast confound check

Within each participant × visual hemifield stratum with sufficient variation, divide present trials by that stratum's median **Gabor contrast** (strictly lower vs strictly higher; ties excluded). Compare reported-seen fractions.

- **48** eligible strata across 24 participants.
- **43** had higher reported-seen frequency in the higher-contrast half, **3** had lower frequency, **2** had equal rates.
- Median higher-minus-lower contrast association: **+14.44 percentage points**; mean **+13.39 percentage points**.
- First-versus-second-half observed seen-rate difference: participant median approximately **+0.28 percentage points**, ranging roughly from **−7.78 to +18.27 percentage points**.

These are descriptive associations, **not a randomized contrast intervention or proof of a causal effect**. The published experiment calibrated and adjusted contrast online, informed by prior responses. No significance p-values or new subjective-experience claims are warranted. In any valid neural-phase analysis, actual stimulus contrast and temporal/task history must be treated as potential competing explanations.

## 2. Post hoc source-field investigation: apparent missing labels

Eight development participants (08, 13, 14, 15, 16, 18, 20, 24) had 100 or more trial groups where the derived subjective_r field was absent. We then compared it to the actual raw response-marker codes defined in the public BIDS JSON: **124 = seen**, **125 = unseen**.

| Post hoc field/marker check | Observed |
|---|---:|
| Trial groups with both explicit subjective_r and exactly one raw 124/125 marker | **7,536** |
| Explicit-label/raw-marker agreements | **7,536 / 7,536** |
| Mismatches in those labeled groups | **0** |
| Missing subjective_r but exactly one 124 or 125 marker present | **2,051** |
| Missing subjective_r and no 124/125 marker | **8** |
| Both marker codes in one classified trial | **0** |

**Distinctive pattern:** Each of the eight partially labeled subjects had **exactly one** trial with no raw 124/125 response marker, coinciding with the **first trial where the explicit subjective_r field became missing**. Later trials in those files generally still have raw response markers, but the explicit field stays empty. The eight onset trial numbers are respectively **178, 273, 158, 118, 37, 162, 55, 168** for the subject IDs listed above.

This is consistent with a **possible** data conversion/alignment interruption after an absent raw event trigger. We do **not** know whether that was the cause; it is neither proof of error in the original experiment nor proof that a participant did not answer. Raw response triggers and derived fields come from the same recording; their agreement is a source-integrity check, **not independent replication**.

**Important integrity choice:** The 2,051 raw markers have **not** been used to overwrite or silently extend the frozen 6,788-trial primary sample. Any label recovery must receive independent codebook validation and be reported as a separately declared sensitivity analysis.

A technical inquiry was sent to the original dataset's corresponding author, Professor Almudena Capilla, asking about composite cued-task codes, photodiode alignment and missing-label behavior. Gmail confirmed sending, **not a scientific reply or endorsement**.

## 3. Implication for UAD

Our key explanatory target remains why any physical neural process should be accompanied by subjective experience. Phase 46 does not resolve it.

In the proposed future model, reported visibility Y can covary with phase P without P causing experience, because **contrast C**, **attention A**, **history H**, and latent excitability U may affect both neural data and responses. Online contrast adaptation can cause previous reports to affect future stimulus strength. Therefore a successful phase-based classifier must outperform strong models containing contrast, history, alpha power, attention and response bias, **using the same EEG history information**.

A phase representation is not an independently discovered physical law. Even excellent held-out prediction of subjective *reports* would not, by itself, identify the cause of **phenomenal experience**.

## 4. Reproduction and provenance

- [Reproducible Python audit with synthetic self-test](../reproducibility/phase46_audit_nocue.py), using only BIDS no-cue event TSVs for subjects 01–24.
- [Primary aggregate counts and original source blob SHA-1 identifiers](../results/phase46_nocue_development_summary.json).
- Primary real-event batches: [01–08](../results/phase46_nocue_dev_batch01_08.json), [09–16](../results/phase46_nocue_dev_batch09_16.json), [17–24](../results/phase46_nocue_dev_batch17_24.json).
- Post hoc [raw-marker agreement summary](../results/phase46_marker_concordance_summary.json), [raw-marker check](../results/phase46_posthoc_response_marker_qc.json), and two batches [01–12](../results/phase46_marker_agreement_batch01_12.json) and [13–24](../results/phase46_marker_agreement_batch13_24.json).
- [GitHub Actions smoke-test configuration](../.github/workflows/phase46_smoketests.yml) is published. Do not assume a hosted CI run passed without checking it.

The initial real-data summaries were computed from the source TSV contents retrieved via our connected GitHub source mirror. The independent Python implementation has been tested on **synthetic fixtures**, but a complete end-to-end rerun on downloaded original human data remains necessary to cross-check the exact outputs. The sandbox environment could not directly fetch the large original EEG BDF recordings. **No raw EEG waveforms were analyzed**.

## 5. Follow-up scientific gates

1. Obtain a codebook/extraction clarification from the original investigators. Do not guess composite cue codes or cause of missing derived fields.
2. Independently rerun the no-cue BIDS parser against complete locally downloaded files; reconcile any discrepancies publicly.
3. If the authors validate the marker interpretation, run a **separately documented sensitivity audit** using recovered report markers; retain the original sample untouched.
4. Only then investigate real prestimulus alpha power and phase using leakage-safe signal processing, participant holdouts and fair conventional history models.
5. Seek independent replication and selective causal interventions where scientifically and ethically appropriate. A neural correlate of a report does not prove a mechanism of phenomenal experience.

## References

1. Melcón, M., et al. (2024). *Perception of near-threshold visual stimuli is influenced by prestimulus alpha-band amplitude but not by alpha phase*. Psychophysiology 61, e14525. https://doi.org/10.1111/psyp.14525
2. Melcón, M., Stern, E., Arana, L., Capilla, A. (2026). Open dataset NEMAR on006171, DOI 10.82901/nemar.on006171.
3. BIDS source metadata and event-code files: https://github.com/nemarDatasets/on006171.
4. Internal predecessor: [Phase 45 causal identifiability study](PHASE_45_CAUSAL_PHASE_IDENTIFIABILITY.md).

**Independent exploratory research coordinated with substantial AI assistance. Not peer reviewed. No endorsements implied.**
