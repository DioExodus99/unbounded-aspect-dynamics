# UAD Phase 35 — Refining directional, temporal and causal measurements

**Date:** 2026-12-05  
**Scientific status:** Mathematical refinement and synthetic tests only; no neuroscience recordings analyzed and no consciousness mechanism verified.

## Executive result
The Phase 34 binary motif example was misleadingly interpreted: for **any** finite binary sequence, count(001) minus count(100) is exactly the difference between the 00 indicator at its beginning and end. Its nonzero value is a boundary effect. Cyclic binary triple counts are always balanced under reversal. We derived and exhaustively verified this identity over all 8,184 binary sequences of lengths 3–12.

The repair uses (1) separately anchored and standardized continuous directional features, (2) reversal-antisymmetric **four-symbol** motif counts, (3) the Jensen–Shannon divergence between time-forward and time-reversed block distributions, and (4) a distinct causal-intervention record. They are **separate measurements** and may not be collapsed into a validated consciousness number.

## 1. The exact boundary theorem
For a finite binary sequence `x[1..T]`, let `N(w)` count overlapping occurrences of word `w`, from positions `1..T-|w|+1`. Then

`N(001)-N(100) = 1[(x1,x2)==(0,0)] - 1[(xT-1,xT)==(0,0)]`.

Proof: `001` leaves a pair `00` and `100` enters `00`; every intervening `00` has matched entrance and exit, aside from the initial and terminal pair. For cyclic sequences the indicators cancel. The same reasoning applies to `011` versus `110` via the `11` pair. As a result, cyclic binary triple patterns cannot reveal a time direction, regardless of sample size.

**Important correction:** Phase 34's specific 001-versus-100 advantage on one finite sequence was entirely due to the endpoints; it was not an independent demonstration of sustained time asymmetry.

## 2. Repaired continuous diagnostic
Define a dimensionless, standardized time series `z_t=(x_t-mean(x))/sd(x)`, provided `sd(x)>0`. Our test statistic on a mathematically cyclic sequence is

`D_circ(x)= (1/T) sum_{t=1}^T z_t*z_(t+1)*(z_t-z_(t+1))`, with `z_(T+1)=z_1`.

For any complete series and any `a>0, b`, `D_circ(a*x+b)=D_circ(x)`; time reversal changes its sign. Unlike the original uncentered D, these are robust to affine shift and positive amplitude scaling. Multiplication by a **negative** scale reverses sign, and general nonlinear transforms need not preserve it. It vanishes for every cyclic binary series. Cyclic closure is mathematically justified for an actual cycle; **do not simply join the endpoints of a nonperiodic EEG recording** without a predeclared boundary design. On an imposed linear ramp it still produces a nonzero value due in part to the artificial wrap, highlighting the confounding risk.

Worked continuous example: original -0.5914502278, reversed +0.5914502278; adding 5 or multiplying by 2 preserves the original within numerical precision. The constructed ramp yields -0.4174140912, despite representing no demonstrated conscious mechanism.

## 3. Repaired discrete diagnostic
For all binary length-four words `w` that differ from their reversal `rev(w)`, predeclare an orientation for each reversal pair and define

`V_4(w) = [N_circ(w)-N_circ(rev(w))]/T`.

For actual periodic series these are circular block counts; for generic recordings, estimate stationary block distributions using properly treated boundaries and segment controls. Under time reversal each component flips sign, irrespective of arbitrary label orientation. The full vector avoids cherry-picking a single motif after inspecting the data.

As an unsigned effect size, compare the full four-word distribution `p_4(w)` against its time reversal `p_4^R(w)=p_4(rev(w))` using `J_4=JSD(p_4,p_4^R)` (base-2 logs, units bits). `J_4>=0`; it is zero exactly when those observed distributions agree. Importantly, it is the same for a sequence and its reverse; it indicates asymmetry magnitude but *not* a direction by itself. Finite-sample `J_4` is positive even for iid data, so it needs dataset-specific, preregistered null calibration.

**Exact positive control:** The binary periodic cycle `001011` and its reverse `110100` have opposite nonzero four-gram vectors, and `J_4=2/3` bit for both orientations. The time-reversal properties were checked by executable code. Our old binary triple difference is zero on both cyclic versions.

**Exploratory negative control:** For 1,000 iid fair-bit sequences of length 240, estimated cyclic `J_4` had mean 0.0032742 bit, 95th percentile 0.0138642 bit. These are Monte Carlo results specific to those simulations, not a general threshold or a significance test on biological data.

## 4. Refined unified character (not a consciousness score)

`Xi_[t,t+tau]^<V> = <X_phys, M_mol?, N_neural, H_temporal, D_cont, V_4, J_4, Delta_heldout, K_do?, R_report, chi_unknown>`

- `X_phys`: physically identified components, sampling, units and system boundary.
- `M_mol?`: molecular measurements, explicitly missing in EEG-only data.
- `N_neural`: neural recording / measured processing, separated from physiology.
- `H_temporal`: ordered physical/recording history.
- `D_cont`: standardized directional moment when justified.
- `V_4`: oriented discrete-block asymmetry vector when justified.
- `J_4`: unsigned observed four-block reversal asymmetry.
- `Delta_heldout`: participant-held-out log-score gain of specified temporal model versus a strong state/full-trajectory baseline, with uncertainty.
- `K_do?`: *only* validated physical intervention effects; left unknown for observation-only data.
- `R_report`: operational perceptual report or other explicitly defined proxy; never directly a meter of phenomenal consciousness.
- `chi_unknown`: subjective experience remains unverified.
- `V`: per-component record of origin, assumptions, uncertainty, missingness and confirmation status.

Formally, the question is not whether `J_4>0` but whether preregistered temporal features improve independent prediction of awareness evidence **after controlling for artifacts, task, sensory strength, memory, motor output, reporting and participant identity**, and whether suitable causal interventions distinguish mechanism from confounding. Full trajectories are an essential baseline: the tensor encoding itself cannot contain more information than its inputs.

## 5. Required further adversarial testing
1. Validate on stationary simulated cycles and on nonstationary trend, filtering, and boundary artifacts; run time-reversed, phase-randomized and matched-marginal surrogate controls.
2. Estimate finite-sample null distributions and uncertainty at the independent participant level; predeclare windows and block lengths and control multiplicity.
3. Fit state-only, fixed-history, flexible full-trajectory and order-sensitive models using the same raw inputs, with participant/session-separated validation and complexity control.
4. Predeclare what physiological interventions would change the relevant causal mechanism while sparing reporting and sensory performance; do not infer `K_do` from lagged correlations alone.
5. Treat molecular regulation as **unmeasured** in EEG-only studies. Compare against biological outcomes only after acquiring the raw data and legal/ethical approvals as applicable.

## 6. Reproduction
Run `python phase35_refinement.py` with NumPy. Writes `phase35_results.json`. No random seed ambiguity: iid null simulation seed 35005. All exact 3-gram boundary checks over strings of length 3–12 passed. The 4-gram example and continuous affine/time-reversal identities passed. Code is a mathematical software check, not human neuroscience evidence.

## Conclusion
This revision corrects a genuine logical overinterpretation in Phase 34 and gives UAD a sharper, multi-aspect **measurement architecture**. We have not found a new branch of mathematics, a novel physical law, a tensor-geometric consciousness invariant, or a validated consciousness equation. A higher-order signal is useful only when it survives controls and predicts independent experiences or reports on real data beyond suitable simpler explanations.