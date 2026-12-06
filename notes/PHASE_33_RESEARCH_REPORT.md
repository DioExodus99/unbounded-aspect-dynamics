# UAD Phase 33 — Temporal Directionality Audit

**Date:** December 5, 2026  
**Status:** Successful analytical and synthetic-model audit; **no actual human EEG, MEG, or molecular time series analyzed.**  
**Research target:** Does directional temporal organization convey information excluded by time-reversal-invariant measurements?

## Executive conclusion

The Phase 32 analysis has a particular blind spot: sample mean, mean-square amplitude, endpoint change for matched endpoints, and lag-one autocovariance can be identical for a sequence and its reversal. Consequently, a model using those summaries cannot distinguish two constructed histories that differ only in arrow of time.

We built a time-antisymmetric statistic that resolves this blind spot. In a direction-labeled **synthetic** positive control, a participant-grouped classifier using the statistic achieved 100% held-out accuracy; state and symmetric-lag classifiers remained around 48–50%. The gain vanished under a time-shuffling control and did not generalize to a **synthetic null** fixture with labels independent of signals. This is a software and mathematical falsification result, not a biological result or a validated measure of conscious experience.

## 1. Analytical counterexample

Consider the cyclic signals repeated ten times, ending at zero:

- Forward: `0, 1, 2, 0, 1, 2, 0, …, 0`.
- Reverse: `0, 2, 1, 0, 2, 1, 0, …, 0`.

They are reversals of each other. Their empirical value distribution, all raw instantaneous moments, beginning and endpoint, and first-order autocovariance coincide. The statistics used as Phase 32's state, symmetric-lag summaries cannot distinguish them.

Define the new *candidate feature*:

\[
D(x)=\frac{1}{T-1}\sum_{t=1}^{T-1}\left(x_t^2x_{t+1}-x_tx_{t+1}^2\right).
\]

Reversing the sequence changes each directed pair `(a,b)` to `(b,a)`, swapping the sign of the antisymmetric expression. Hence `D(reverse(x)) = -D(x)`. On the example, `D(forward)=-2/3`, and `D(reverse)=+2/3`.

**This is not a universal arrow-of-time detector.** It can be zero for nonreversible processes, depends on representation and scaling, and is not a thermodynamic entropy-production measure. In multiple channels, causal orientation would require physically grounded interventions and control for common causes.

## 2. Reproducible positive and negative controls

Python implementation: `phase33_audit.py`. Data fixtures contain 12 **artificial groups**, 40 synthetic examples per group (480 trials each), 31 time points, and one channel. Classifications use six folds of `GroupKFold` with disjoint groups, scaling fitted on training folds only, and logistic regression with the same dimensionality for state, symmetric-lag, and directional representations. The direction fixture uses two opposite cycles plus Gaussian observation noise (standard deviation 0.10). The null fixture uses independent Gaussian signals and balanced random labels.

### Positive control: deliberately encoded temporal direction

| Predictor | Held-out accuracy | Held-out log loss |
|---|---:|---:|
| Present-state summaries | 48.125% | 0.698389 |
| Symmetric lag | 50.417% | 0.695017 |
| Direction-sensitive | 100.000% | 0.069916 |
| Direction-sensitive after interior time shuffle | 48.125% | 0.695908 |

The direction-sensitive model's log-loss gain over state is `0.628473`. Cluster-bootstrap 95% interval over the **synthetic** group structure: `[0.623407, 0.633801]`. Neither the interval nor high accuracy is an inference about human populations.

### Negative control: signal unrelated to labels

| Predictor | Held-out accuracy | Held-out log loss |
|---|---:|---:|
| Present-state summaries | 48.333% | 0.700136 |
| Symmetric lag | 48.125% | 0.700305 |
| Direction-sensitive | 46.250% | 0.698457 |
| Direction-sensitive after interior time shuffle | 49.583% | 0.695920 |

Directional-versus-state log-loss gain on the null: `0.001679`, synthetic cluster-bootstrap interval `[-0.002967, 0.007162]`; the interval spans zero. This does not demonstrate universal false-positive control; it is one predeclared null fixture.

## 3. Implications for our process-versus-thing hypothesis

