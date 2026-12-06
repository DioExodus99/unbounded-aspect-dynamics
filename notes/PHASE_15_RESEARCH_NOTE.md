# UAD Phase 15 — Physically Anchored Interventional Fingerprints

**Date:** 2026-12-05  
**Status:** Mathematical construction and exact finite-state verification. No human/animal experiments; no determination of subjective consciousness.

## Question

Can a causal-organization metric distinguish systems with matched perception-like behavior and memory, while remaining invariant under mathematically equivalent descriptions? If so, does that establish a consciousness marker?

**Answer:** We exhibit a causally discriminating, physically anchored measurement protocol and its invariance to *mere relabeling of data*. It does **not** establish a marker of conscious experience, because no independent experience outcome is supplied by the constructed automata.

## 1. Matched stochastic systems

All state variables are bits, XOR is denoted by `⊕`, and `Bern(p)` means an independent bit equal to 1 with probability `p` at each update. The external action/input is `u_t`.

**System A: separate memories**

- `m_{t+1} = m_t ⊕ u_t ⊕ E_t`, `E_t ~ Bern(0.18)`
- `h_{t+1} = h_t ⊕ F_t`, `F_t ~ Bern(0.10)`
- observable output `y_t = m_t`

**System B: reciprocal physical registers**

- `a_{t+1} = b_t ⊕ u_t ⊕ U_t`, `U_t ~ Bern(0.10)`
- `b_{t+1} = a_t ⊕ V_t`, `V_t ~ Bern(0.10)`
- observable output `y_t = a_t ⊕ b_t`

For System B,

`y_{t+1} = y_t ⊕ u_t ⊕ U_t ⊕ V_t`.

Since `P(U_t ⊕ V_t = 1) = 2(0.10)(0.90) = 0.18`, both systems obey exactly the same output transition law:

`P(y_{t+1} = y_t ⊕ u_t) = 0.82`.

The output histories are identically distributed for **every** external input sequence if initial output laws match. This also holds for any input policy depending only on observed output histories, by induction. This is stronger than a finite simulation comparison.

**Interpretation:** We have matched outward task accuracy, response behavior, and the *observable* output-memory dynamics; the hidden mechanisms are not matched.

## 2. The physically anchored interventional influence matrix

Let `P_i` designate an identified physical register and fix all other physical registers to a specified state `c` during an intervention. Define

`K_{j i}(1) = E_c TV( P(P_{j,t+1}|do(P_{i,t}=1),c), P(P_{j,t+1}|do(P_{i,t}=0),c) )`.

Here the expectation averages the total variation *after* measuring each fixed-context difference. This detail is essential: for XOR-like interactions, averaging raw outputs before computing a difference can cancel genuine conditional causal influences.

For our two-bit systems, all contexts are equally weighted. In rows indexed by next physical target `j` and columns by intervened physical source `i`:

`K_A = [[0.64, 0.00], [0.00, 0.80]]`

`K_B = [[0.00, 0.80], [0.80, 0.00]]`

A deliberately narrow two-register reciprocal-influence diagnostic is

`L = K_{1,2}(1) K_{2,1}(1)`.

Thus `L_A = 0` and `L_B = 0.64`. These scores **are not** recognized measures of consciousness. Even a tiny digital circuit can achieve a high value.

## 3. Representational invariance: what survives, and what does not

Let `f` be any bijective recoding of complete system states. For probability measures `P` and `Q`,

`TV(f_*P, f_*Q) = TV(P,Q)`.

**Proof:** A bijection maps measurable events one-to-one. Since total variation is the supremum of `|P(E)-Q(E)|` over events `E`, the supremum is unchanged by recoding. In finite state spaces, this is the unchanged sum of absolute probability differences over reordered states.

All `4! = 24` possible recodings of our four full states were checked, for two interventions in each of two models: 96 exact numerical invariance checks passed.

**Crucial caveat:** This invariance holds only when the *same physical intervention* and *same physical observable* are carried through the recoding. It does not justify inventing a new intervention by clamping an arbitrarily mixed coordinate.

Counterexample: For System B, define alternative coordinates `m=a⊕b`, `h=b`. Its dynamics become

`m_{t+1}=m_t⊕u_t⊕U_t⊕V_t`,

`h_{t+1}=m_t⊕h_t⊕V_t`.

Treating `m,h` as **new physical units** and applying a new do-clamp leads to

`K_redefined = [[0.64,0],[0.8,0.8]]`, so the naive two-way score is `0`, not `0.64`.

That does **not** violate the full-state invariance theorem. It illustrates that changing the meaning of the interventions changes the causal question.

## 4. An optional likelihood illustration, not observed data

Under 20 one-step interventions each at `do(second register=0)` and `do(second register=1)`, take the outcome as the physical first register's next state, with the other starting register initially fair.

- System A predicts success probability `0.5` in both groups.
- System B predicts `0.1` and `0.9` in the respective groups.

