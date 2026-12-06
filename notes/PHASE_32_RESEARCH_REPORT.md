# Phase 32 — From simulated causal structure to an adversarial real-data test

**Date:** December 5, 2026  
**Research status:** Reproducible analysis pipeline and synthetic negative-control execution complete. **No human participant-level dataset has been downloaded, processed, or reanalyzed in this phase.**

## Research question
Does the temporal organization of measured neural activity add replicable out-of-participant information about a specified proxy of conscious perception beyond a competent state-based model, while withstanding confound and sham controls? This is a *more limited* empirical question than whether consciousness is a process rather than a property, or whether a molecular-neural mechanism creates experience.

## Published empirical anchors (not our measurements)
1. Cogitate Consortium, *Nature*, 2025, DOI: 10.1038/s41586-025-08888-1. A preregistered comparison of Global Neuronal Workspace and Integrated Information Theory on 256 participants using fMRI, M-EEG, and iEEG. Content information was reported in sensory, temporal, and inferior-frontal regions; multiple theory predictions were challenged. The paper does not supply a fully validated experience detector.
2. ARC-COGITATE: https://www.arc-cogitate.com/data-release . CC BY 4.0 data; account registration is required by the available routes (XNAT or download bundles). The datasets and licensed task/analysis code exist, but are not locally present.
3. Rodríguez-San Esteban, Chica & González-López, *Neural representation of consciously seen and unseen information* (2026), DOI: 10.82901/nemar.on005273, https://nemar.org/dataset/on005273 . 33 participants, EEG, ~44.4 GB, CC0. The dataset provides a second candidate source, but no numerical result from it has been calculated here.

## Frozen primary comparison
One row is a time-locked trial with predeclared channel set and sampling range. Input must be trials × channels × time; each trial has a binary independently scored perception-related outcome and participant ID. The basic evaluator consumes a preprocessed NPZ, *not* unprocessed raw data.

- **State baseline A:** channelwise mean, mean-square amplitude, and last-minus-first. Stronger alternatives (e.g., multivariate spatial baseline, PSD, trial metadata) must be included in final scientific validation.
- **Temporal B:** same-sized channelwise mean and mean-square plus adjacent lag-1 covariance. It uses the same feature count as A, but **is not nested** in A; a positive comparison is model-specific.
- **Cross-lag C:** B plus two aggregate summaries of cross-channel lag-1 covariance. These are *observational*, not experimentally identified causes. Additional features require complexity-matched controls.
- **Shuffled temporal:** scramble time within each trial, preserving each channel's marginal distribution and disrupting its ordering. Because endpoint features also change, interpret this only as a temporal-disruption control, not a perfect matched control for every statistic.

Fit a fixed-regularization logistic classifier with scaling inside participant-grouped folds. Use held-out log loss as the primary comparative metric, AUC and accuracy as secondary. Inspect fold-level results, class balance, and per-subject errors. Model comparisons should eventually use paired patient-level bootstrap confidence intervals or a preregistered hierarchical model. No random trial-level splitting across participants; no reporting results from shuffled trial labels as discoveries.

## Synthetic negative-control execution
Executed `python phase32_protocol.py --out phase32_synthetic_smoke_test.json` with 480 *synthetic*, random-label trials in 12 artificial participant groups. Results depend on fixed pseudorandom seed 32026, not neuroscience:

| Model | Mean held-out log loss |
|---|---:|
| State A | 0.691228 |
| Temporal B | 0.708673 |
| Cross-lag C | 0.712145 |
| Shuffled temporal | 0.703750 |

Here **temporal B is worse than state A** by 0.017444 nats/trial. Its gain over shuffled temporal is -0.004923 nats/trial. A genuine negative-control test should *not* produce a claim of discovery. The fixture only verifies that the program executes and can report a losing hypothesis; one random draw provides no calibration of false-positive error rates.

## Hard scientific obstacles / falsification gates
1. **No report ≠ unconscious.** Labels must be defined and defended before model fitting. Responses may reflect attention, report biases, memory and task demands rather than only experience.
2. **Dynamic ≠ conscious.** If timing enhances stimulus decoding but not independent awareness proxies, the result may concern information processing, not experience.
3. **History ≠ process ontology.** A sufficiently complete physical state can already encode relevant history. Outperforming an incomplete snapshot cannot refute all state/property theories.
4. **Observed directed covariance ≠ causality.** A shared latent source can generate lagged dependence. Causal claims require selective interventions or strong identifying assumptions.
5. **No molecule data in ordinary EEG.** The present pipeline cannot test chemical gating directly. For that, independently measured molecular/physiological variables and targeted interventions would be required.
6. **Tensor geometry is not yet tested.** The specific November 24 tensor geometry invariant has not been derived for or evaluated on these neural recordings. A tensor-shaped array alone does not invoke or validate that mathematics.
7. **Generalization:** Participant-independent and, ideally, dataset-independent validation are required. Label permutations, window changes, electrode-set sensitivity and nonstationary artifact controls should be predeclared.

## Concrete result of Phase 32
A code-executed, adversarial protocol now exists which is capable of reporting a negative result, prevents train/test leakage across participant IDs, and distinguishes the observational neural temporal question from molecular causal or phenomenal claims. This is a *methods contribution for our ongoing project*, not yet a new scientific finding.

## Reproduction
Requires Python 3.10+, numpy, scikit-learn.

`python phase32_protocol.py --out phase32_synthetic_smoke_test.json` — executes the synthetic negative-control fixture.

`python phase32_protocol.py --npz prepared_trials.npz --out participant_results.json` — uses supplied data, requiring arrays `epochs`, `labels`, `subjects` and optional `confounds`. Do not run on human data before fixing labels, channel/time preprocessing, filtering, artifact handling and exclusion rules.

## Dataset acquisition / next independent validation
- COGITATE: create dataset access credentials per ARC-COGITATE instructions; retrieve participant recordings or bundles and the official analysis code; convert with the documented pipelines.
- NEMAR on005273: use official NEMAR dataset tools or streamed trial slices according to dataset documentation; verify exact event semantics and define which events qualify as visibility/awareness evidence; predeclare a robust artifact and channel pipeline.
- Freeze contrasts and run them first on held-out participants; perform label permutation, order shuffles, baseline-strengthening and dataset replication *before* any consciousness claim.

**Bottom line:** the temporal-process hypothesis has been made explicitly falsifiable. It has **not** yet won a real-data comparison, and it must not be presented as though it has.