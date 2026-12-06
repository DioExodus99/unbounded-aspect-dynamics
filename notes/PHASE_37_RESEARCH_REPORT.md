# Phase 37 — Process, property, generation, constitution, manifestation

**Date:** 2026-12-05  
**Status:** Exact causal-model audit, scientific literature review, and falsifiable protocol. **No human participant data reanalyzed. No consciousness detected or demonstrated.**

## Question
Can consciousness be both a process and a property? Can the claims that a process *generates*, *constitutes*, or *manifests* experience be experimentally distinguished?

## Definitions (not scientific discoveries)

- **Physical process**: observed or specified trajectory of physical states and interactions over an interval, P[t-τ,t].
- **Candidate property**: Φ(P), a mathematically defined observable or inferred feature of the process. Merely naming Φ 'consciousness' provides no evidence.
- **Experiential claim**: χ?, whether/how there is subjective experience, kept explicitly unresolved.
- **Proposed unified representation**: Xi^V = <P, Φ(P), K, R, χ?>, where K is grounded causal evidence, R is behavioral or first-person evidence, and V records verification status.

**Important logical point:** A property of a process is not a separate, contradictory alternative to the process. The same process may instantiate many properties. Conversely, the mathematical property Φ is not thereby equivalent to experience.

## Experiment 1 — Definitional equivalence

Given an observed bit P, define Φ(P)=P. An investigator may call this 'property labels process' or 'the process constitutes the property'. All observable trajectories are identical. This is an exact notational equivalence, not support for either metaphysical account. If generated/constituted/manifested models retain identical state equations, interventions and report likelihoods, they cannot be selected by the data alone. For any dataset D with positive likelihood, the Bayes factor equals 1 under equal predictions.

## Experiment 2 — When mechanisms really differ, intervene

Two exact binary causal models:

- **A, direct link**: R is fair; Y copies R with error probability 0.18.
- **B, latent cause**: H is fair; R and Y are independent noisy (10%-error) observations of H. R does not cause Y.

Both have observational distribution P(00)=P(11)=0.41, P(01)=P(10)=0.09. These are identical distributions, *not* just matching averages. Exact arithmetic verifies the equality, including all passive three-trial sequences.

Under a physical intervention on the R register, A predicts P(Y=1|do(R=0))=.18 and P(Y=1|do(R=1))=.82; B predicts .50 in both cases. The causal contrasts are .64 and 0 respectively.

**Limitation:** This does not establish a causal effect of subjective consciousness. In a human, forcing an actual physical register is not equivalent to manipulating phenomenal experience or asking someone to answer differently.

## Testing a real consciousness hypothesis

Each theory needs **predeclared, non-identical empirical predictions**. For example:

| Theory type | Operational prediction it would need to make | Key challenge |
|---|---|---|
| State property | Specified adequately measured present brain state predicts validated experience proxies as well as time history | A complete state might include information about prior history |
| History-dependent process | Temporal activity or interaction history adds out-of-participant predictive information beyond strong present-state and full-state baselines | Could reflect omitted current state, drugs, attention, recall or reporting |
| Relational constitution | Selectively disrupting a specified physical interaction changes an experience proxy even when specified activity and performance controls are matched | Intervention specificity and independent experience proxy |
| Separate generated entity | Proposed additional entity has a distinct observable coupling or causal signature | Without distinct predicted observations, the claim is unidentifiable |
| Fundamental/manifestation account | Specifies a different lawful pattern of observable effects or a novel measurable entity | If no differing prediction, physical measurements cannot select it |

### Prespecified empirical plan

1. **Dataset**: COGITATE (2025, n=256 with fMRI, MEG and intracranial EEG) for reported visual content, or an independently available wakefulness/anesthesia dataset for levels of consciousness. Registration/data access may be needed. Avoid claiming real tests were executed without accessing recordings.
2. **Freeze outcome**: report-based perceptual content and independent behavioral discrimination; distinguish these from phenomenal experience itself. Include objective discrimination, confidence, response demands and relevant drug condition.
3. **Matched information**: fit a robust full-state/time-history baseline (not merely a weak one-sample model), and an extended UAD feature model with identical permitted source data and comparable complexity. Use held-out subjects, not trial-only random splits.
4. **Surrogate controls**: time reversal, trial-order permutation, phase randomization or time-series surrogates preserving specified spectra, drift detection and nuisance regressors. Interpret unidirectional statistics carefully.
5. **Causal test**: pursue only suitable, ethics-approved, physical interventions with appropriate sham and negative controls, and verify which physical component changed. Observational connectivity is not causation.
6. **Evaluation**: preregister log-loss improvement, uncertainty intervals, group-held-out generalization, multiple-comparison handling and explicit negative outcomes.
7. **Falsification**: reject the proposed advantage when UAD features add nothing after fair baselines and confound controls; reject any universal consciousness indicator when it occurs equivalently in demonstrably nonconscious processes or fails validated conscious conditions.

## Independent scientific anchor points

- COGITATE Consortium, *Nature* (30 April 2025), https://doi.org/10.1038/s41586-025-08888-1. Adversarial testing in 256 human participants supported and challenged different predictions of GNWT and IIT. Data access is described in the original article.
- Varley et al., *Communications Biology* (2024), https://doi.org/10.1038/s42003-024-06613-8. Across a small anesthesia sample, resting-state EEG dynamics and perturbational complexity differed between conditions; the authors interpreted their findings in terms of criticality. Drug type and conscious report are confounded in this design.
- Emergent multiscale organisation of neural dynamics fragments in anaesthesia (2026), https://pmc.ncbi.nlm.nih.gov/articles/PMC13588318/. Studies dynamical independence under propofol, xenon and ketamine. Observed associations do not settle whether experience is a substance, process or property.
- Thermodynamics of consciousness: non-equilibrium brain dynamics track conscious states (2026), https://pmc.ncbi.nlm.nih.gov/articles/PMC13506674/. Reports changes in dynamics; authors note drug condition and inferred conscious state are not independent.

## Bottom line

**Demonstrated:** Exact observationally equivalent models can differ causally, and interventions can distinguish specified physical implementations. A process may carry a mathematically definable property without introducing a separate entity.

**Not demonstrated:** That consciousness is a process, a property, both, everywhere, nowhere, a new physical quantity, or caused by the tested binary registers. A genuinely new empirical bridge to experience remains necessary.

## Reproducibility

`python phase37_audit.py` uses Python's standard library and exact rational arithmetic and writes `phase37_results.json`. The numerical examples are not biological measurements. The exact proof of observational equivalence is included in the source; finite enumerations are implementation checks, not proof of consciousness.