# Phase 49 — Did event timing exclusions change the EEG result?

In 24 no-cue development recordings, the timing check added **28 trials**. The fixed 10 Hz phase-by-target interaction still gave slightly worse predictions on average. This checks one specific source of selection in Phase 48. Most excluded event rows remain unresolved.

## Timing and selection

We used the [plan committed before the run](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/3f1ad0ffd6e2db1216c437c8b540e2d34cb75a5f/notes/PHASE_49_TIMING_PLAN.md). First we re-extracted the strict trial features from the raw EEG. All 24 feature lists and QC records matched the Phase 48 inputs exactly. For each rejected event row, the alternative rule searched within one sample of the rounded onset for a unique raw transition into the recorded event code. An accepted alternative had to preserve event order and the one-to-one mapping to raw trigger edges. This used timing and trigger codes only. Existing response labels, artifacts, predictors, cross-validation folds and the untouched final holdout followed [Phase 48](PHASE_48_DEVELOPMENT_ALPHA.md).

| Quantity | Original strict rule | With onset-based check |
|---|---:|---:|
| Matched event rows out of 30,126 | 27,177 | 27,239 |
| Eligible target-present trials | 5,859 | 5,884 |
| Eligible catch trials | 665 | 668 |
| Hits / false alarms | 2,787 / 45 | 2,797 / 45 |

All original eligible trials were retained. Of the 2,949 originally unmatched rows, 62 had a unique eligible raw edge and 2,887 had no matching edge in the window. The unresolved count ranged from zero in sub-01 to 405 in sub-02. No candidate was rejected for ambiguity or ordering conflict. A trial requires several verified events, which is why adding 62 event rows yielded 28 eligible trials.

## Predictions

Gains are measured in nats per trial, averaged equally across participants. Positive values indicate better predictions for the additional model terms on the participant left out of fitting. Each gain compares models on the same trial set; absolute scores across the two differently selected trial sets have a different interpretation.

| Added terms | Strict gain | Revised gain | Revised descriptive 95% interval |
|---|---:|---:|---:|
| Shared phase over task and power baseline | −0.000286 | −0.000294 | [−0.000559, −0.000038] |
| Phase-by-target interaction over shared phase | −0.000183 | −0.000160 | [−0.000457, +0.000126] |
| All phase terms over task and power baseline | −0.000469 | −0.000455 | [−0.000931, +0.000014] |

For the planned sensitivity comparison, the paired change in predictive gain was **+0.000023** (descriptive participant bootstrap 95% interval **[−0.000014, +0.000081]**). Ten of 24 participants improved under the interaction model with either timing rule. These overlapping development samples and shared training folds limit the interpretation of the intervals. The check recovered only 2.1% of the rejected rows. It cannot resolve the effect of the remaining exclusions, missing report labels, rare false alarms, or alternative phase estimators.

## Reproduction

Use the same [OpenNeuro source dataset](https://doi.org/10.18112/openneuro.ds006171.v1.0.0), software environment and development directory as Phase 48. The script checks strict features, QC and file digests against the original feature files before computing the alternative features. The [aggregate output](../results/phase49_timing_sensitivity.json) includes input digests, event counts and subject-level changes. The matcher was also checked on fixtures for unique, ambiguous, duplicated and out-of-order edges.

```bash
mkdir -p development/revised49
for sid in $(seq -w 1 24); do
  OPENBLAS_NUM_THREADS=1 python reproducibility/phase49_timing_sensitivity.py extract \
    "$sid" "development/$sid" "development/features/$sid.json" "development/revised49/$sid.json" || exit 1
done
OPENBLAS_NUM_THREADS=1 python reproducibility/phase49_timing_sensitivity.py analyze development/features development/revised49
```