If (purely hypothetically) 2 of 20 are successes in the first group and 18 of 20 in the second, the **likelihood ratio** for B versus A is about `2,477,024`. This demonstrates distinguishability between these *specified causal models*, not evidence for either model in nature and not evidence of consciousness.

## 5. The essential no-go theorem

When two hypotheses imply exactly the same distribution over all *available* observations, no statistical test using those observations can distinguish them. Formally, if `P(D|H1)=P(D|H2)` for all `D`, then every data statistic has the same distribution under both hypotheses and the Bayes factor equals 1 for every observed dataset.

If the hypotheses differ only by assigning an unobserved phenomenal-consciousness label, our simulator cannot settle the disagreement. **A mechanistic difference is not itself proof of a difference in experience.**

## 6. Scientific evidence and methodological status

- Casali et al. (2013), *Science Translational Medicine*, perturbational complexity index (PCI), DOI: `10.1126/scitranslmed.3006294`: an empirically useful neural response complexity measure across states of consciousness; not a universally validated experience detector. https://pubmed.ncbi.nlm.nih.gov/23946194/
- COGITATE collaboration (2025), *Nature*, preregistered adversarial testing of global neuronal workspace and integrated information theories in 256 humans, DOI `10.1038/s41586-025-08888-1`. https://www.nature.com/articles/s41586-025-08888-1
- Hutchinson et al. (May–June 2026), *Psychological Bulletin*, meta-analysis of visual awareness negativity (VAN) and P3b; P3b failed a proposed necessity test and VAN a proposed sufficiency test under reported study conditions. DOI `10.1037/bul0000521`. https://pubmed.ncbi.nlm.nih.gov/42734963/
- Nakamura, Michel, and Lau (2026), *Psychiatry and Clinical Neurosciences*, limitations of hit/miss comparisons: criterion shifts, differences in sensory capacity, prestimulus factors. DOI `10.1111/pcn.70136`. https://pubmed.ncbi.nlm.nih.gov/42751830/
- Kronemer et al. (2025), *Nature Reviews Neuroscience*, covert/no-report measures and associated caveats. DOI `10.1038/s41583-025-00934-1`. https://www.nature.com/articles/s41583-025-00934-1

## 7. A preregisterable biological test

**Data needed:** In consenting adult participants, record neural activity while the physical visual stimulus is held constant and subjective visibility varies (validated near-threshold or rivalry paradigms). Use objective discrimination, reaction time, sensory strength, eye tracking/pupil indices, attention controls, memory delay, and report-task demands as measured covariates. Include no-report blocks whose physiological proxies were calibrated in report blocks.

**Intervention:** Safe, approved, counterbalanced and sham-controlled noninvasive perturbation of a clearly identified neural circuit. Measure the physically anchored spatiotemporal response with EEG/MEG/TMS-EEG as appropriate. Record specific local versus distributed effects and post-intervention task and report outcomes. Predefine causal contrasts and stimulus content.

**Outcome and analysis:** Compare two preregistered models on *participants held out from training*. `M0` uses behavioral, sensory, and task controls; `M1` adds the physically anchored intervention fingerprint. Define incremental held-out log predictive score:

`Δ = average_i [ log P_M1(W_i|Z_i,C_i) - log P_M0(W_i|C_i) ]`

where `W_i` denotes a **proxy** for subjective report/content, `C_i` the measured controls, and `Z_i` the causal neural fingerprint.

A reproducibly positive `Δ` would establish **incremental prediction of the proxy** beyond the controls. It does not alone rule out unmeasured confounding or prove causation. Intervention on the proposed mechanism, transfer across subjects and conditions, and independent theoretical predictions are additionally required.

**Preregistered failure conditions:** no held-out incremental benefit; the effect disappears under appropriate control for sensory processing or criterion shifts; sham produces a similar change; apparent coordinate invariance disappears when real physical intervention mappings are checked; results fail to generalize across recording sessions or conscious conditions.

## 8. Open precision questions

1. Which neuroanatomical nodes are physically defensible units rather than arbitrary mathematical coordinates?
2. Which intervention patterns distinguish recurrent local processing, global broadcasting, and metacognitive monitoring independently of behavior?
3. Are physiological proxies for conscious content stable across changes in chemical regulatory state and task demands?
4. Is a high interventional loop score found in trivial unconscious circuits? (Our construction already demonstrates the *risk* of this false-positive interpretation.)
5. Does the fingerprint predict seen/unseen perceptual content and dreaming/unresponsiveness states across individuals, not merely differences in sensory data or cognition?
6. Can any theory correctly predict cases in which PCI or other candidate signals disagree with experience reports?
7. Which features generalize across species or computational substrates after biological validation?

## Conclusion

We have a valid tool for distinguishing some hidden causal organizations under a rigorous notion of physically anchored representation invariance. We do **not** yet have an experimentally validated link between this tool and conscious experience. The next substantive advancement requires prospective biological validation and explicit tests of alternative explanations.

## Reproduction

Run `python experiment.py` (standard library only). Inspect `results.json` for the measured intervention matrices, invariance checks and example likelihood ratio. The script checks its own invariants and will raise an assertion error if a check fails.