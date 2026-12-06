# Phase 46 — Cross-audit reconciliation and scope control

**December 6, 2026.** Two complementary analyses of the publicly released OpenNeuro ds006171/NEMAR on006171 development event logs are now archived. This note links and reconciles them without overwriting their provenance or pretending they are independent experimental replications.

## Existing broad audit

The [Phase 46 multi-task integrity study](PHASE_46_REAL_EEG_EVENT_INTEGRITY.md) inspected **70 available event TSV files**, spanning the no-cue, noninformative cue and informative cue tasks from development subjects 01–24. The codebook mismatch for composite cued-task triggers was flagged as an uncertainty, not validated by the original authors.

Its published no-cue summary reports:
- 9,595 candidate stimulus/catch trials: 8,636 stimulus-present and 959 catch.
- 6,788 labeled present trials: 3,217 reported seen, 3,571 unseen.
- 1,848 missing present-trial derived labels and 211 missing catch-trial derived labels.
- 748 labeled catch trials including 52 false alarms.
- Pooled mean Gabor contrast: **0.03223445** in labeled seen trials versus **0.03242747** in unseen trials.

## New focused no-cue supplement

Our [Phase 46 frozen no-cue behavioral supplement](PHASE_46_REAL_BEHAVIORAL_AUDIT.md) deliberately limited its outcome analysis to those 24 participants' **no-cue task** because this code family was directly supported by the inspected JSON event dictionary.

It reproduces **exactly the same 6,788 labeled stimulus-present count**, 3,217 seen, 3,571 unseen, 748 labeled catch and 52 false alarms. Its 9,615 distinct numbered groups contain 20 preamble/unclassified groups beyond the 9,595 stimulus/catch candidates in the broad audit. Those denominators reflect different inclusion boundaries, **not disagreement about the eligible behavioral sample**.

The supplement adds the **prespecified within-person, within-hemifield Gabor contrast split**: 43 of 48 strata have higher reported-seen rate in the higher-contrast half, three the reverse, two equal; median difference **+14.44 percentage points**. This is an observational association in an adaptively calibrated task, not causal evidence.

**Important caution about aggregation:** The broad audit's *pooled mean contrast* happens to be slightly *lower* for seen than unseen trials, whereas the supplementary *within-stratum contrast-split report frequency* usually rises with contrast. These are **different estimands with different weights and conditioning**, so this is an indication to model participant-specific thresholds and task history, **not sufficient evidence to assert a formally established Simpson's paradox or any new effect**.

## Post hoc source-integrity reconciliation

The focused supplement's post hoc field/trigger audit found **7,536/7,536 agreement** between explicit subjective_r responses and same-trial 124/125 raw response triggers. Of **2,059** no-cue trial groups with a missing explicit field, **2,051** still contain a single response marker and **eight** have none. One raw-marker gap occurs at the beginning of each of eight partial-label runs; later responses remain in raw triggers while the derived field remains empty.

The broad audit had separately recorded **1,840 raw response candidates** among **1,848 missing-labeled present trials**. Adding the 211 missing-labeled catch trials with response markers gives **2,051** potential candidates, matching the focused post hoc tally. The broad audit also flagged source-table sample-index formatting issues and recorded a photodiode-pairing audit; the focused supplement did not attempt EEG timing reconstruction.

**No recovery of the 2,051 missing fields was performed in either primary result.** The possible source-annotation mismatch must be checked by its authors before any sensitivity reclassification.

## Interpretation and next required control

- Both reports share the **same existing public dataset**, so their agreement verifies arithmetic and methods but is not independent biological replication.
- The previous paper (Melcón et al., *Psychophysiology*, 2024, DOI 10.1111/psyp.14525) reported a prestimulus **alpha-amplitude but not robust alpha-phase effect**. Neither of our event audits measures either.
- All of **sub-25 through sub-36** remain reserved and uninspected for this exploratory internal validation workflow.
- A valid next study should use the independent author's trigger mapping, correct response-label alignment, raw EEG waveform acquisition, nonacausal prestimulus phase extraction, and a strong participant-wise, full-history baseline, while acknowledging the published phase-null result.
- A correlation between EEG timing and seen/unseen *reports* does **not** establish why physical information processing has any phenomenal character.

### Cross-links

- [Multi-task primary Phase 46 QC](PHASE_46_REAL_EEG_EVENT_INTEGRITY.md)
- [Focused no-cue supplement](PHASE_46_REAL_BEHAVIORAL_AUDIT.md)
- [Original frozen supplement protocol](PHASE_46_PREDECLARED_EVENT_AUDIT.md)
- [Source codebook amendment](PHASE_46_AMENDMENT_A_CODEBOOK.md)
- [Broad results JSON](../results/phase46_development_qc_summary.json)
- [No-cue contrast and missingness summary JSON](../results/phase46_nocue_development_summary.json)
- [Raw-marker concordance summary JSON](../results/phase46_marker_concordance_summary.json)

**No new raw EEG or verified consciousness mechanism is claimed.**
