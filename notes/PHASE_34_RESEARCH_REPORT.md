# UAD Phase 34 — Adversarial stress test of temporal-direction statistics
**Date:** 2026-12-05  
**Scope:** independent re-test of the earlier Phase 33 executable. No human, animal, EEG, molecular, or conscious-experience measurements were used.

## Executive result
The Phase 33 antisymmetric moment D(x) rigorously changes sign on time reversal, and usefully classifies its specially constructed forward/reverse three-level cycles. It is NOT a universal detector of temporal direction, neural causality, entropy production, or consciousness. It vanishes on every binary signal, changes with choice of origin and scale, can respond to a deterministic trend, and loses its predictive advantage at high noise. Separate experiments show misleading predictive gains from label-correlated recording trends and splitting trials rather than participants. These failures narrow our interpretation; they do not invalidate the exact Phase 33 example.

## Original measure
D(x)=mean_t [x_t² x_(t+1) - x_t x_(t+1)²]. Reversing time changes its sign up to floating-point rounding. Doubling signal amplitude multiplies D by 8. Adding a constant in general changes D, so the statistic depends on signal centering and units. All x_t in {0,1} imply D(x)=0 term-by-term. The example x=[-.7,2.4,.1,3.7,-1.3,.6] has D=-3.628, D(x+5)=-9.998, D(2x)=-29.024.

## Synthetic noise stress test
Four independent random seeds per condition, 8 artificial groups x 24 trials, using held-out group folds, a 25-sample (8-cycle) forward/reverse class label and additive independent Gaussian noise. Models fit a standardized logistic regression on phase-33 summary variables.

| Noise sigma | Mean state accuracy | Mean directional accuracy |
|---:|---:|---:|
| 0 | 50.00% | 100.00% |
| 0.1 | 47.27% | 100.00% |
| 0.5 | 47.14% | 99.87% |
| 1 | 46.09% | 75.91% |
| 2 | 46.22% | 48.96% |
| 4 | 47.27% | 45.05% |

These figures are an intentionally favorable software benchmark, not biological detection accuracy. Four seeds do not characterize every failure distribution.

## New counterexamples and alternative

1. **Binary blind spot.** Every binary series gives D=0 regardless of order. For the *specific* binary string `000001000111101010010100101110`, the normalized count difference of 001 versus its reverse 100 is +0.0357143, and -0.0357143 for the reversed string. The original D is zero for both. Thus alternative motif features can recover some cases D misses; no fixed short motif is universal. Boundary and nonstationarity effects still matter.
2. **Deterministic drift.** For a sampled increasing ramp from 0 to 2, D=-0.091845; its reversal yields +0.091845. The signal need not represent a self-maintaining physical loop or thermodynamic entropy production.
3. **Label-correlated trend.** A synthetic recording trend tied to the label allows **all** models (including non-directional ones) to reach 100% held-out-group accuracy. Accuracy alone can measure the confound rather than the hypothesized phenomenon.
4. **Participant leakage.** Artificial participants had stable, idiosyncratic waveform fingerprints and participant-assigned random labels. A random-trial split with full waveform features yielded 100% accuracy, while held-out-subject splitting yielded 68.23%. Even the latter nonchance value is a finite-sample artifact and not evidence of biological generalization; a genuine null should be examined by repeated label permutation at the participant level.
5. **Repeat nulls.** Across 16 independent null seeds, directional held-out accuracy averaged 50.62% (maximum 56.25%); none exceeded 60%. The finite number of null simulations is not a calibrated significance threshold.
6. **Causal nonidentifiability.** One model has direct X->Y transmission with 20% bit-flip error. Another model has a fair hidden Z with independent ~11.2702% bit-flip errors to X and Y. They generate the same passive joint distribution (80% agreement) but have different intervention outcomes: P(Y=1|do(X=0/1)) is 0.2/0.8 for the direct model versus 0.5/0.5 for the common-cause model. Temporal prediction does not settle physical causality.

## Immediate audit requirements before any biological interpretation
- Predeclare windows, channel units, reference scheme, filtering, artifact cleaning, detrending, stationarity assumptions, and normalization using **training participants only**.
- Compare linear lag-1 features, cubic D, higher-order motif / ordinal-pattern features, a flexible full-trajectory baseline, and reversed/shuffled/surrogate trials. Balance parameter count or penalize model complexity.
- Match experimental stimuli and response timing; test ocular, muscle, motor/report, medication, and baseline-drift artifacts. No-report trials require justified inference about perceptual experience.
- Split by participant (and, where relevant, acquisition session); repeat subject-level permutations and derive uncertainty from independent participants rather than treating trials as independent people.
- Distinguish state-versus-history predictive gains from mechanistic effects. Claim physical causality only with validated interventions or credible causal identification assumptions.
- If the dataset is EEG-only, mark molecular and metabolic variables as **unmeasured**. No numerical consciousness score may be inferred from these tests.

## Empirical literature grounding (not reanalyzed)
- Maschke et al., *Communications Biology* (2024): https://doi.org/10.1038/s42003-024-06613-8; dynamic EEG features studied across propofol, xenon, ketamine and PCI. Unresponsiveness was not equivalent to absence of reported experience.
- Wang and Zhou, *NeuroImage* (2026): https://doi.org/10.1016/j.neuroimage.2026.121781; EEG microstate temporal motifs were examined during anesthesia and sleep.
- Newman et al., *British Journal of Anaesthesia* (2026): https://doi.org/10.1016/j.bja.2026.03.082; propofol state transitions were evaluated with complexity–entropy trajectories. These publications do not validate our D statistic as a consciousness marker.

## Reproduction
From this folder with NumPy and scikit-learn installed: `OPENBLAS_NUM_THREADS=1 python phase34_stress.py`. The script imports the supplied Phase 33 script from `../Phase33/phase33_audit.py` and writes `phase34_results.json`. To run standalone, keep the Phase 33 folder adjacent. `phase34_results.json` contains full run-level noise and null comparisons, not only rounded averages. The ZIP includes both source scripts and this research report.

## Final finding
Our strongest verified conclusion is **methodological**: the Phase 33 cubic time-antisymmetry is useful on carefully chosen sequences but fragile to encoding, noise and confounding. A phenomenon relevant to conscious experience must first show reproducible performance on authentic participant recordings under these adversarial controls, and then face independent causal tests. Neither a positive nor a negative synthetic result is a finding about subjective consciousness itself.