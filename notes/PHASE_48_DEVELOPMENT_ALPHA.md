# Phase 48 — Development EEG alpha-phase analysis

**Scope.** Exploratory secondary analysis of the no-cue task in [OpenNeuro ds006171 v1.0.0](https://doi.org/10.18112/openneuro.ds006171.v1.0.0). No-cue reduces design complexity and uses the task whose raw trigger mapping was checked in the [waveform pilot](PHASE_48_WAVEFORM_FEASIBILITY.md). Development participants are 01–24. The final holdout (25–36) was not downloaded or inspected. The original study reported an alpha-amplitude association and an alpha-phase null result in its own analyses ([Melcón et al. 2024](https://doi.org/10.1111/psyp.14525)). This analysis uses a different fixed phase estimator and includes catch trials in a joint response model.

## Trial timing and EEG features

The BIDS event-index field is decoded as a one-based sample (numeric, including scientific notation, or a single Unicode code point). An event must agree with the raw BioSemi Status edge at that index and with the rounded onset to within one sample. Eligible trials need one verified target or catch trigger, a verified code 128 photodiode trigger no more than 100 ms after that trigger, a single verified subsequent response, and an existing binary report that agrees with that response. The primary analysis does not fill missing labels. Catch rows enter with contrast zero; present rows require a finite contrast.

The script reads eight posterior channels selected by the standard BioSemi128 montage geometry and averages them before computing the spectral features. It excludes trials with peak-to-peak amplitude above 200 μV in any of the eight channels in the extraction window. The fixed window is approximately −800 to −100 ms relative to the verified photodiode edge. The 10 Hz phase is computed from the demeaned channel average using a Hann-weighted complex projection referenced to the last sample of that window. Power is the log of mean squared spectral magnitude across 8–13 Hz integer frequencies in the same window. The electrode selection, frequency, window, and artifact threshold were chosen for this pilot. They are not optimized or independently validated phase-reliability settings.

## Modeling and verification

The dependent variable is the binary report of having seen the target. A ridge-penalized probit model uses target presence, contrast among target-present trials, trial time, and alpha log power, with target-by-time, target-by-power and contrast-by-power terms. A second model adds sine and cosine of phase shared by catch and target-present trials. The third adds phase-by-target interactions.

Under an equal-variance signal-detection interpretation, the phase main effects shift the latent tendency to report seeing a target in both trial types. The phase-by-target interaction changes the latent target–catch separation, the model's sensitivity term. This is a test of predictive utility for the specified sensitivity term. It is not a direct causal intervention, is not a cross-cue attention test, and does not test an additional UAD-specific history model.

Each development subject is scored by a model fitted on the remaining development subjects. Contrast, time and power are scaled using training data only. Log loss is averaged across subjects with equal subject weight. Positive gain means lower loss after adding terms. The intervals resample the fixed paired subject scores 10,000 times. Folds share training subjects, so these intervals are descriptive and do not capture all sources of training or sampling uncertainty. Synthetic checks recovered a shared phase effect and, when inserted, an additional phase-by-target effect. The earlier sub-01 QC output also reproduced byte for byte after the extractor change.

## Results

All 24 development recordings contributed. The strict rules retained **6,524 trials**, including 5,859 target-present trials and 665 catch trials. There were 2,787 hits and 45 false alarms. Across recordings, 27,177 of 30,126 event rows matched the raw trigger stream under the strict sample rule. The retained sample excludes timing failures and trials with missing or unverified outcomes. With few false alarms and this degree of selection, the estimate can be sensitive to the missing-data rules.

| Model change | Mean predictive gain (nats/trial) | Descriptive 95% interval | Participants improved |
|---|---:|---:|---:|
| Shared phase terms over power and task baseline | −0.000286 | [−0.000547, −0.000035] | 11/24 |
| Phase-by-target interaction over shared phase terms | −0.000183 | [−0.000483, +0.000113] | 10/24 |
| All phase terms over power and task baseline | −0.000469 | [−0.000953, +0.000003] | 9/24 |

The model with power and task variables had mean log loss 0.649384. The models adding shared phase and the sensitivity interaction had losses of 0.649670 and 0.649853, respectively. The 10 Hz measure did not improve out-of-participant prediction in this no-cue development analysis. The sensitivity interaction estimate is compatible with small improvement or worsening. These results leave open effects under other phase estimators, attention conditions, or analysis rules. See the [aggregate results and input checksums](../results/phase48_development_alpha.json).

## Reproduce

Use Python 3.12 with NumPy 2.3.5, SciPy 1.17.0 and MNE 1.13.2. Download the no-cue BDF and events TSV for each development ID through OpenNeuro. The pipeline produces local trial features as an intermediate; only aggregate results and recording QC are published.

```bash
mkdir -p development/features
for sid in $(seq -w 1 24); do
  mkdir -p "development/$sid"
  stem="https://s3.amazonaws.com/openneuro.org/ds006171/sub-$sid/eeg/sub-${sid}_task-nocue"
  curl -fLsS "${stem}_eeg.bdf" -o "development/$sid/raw.bdf" || exit 1
  curl -fLsS "${stem}_events.tsv" -o "development/$sid/events.tsv" || exit 1
  OPENBLAS_NUM_THREADS=1 python reproducibility/phase48_development_alpha.py extract \
    "development/$sid/raw.bdf" "development/$sid/events.tsv" "development/features/$sid.json" || exit 1
done
OPENBLAS_NUM_THREADS=1 python reproducibility/phase48_development_alpha.py analyze development/features
```