**Mathematically demonstrated:** A temporal description that is insensitive to reversal can miss predictive patterns whose information resides in event order. Adding a fixed antisymmetric feature can distinguish a specified class of such patterns. This does not make all temporal phenomena reducible to the statistic; conventional full-state mathematics can represent all of it.

**Not established:** There is no evidence here that brains use this particular statistic, that time asymmetry tracks conscious perception, or that consciousness is a process rather than a property. A sufficiently complete present state may store history-dependent information. Predictive directionality is not causal intervention, nor does it prove an experiencer.

## 4. Requirements for a credible human EEG test

1. Obtain a real participant-level dataset with EEG time series and separately recorded trial-by-trial *seen/unseen* reports, physical stimulus variables, attention, response demands, and memory where possible.
2. Freeze channel selection, signal filtering, artifact exclusion, pre-stimulus baseline, and time windows **before** examining labels. A full report must include all exclusion counts and dimensional choices.
3. Compare baseline measures, autocovariance, and the directional feature over matched inputs and folds. Fit all transformations on training participants only. Keep a fixed-dimensional baseline and a more flexible full-state benchmark, to avoid unfairly comparing with an intentionally weak state model.
4. Pre-register individual-subject and cross-subject validation. Avoid temporally adjacent trials from the same session leaking across train/test partitions. For independent inference, compute participant-level differences with honest uncertainty and multiplicity control.
5. Compare time-reversal and time-shuffle controls *without conflating the two*: reversal is deterministic and preserves endpoint-invariant quantities; random shuffling destroys many kinds of temporal structure.
6. Control for report performance, motor artifact, attention, stimulus intensity and sensory decoding. A report-prediction gain does not equate to phenomenal awareness.
7. Do not equate EEG lag/cross-lag with causal connectivity; causal claims need appropriate experimental manipulation or explicitly warranted identification assumptions.
8. EEG alone does not measure molecular regulation or neuronal metabolic energy. The molecular-neural portion of UAD must remain a separately labeled untested proposal until data with appropriate physiology or interventions are available.

## 5. Data sources verified, not ingested

- **NEMAR on005273 / OpenNeuro ds005273**: 33-participant EEG dataset *Neural representation of consciously seen and unseen information* (NEMAR release June 26, 2026), CC0. Dataset page: https://nemar.org/dataset/on005273 . The download is large (~44.4 GB) and its page reports a Zarr fidelity issue. No signals were accessed here.
- **COGITATE**, *Adversarial testing of global neuronal workspace and integrated information theories of consciousness*, *Nature* (April 30, 2025), 256 participants across MEG-EEG, fMRI and intracranial recordings, with openly released bundles and analysis code. Dataset release https://www.arc-cogitate.com/data-release and source https://www.nature.com/articles/s41586-025-08888-1 . 2026 descriptions separately document a 100-participant MEG-EEG subset. No raw COGITATE recordings were accessed here.

The execution environment cannot directly access the NEMAR raw data host; web descriptions were available, but direct network download failed. No real participant results are reported.

## 6. How to reproduce and apply

Install `numpy` and `scikit-learn`, then run:

```bash
python phase33_audit.py --out phase33_results.json
```

With **independently verified** preprocessed epochs and labels in NPZ format:

```bash
python phase33_audit.py --npz your_data.npz --out phase33_external.json
```

The NPZ must contain `epochs` shaped `(trials, channels, timepoints)`, binary `labels` shaped `(trials,)`, and `subjects` shaped `(trials,)`, with at least six unique groups. This generic reader does **not** validate preprocessing, time alignment, label semantics or ethics, and its external results are explicitly labeled as manifest-unverified. It must not be treated as a complete dataset-specific clinical or research pipeline without those additions.

## 7. Research boundary

We have now *falsified an overly broad claim from our own earlier work*: the Phase 32 temporal covariance summary was not a general test of temporal ordering. The repair succeeds for a mathematically specified counterexample, including noisy out-of-group tests and a negative control. The next boundary is empirical: test on actual recordings while acknowledging that neither a larger score nor an apparently complex time-series signature is, by itself, a discovery of subjective consciousness.