# Phase 40 — UAD real EEG validation: frozen pilot protocol and honest boundaries

**Prepared:** 2026-12-05. **Status:** implemented computational protocol; quality-control inspection of six *real human* event logs; no participant EEG waveform analysis completed. This is **not** an externally registered preregistration, a published manuscript, or proof of consciousness.

## The scientific question

Can a compact, temporal-order-sensitive UAD feature improve the *held-out prediction of reported seeing* of a physically present near-threshold Gabor stimulus beyond (a) an orientation/nuisance baseline, (b) time-collapsed posterior EEG summaries, and (c) a stronger conventional time-resolved EEG model? This is a test of **predictive informativeness of an operational feature**—not a detector, and not a direct test that consciousness is a substance, process, property, or both.

## Real data and prior evidence

- Original authors: Pablo Rodríguez-San Esteban, Jose A. Gonzalez-Lopez, Ana B. Chica, *Scientific Reports* 15, 7888 (2025), DOI [10.1038/s41598-025-92490-y](https://doi.org/10.1038/s41598-025-92490-y).
- EEG: [OpenNeuro ds005273 version 1.0.0](https://openneuro.org/datasets/ds005273/versions/1.0.0), mirrored at [NEMAR on005273](https://nemar.org/dataset/on005273). 33 participants, 63 channels in the BIDS metadata, 1000-Hz sampling. NEMAR dataset license CC0. No EEG samples from this release are in this package.
- [Original researchers' analysis scripts](https://github.com/rodriguez-p/EEGConsciouslySeenUnseen); their **run_preprocessing.py** specifies that the stimulus-onset marker is 10, experimental block 71 and localizer 70; condition codes 55=present/seen, 59=present/unseen, 56=absent/unseen, 57=absent/seen; orientation codes 74/75. The BIDS `value` column is not the original trigger number. Always decode the `trial_type` string.
- Separate behavioral and task files were published by the original authors at https://osf.io/rgk8w. **Before interpretation**, verify event/behavior synchronization and contrast/titration information. No inference of subjective experience is warranted from decoding accuracy alone.
- I accessed six participants' real, public event logs and checked trial outcome counts, using the source codes. See `phase40_verified_event_audit.json`. This is **exploratory QA**: it is not EEG decoding, does not comprise a population survey, and the corresponding six participants must not be represented as a blinded confirmation set.

## Locked test split to limit optimism

- Development participants: `sub-10` through `sub-32` inclusive (23 IDs). Six inspected QC participants `10,11,12,15,20,27` fall here.
- Final subject-held-out participants: `sub-33` through `sub-42` inclusive (10 IDs; no event labels or signals from these IDs inspected in this session).
- The code selects regularization using **four-fold GroupKFold only within development participants**. Every fold holds out full participants; the final model is fitted once on all available development trials and evaluated once on held-out participants. Do not change split, features, outcome, or processing in response to final-test performance. If fewer than eight final subjects are usable, call the result a *feasibility pilot*, not the precommitted ten-subject test.

## Outcomes and preprocessing (decisions made before downloading EEG samples)

1. Include only `experimental` trials, original condition **55 or 59**, with a single orientation code (74 or 75). Do not include localizers, absent stimulus trials, event-coded ambiguities, or trials without a recognized response. Log all exclusions.
2. Preselect nine posterior channels, in this exact order: `O1, Oz, O2, PO3, POz, PO4, P3, Pz, P4`. No cherry-picking responsive electrodes. If one is missing, report and withhold confirmatory inference rather than substituting a channel post hoc.
3. Read each recording without preloading all subjects; extract **-200 through +300 milliseconds** around trigger 10; subtract the pre-stimulus (-200 to 0 ms, exclusive) channel mean; and downsample with anti-aliasing from 1000 to 100 Hz. All epoch features use the **+50 to +300 ms** samples only, avoiding most late report-related potentials.
4. Exclude any epoch with posterior EEG peak-to-peak >200 microvolts or available EOG channel peak-to-peak >300 microvolts, across -200..300 ms. These fixed thresholds are a computational preprocessing choice, not a validated clinical standard. Report separate removal fractions by condition/subject. No bad-channel interpolation is performed in this pilot.
5. A stimulus-present `seen` report is coded 1, `unseen` 0. `Seen` is not a guaranteed ground-truth measurement of phenomenal consciousness; response bias, attention, reaction time and orientation discrimination are potential confounds.

## Predictor models and feature definitions

All predictors receive the exact same **+50..+300 ms** neural recordings and the identical **orientation** covariate. The four evaluated models are:

- `behavior`: orientation only, an intentionally weak behavioral nuisance baseline.
- `state`: orientation + per-channel mean and standard deviation over the interval. This is a **time-collapsed signal baseline**, not a complete instantaneous microphysical state.
- `uad`: everything in `state`, plus three per-channel fixed temporal terms on standardized and clipped values \(z_t\):
  \[D_1=\overline{z_t z_{t+1}(z_t-z_{t+1})}, \quad D_2=\overline{(z_{t+1}-z_t)^3}, \quad D_3=\overline{z_t z_{t+1}}.\]
  The first two flip sign when the interval is reversed; the third is a direction-agnostic lag control. These are established statistical constructions in a UAD **packaging**, not a new mathematical law.
- `time_resolved`: orientation + `state` + every time-sampled channel voltage in the same interval. This is a strong **conventional linear time-resolved comparator**; still not a complete nonlinear/all-physics model.

`StandardScaler` and L2-regularized logistic regression are fitted to training subjects only. Candidate penalties `C={0.003,0.03,0.3,3}` are selected by average validation-participant log loss on four grouped development folds. No test-participant statistics enter fitting or selection.

## Evaluation and decision rules

**Primary metric:** mean of individual held-out participants' binary log loss, with a paired participant-cluster bootstrap of 5,000 replicates giving a descriptive 95% interval for `state minus uad` and `time_resolved minus uad`.

**Interpretation rule:** UAD passes this **dataset-specific, predictive** challenge only if both improvement contrasts are strictly positive and both descriptive bootstrap lower bounds exceed zero, without alarming failures in quality checks. A positive result would motivate replication and richer nuisance controls; it cannot prove a distinct physical consciousness process, new mathematics, or causal necessity. A nonpositive or unstable improvement **fails or weakens this candidate predictor** on this dataset, not consciousness science as a whole.

**Additional diagnostics (not substituted for the primary test):** score the original trained UAD model on time-reversed and within-trial time-shuffled held-out data without retraining. These interventions manipulate a representation, **not a living brain**. They help detect reliance on order; they do not establish neural causation. No need to demand that reversal always lowers accuracy: a model may use direction-agnostic parts and a time reversal is not a biological state manipulation.

**Disqualifying/limiting evidence:** substantial differential artifact rejection, unaccounted contrast changes, insufficient subject-heldout data, unclear condition labeling, unstable estimates, or a comparable conventional model explaining the same predictions. Corrected analysis changes must be documented and later evaluated on a *new* validation set.

## Important identifiability limit

EEG is not an independent molecular measurement. The label is a report, not first-person experience itself. Neither high accuracy nor a significant temporal feature establishes whether consciousness is a property, a process, a relation, or a separate entity. The model does not measure wave-particle duality or quantum effects. The physical constituents of an experience remain underdetermined by these available measurements.

## What has been verified here

- Retrieved public event files for six participants and recovered the original four behavioral event categories. All six are a **QA/development set**. The explicit count table and original repository blob hashes appear in `phase40_verified_event_audit.json`.
- Noted that `sub-12` has 105 experimental trials without one of the four accepted outcome codes. `sub-27` has 607 experimental markers rather than the common nominal 600 and only 240 localizer markers. Neither fact has been explained by participant physiology; these are *data-audit flags*.
- A synthetic BrainVision recording integration test confirmed that the local extractor can find markers, read the specified channels and produce the expected `(trials, 9, 51)` arrays.
- On explicitly synthetic random-label data, UAD did not show reliable improvement; all tested intervals included zero. These are **software controls only**.

## Reproduction paths

`python phase40_events.py --self-test` and `python phase40_selftests.py` require local libraries. Then, with locally downloaded BIDS files:

```bash
python phase40_events.py --bids-root ./on005273 --output-dir ./qc
python phase40_extract_eeg.py --bids-root ./on005273 --out ./epochs_present.npz
python phase40_compare.py --npz ./epochs_present.npz --out ./results_human_eeg.json
```

Do not publish a result from the third command until the original author codebook/behavioral alignment has been checked independently, the full selection/exclusion log is reviewed, and missing subject data are disclosed. The first two programs are preparatory software, not externally validated instruments.

## Research integrity

This plan was drafted after looking at labels in six development participants and before obtaining participant-level EEG samples. It must be called a **frozen local analysis plan**, *not* a prospectively registered or independently peer-reviewed study. Any unblinded changes after examining final-test EEG measurements must be described as exploratory and independently replicated.