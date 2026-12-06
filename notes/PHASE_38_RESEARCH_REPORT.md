# UAD Phase 38 — Time direction, causal organization, and limits of consciousness inference

**Date:** 5 December 2026  
**Status:** Exact analytical results plus executed synthetic Monte Carlo checks. **No human/animal EEG was analyzed and no consciousness mechanism was verified.**

## Central question
Can a measurable property of a physical process distinguish process organization beyond instantaneous state measurements—and could that eventually assist consciousness research?

## Continuity from Phase 37
Phase 37 showed observationally equivalent physical mechanisms can respond differently to interventions, but re-describing an identical process as generating, constituting, or manifesting experience does not produce different empirical predictions. Phase 38 tests one more defined physical characteristic—time direction—without equating it with consciousness.

## 1. Three-state mathematical model

Let X(t) ∈ {0,1,2}. Define the row-stochastic transition matrix

P(p,q) = [[1-p-q,p,q],[q,1-p-q,p],[p,q,1-p-q]],

with p,q ≥0 and p+q≤1. The transition probability is p in the forward cyclic direction 0→1→2→0, q in reverse, and 1-p-q when the state stays the same. In each example the stationary distribution is uniform π=(1/3,1/3,1/3). This is verified directly from the transition matrix.

Conditions: forward (p=0.6,q=0.2), reverse (p=0.2,q=0.6), reversible (p=q=0.4). All have identical stationary state marginals. The trajectories differ in direction and reversibility.

**Directed statistic:** D(X) = [N_forward - N_backward]/T. Under stationarity E[D]=p-q.

**Path irreversibility diagnostic:** For the stationary three-state model, the mean log forward/reverse path-probability ratio per step is

σ = Σᵢⱼ πᵢ Pᵢⱼ log[(πᵢ Pᵢⱼ)/(πⱼ Pⱼᵢ)] = (p-q) log(p/q) nats/step, when p,q>0.

σ is always nonnegative and is zero for p=q. Reversing p and q reverses the expected D but leaves σ unchanged. This is a standard Markov-chain entropy-production construction, not a new consciousness law. It is not automatically actual heat dissipation; a thermodynamic identification would need a justified physical model of transition energetics.

## 2. Executed experiment and outcomes

The attached `phase38_audit.py` runs 40 independently seeded chains of 6,000 transitions per condition. It also reverses each trajectory and independently shuffles a copy of each to test direction sensitivity. It verifies stationary uniformity in rational arithmetic for the forward case.

| Condition | Exact E[D] | Mean simulated D | SD across 40 runs | Mean shuffled D | σ (nats/step) |
|---|---:|---:|---:|---:|---:|
| Forward | +0.400000 | +0.399967 | 0.008819 | -0.001096 | 0.439445 |
| Reverse | -0.400000 | -0.400596 | 0.010404 | -0.004275 | 0.439445 |
| Reversible | 0 | +0.000162 | 0.009058 | -0.001113 | 0 |

All reverse-score sign checks passed exactly. In all three conditions the expected shuffled direction is near zero; observed small deviations arise from finite samples. This is not an inferential test of awareness.

## 3. Adversarial challenges

### The measurement is not a consciousness detector

- A simple artificial Markov chain can be strongly irreversible. So time direction cannot be sufficient evidence of subjective experience.
- A reversible stochastic system still has nontrivial changing activity. So irreversibility is not established as necessary for every kind of experience.
- Stationary marginal measurements cannot distinguish the three processes. A full transition model can: UAD has not demonstrated mathematical power beyond standard Markov-chain methods.
- High observed directionality could arise from recording drifts, stimulus schedules, nonstationarity, or other confounders. A surrogate control is necessary but not enough to eliminate those explanations.
- Reversing a sequence or shuffling observations is a computational transformation, not an intervention that changes the live physical system.
- A scripted external tape can replay precisely the same natural history as an autonomous generator. Intervening on a displayed internal register can separate the physical implementations, but an isolated recorded sequence cannot.
- If each state is observed through a many-to-one mapping, the visible directionality can vanish even though the underlying mechanism remains directed. Measurement choice is part of the claim.

