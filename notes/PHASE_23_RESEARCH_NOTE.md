# UAD Phase 23 — Molecular Processes, State Observability, and Consciousness Ontology

**Date:** 2026-12-05  
**Status:** Mathematical demonstrations completed; consciousness claims unvalidated.  
**Central question:** Might consciousness be better investigated as a process, relationship, or temporally extended event than as a single instantaneous property?

## Key epistemic distinction

The mathematical examples below demonstrate differences between (i) incomplete instantaneous observations and molecularly resolved dynamics, and (ii) matched passive outputs and physically different reaction mechanisms. **Neither example establishes that consciousness is a process, that it is molecular, or that it has been detected.** A full state-space model can express these phenomena in conventional mathematics; the proposed UAD notation is a structured shorthand for multiple validated aspects.

## Experiment 1 — Same observed snapshot, different molecular histories

Mass-action degradation reactions:

    X -> sink   rate 0.2
    Z -> sink   rate 0.8

Define state c(t)=(x(t),z(t)) and observable y(t)=x(t)+z(t). Initial states A=(1,0), B=(0,1) both produce y(0)=1, but

    y_A(t)=exp(-0.2t),   y_B(t)=exp(-0.8t).

At t=1: y_A=0.8187307530779818 and y_B=0.44932896411722156. The integrated molecule-loss flux from t=0 to 1 is 0.18126924692201818 versus 0.5506710358827784.

The observability matrix of the continuous-time linear system is

    O = [[1,1],[-0.2,-0.8]];  det(O)=-0.6 != 0.

Consequently ideal, noiseless measurements of y and its derivative determine both component concentrations. With only y(0), they do not. A selective blockade of X decay produces a one-time-unit response change of +0.181269 in preparation A and zero in preparation B.

For equal prior probabilities of A and B, and Gaussian future measurement noise with standard deviation 0.05, the optimal predictor observing only y(0)=1 has expected future squared error 0.0366144204, compared with 0.0025 when the initial molecular species are known. This difference is information-access advantage, **not an advantage unique to a new mathematical notation**.

## Experiment 2 — The same complete ordinary output trajectory, different chemistry

**Network A** contains only:

    X -> sink  (0.5)
    Z -> sink  (0.5)

**Network B** contains the same degradation plus

    X -> Z  (0.3)
    Z -> X  (0.3)

Starting from (x,z)=(1,0), both networks satisfy

    y(t)=x(t)+z(t)=exp(-0.5t)  for all t >= 0.

But internal states differ. At t=1: Network A gives (x,z)=(0.606530660,0). Network B gives (0.469700872,0.136829788).

Now selectively block degradation of X while leaving other reactions intact. At t=2:

    y_A(2 | block)=1.000000000,
    y_B(2 | block)=0.844200043.

Thus the pre-specified, physically targeted intervention reveals a difference of 0.155799957 concentration units. The toy intervention assumes perfect specificity; actual interventions require off-target controls.

### Coordinate-invariance stress test

Define y=x+z, d=x-z. The coupled reaction network B satisfies

    dy/dt = -0.5 y,
    dd/dt = -1.1 d.

It is *diagonal* in these mathematically transformed coordinates, despite molecular interconversion between physically distinct species. Therefore, **an apparent cross-term in an arbitrarily chosen equation is not a reliable measure of physical causal integration**. The reaction graph and the intervention targets must remain physically grounded, with coordinate transformations propagated correctly.

## Candidate unified multi-aspect symbol

Define a typed structured mathematical object over a time interval:

    Xi_[t,t+tau]^<V> = <M, R, c(s), J(s), E(s), N(s), P(s), R_report(s), chi?>

for s in [t,t+tau], where:

- M: identified molecular species;
- R: verified reaction graph and rates;
- c(s): concentration history;
- J(s): reaction/transport flux history;
- E(s): energy budgets, when measured;
- N(s): neural and network dynamics, when measured;
- P(s): accessible perspective/sensory channels;
- R_report(s): experience reports, when available;
- chi?: the phenomenal-experience question, deliberately **unverified**;
- V: claim-level tags distinguishing observed, inferred, hypothetical, and unresolved quantities.

This object is a single named mathematical object. Its components need not share units or be added as physical quantities. An unbounded extension can be defined as an indexed family of typed aspects. This does **not** create infinite empirical evidence or physical resources.

## Distinguishing candidate ontologies

**State/property proposal:** a specified measured state q(t) is sufficient for a conscious-content proxy R(t).

**Temporal/process proposal:** the trajectory segment q_[t-tau,t], including reaction fluxes and timing, predicts R(t) beyond the specified instantaneous measurements.

**Relational proposal:** the response to controlled changes in coupling between components predicts R(t) beyond those controls.

These are distinguishable *empirical model families when defined with finite measured covariates*. They are not general philosophical proofs: a sufficiently detailed complete instantaneous physical state may encode history, and a process can itself possess properties.

## Proposed empirical validation ladder (not performed)

1. Verify species-level reaction graphs and time courses with selective biochemical probes and off-target controls.
2. Measure molecular/physiological state alongside neurophysiology and independently assessed conscious-content proxies across matched stimuli.
3. Preregister baseline snapshot-only models, molecular process-history models, and physically anchored intervention models. Use held-out people and experiments, calibration, and appropriate uncertainty estimates.
4. Control for sensory strength, task performance, attention, memory, reporting bias, sleep/arousal, and intervention specificity.
5. Reject the extra molecular-history hypothesis if it adds no reliable out-of-sample prediction; do not assert subjective experience on the basis of chemical dynamics alone.
6. Test transfer across sleep/wake/anesthesia conditions and, with appropriate caution, different species or AI architectures.

## Computational audit

Run `python phase23.py`. The current executable test passed 368 checks (including continuous-time solutions compared with matrix exponentials over 51 sampled time points and checks of coordinate equivalence). The equal-output result for experiment 2 is also proved algebraically from `dy/dt=-0.5y` for both networks; therefore it is not restricted to the 51 numerical time points.

Supporting CSV files: `results.csv`, `hidden_history.csv`, `matched_output.csv`.

## Relevant published background

- 2026 process-ontology discussion: https://academic.oup.com/nc/article/2026/1/niaf034/8675109
- 2026 brain–body synchrony review: https://academic.oup.com/nc/article/2026/1/niag028/8719600
- 2015 bacterial receptor adaptation: https://journals.asm.org/doi/10.1128/jb.02171-14
- 2024 dynamic integration/segregation across sleep and anesthesia: https://www.nature.com/articles/s41467-024-53299-x
- 2025 preregistered theory discrimination study in humans: https://www.nature.com/articles/s41586-025-08888-1

**Conclusion:** Molecularly grounded reaction-network models reveal internal histories and mechanisms hidden by incomplete measurements. Consciousness might be a property, process, relation, or something else, but this mathematical finding does not decide its ontology. It improves the specificity of hypotheses and experimental design.