### Logical limit

Process-versus-property accounts that assign identical neural/molecular dynamics and the same observation probabilities cannot be empirically distinguished solely by changing their metaphysical labels. Any inference to phenomenal experience requires independently justified evidence beyond a computed directional index.

## 4. Revised UAD representation

Rather than defining C = D or C = σ, preserve several independently interpreted aspects:

Ξ^[V]_[t−τ,t] = ⟨X(t), P_phys, D, σ, Z, K_do, R, χ?⟩

where X is measured physical state; P_phys is a candidate physically grounded transition law; D is signed direction; σ is path irreversibility; Z denotes measured confounds and recording context; K_do contains results from feasible physical interventions; R is an independently collected perceptual report or other validated consciousness proxy; χ? marks phenomenal experience as unresolved; V tracks source, units, evidential status, and uncertainty.

This is bookkeeping for scientific discrimination. Different names for the same observations do not create new information; the expression is not established to measure experience.

## 5. Evidence and feasible next experiment

**COGITATE (2025, Nature, DOI 10.1038/s41586-025-08888-1):** Adversarial theory comparison in 256 humans using fMRI, MEG and intracranial EEG; significant predictions from IIT and GNWT were challenged. Its outcome and task design are different from our current directional Markov chain.

**NEMAR on005620 (2026):** Repeated-awakening EEG study of dreaming during propofol sedation, with 21 participants and publicly described dataset. Dataset size ~77 GB, and recordings were not downloaded or analyzed here. It offers subjective retrospective reports, but study designs and report timing must be examined before making an experience claim.

**NEMAR on004541 (2026 mirror of OpenNeuro ds004541):** EEG–fNIRS during anesthesia, 8 participants, ~2.9 GB. These recordings have anesthetic-condition labels, but unconsciousness cannot be certified from drug exposure alone. No direct molecular concentration time series can be assumed unless source files specify it.

**Candidate protocol:** (1) define trial-level outcome using validated immediate or awakening reports; (2) prespecify time windows, sampling and stationary assumptions; (3) compare simple spectral and state baselines with fully informed lag models; (4) add order-sensitive D/σ estimates with uncertainty, while matching input information and model capacity; (5) split by participants and session blocks; (6) control for drugs, recording drift, EMG/eye artifacts, sleep state, stimulus and task variables; (7) time-shuffle and time-reverse as negative controls; (8) test negative results and generalization; (9) reserve causal claims for verified physical intervention data. EEG alone does not identify all molecular mechanisms.

**Falsification condition:** If direction-sensitive features do not improve held-out prediction of independently justified conscious-state proxies beyond strong matched controls, reject their proposed incremental predictive contribution for that dataset. Even a positive outcome would not establish process/property metaphysics.

## Conclusion

We **verified a property of temporally ordered physical models**, and a limitation of collapsing all activity to a single statistic. We **did not identify a physical constituent, minimum process, or universal marker of consciousness**. The next genuine milestone is participant-level validation against independent conscious-experience evidence.

## References

1. Cogitate Consortium (2025), *Adversarial testing of global neuronal workspace and integrated information theories of consciousness*, Nature, https://doi.org/10.1038/s41586-025-08888-1
2. NEMAR (2026), repeated awakening and dreaming during propofol dataset, https://nemar.org/dataset/on005620
3. NEMAR/OpenNeuro, EEG–fNIRS under general anesthesia, https://nemar.org/dataset/on004541
4. Phase 37 report provided in earlier project files: `Phase37/PHASE_37_RESEARCH_REPORT.md`.

## Reproduction

`python phase38_audit.py` requires NumPy. It writes `phase38_results.json`. Deterministic random seeds are fixed inside the script. Source code verifies selected exact properties and simulates finite examples; it is not a formal proof-assistant certificate.