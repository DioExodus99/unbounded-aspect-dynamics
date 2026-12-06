# UAD Phase 31 — History, Higher-Order Information, and Causal Ownership

**Date:** December 5, 2026  
**Status:** Completed mathematical adversarial pilot; **no biological experiment**, no discovery of a consciousness mechanism.  
**Research question:** Can higher-order historical relationships distinguish different implementations that have the same passive observations? Does that settle whether consciousness is a process or a property?

## Executive finding

An exact synthetic model shows that two past binary events jointly predict a later result with 90% accuracy, while either event individually and an independent present snapshot predict it with only 50% accuracy. This corresponds to 0.5310044064 bits of predictive information. A further construction shows that an **internal causal-memory architecture** and an **external-replay architecture** can have identical passive observations but respond differently to intervention on their displayed memory register. These are useful diagnostics of information and causal organization, **not** diagnostics of subjective experience.

The counterargument is equally important: if a current state is fully specified and includes its hidden trace, then a state-based model predicts just as well as the trajectory-based model. The experiment cannot establish a fundamental ontological difference between process and property.

## 1. Connection to Phase 28 and Phase 30

The Phase 28 report cautioned that a report-specific association may survive imperfect adjustment for a common latent memory trace, even when no separate awareness-specific pathway exists. Phase 30 established an XOR synergy example. Phase 31 preserves these lessons and asks whether the **causal location** of the trace can be identified by intervention.

We represent our multi-aspect research state by an encoding

\[
\Xi_{[t-\tau,t]}^{\langle V\rangle}=\langle M,N,Z,H,R,K,V,\chi_{?}\rangle,
\]

with M and N past signals, Z a measured present snapshot, H an internal stored trace or displayed replica, R a future observable response, K physically defined interventions, V the verification metadata, and χ? the unresolved question of phenomenal experience. These are **typed aspects**, not numerical quantities to be added without units. An ordinary joint-state vector expresses the same information.

## 2. Exact synthetic experiment

Let M, N, Z be independent fair bits and let ε be independent noise with Pr(ε=1)=0.1. Define

\[
H=M\oplus N,\qquad R=H\oplus\varepsilon.
\]

The 16 nonzero joint events over (M,N,Z,R) each have probability either 0.1125 or 0.0125, according to whether R matches parity, giving a normalized distribution.

| Available variables | Bayes-optimal accuracy for R | Mutual information with R |
|---|---:|---:|
| M alone | 50% | 0 bits |
| N alone | 50% | 0 bits |
| Measured present snapshot Z | 50% | 0 bits |
| M and N together | 90% | 0.5310044064 bits |
| Internal trace H | 90% | 0.5310044064 bits |

The expected optimal log loss is 1 bit for the snapshot-only predictor and h₂(0.1)=0.4689955936 bits for the history-aware predictor. The exact gain is 1−h₂(0.1) = 0.5310044064 bits.

**Interpretation:** information synergy exists in the mathematical distribution, but our selected state-only baseline was incomplete. An expanded state S=(Z,H) recovers the same prediction. No universal process-over-state advantage follows.

## 3. The physically meaningful adversarial test

Construct two mechanisms:

- **A: Endogenous trace.** M and N update a physical internal register H=M⊕N. Next output is R=H⊕ε.
- **B: External replay.** M and N update an external buffer U=M⊕N. The visible register H displays a copy of U, but the output is R=U⊕ε; H itself is not used to generate R.

During undisturbed operation, H=U always, so the full passive distribution over measured (M,N,Z,H,R) is **identical** in both mechanisms. The difference appears after a targeted intervention that overwrites only H while preserving U and the remaining physical mechanisms.

| Physical intervention | P(R=1), A internal trace | P(R=1), B external replay |
|---|---:|---:|
| do(H=0) | 0.10 | 0.50 |
| do(H=1) | 0.90 | 0.50 |

The intervention must target the **physical H register**. Merely renaming variables, changing the output text, or intervening on both H and U at once would be a different experiment. The counterexample establishes that identical passive behavior can hide distinct causal arrangements. It does not assign experience to either one.

## 4. Higher-order tensor representation

The conditional probability tensor is

\[
T_{r,m,n}=P(R=r\mid M=m,N=n).
\]

With columns ordered (M,N)=(0,0),(0,1),(1,0),(1,1), the output-flattening has rows:

\[
T=\begin{pmatrix}.9&.1&.1&.9\\.1&.9&.9&.1\end{pmatrix}.
\]

Its ordinary matrix rank is 2. After marginalizing either M or N, the corresponding two-by-two conditional-probability matrix is constant and has rank 1. These are features of the probabilistic model, not measures of integrated conscious information. In particular, a matrix's flattening rank is **not** the same as its tensor rank, a general asymptotic spectrum invariant, or an experimentally validated consciousness measurement.

## 5. What the November 24, 2026 OpenAI tensor paper contributes

In *Euclidean geometry in the asymptotic spectrum of tensors*, OpenAI proposes Euclidean costs for placed tensors. For the **specific** shared-q-valued label tensor on sites S, the stated geometric price is normalized mean width W(S) times log₂(q). For three planar points, W(S) is half the perimeter. As a check of that geometric special case, a right triangle with side lengths 1,1,√2 yields shared-bit price (2+√2)/2=1.7071067812; three independent edge-wire bits have price 2+√2=3.4142135624. This does **not** compute the asymptotic-spectrum price of the conditional-probability tensor T above. That would require an appropriate tensor over a specified field, placement, and actual spectral evaluation; we did **not** compute it.

The paper therefore suggests mathematical questions about common labels and network costs, but its general price construction must not be casually equated with Shannon mutual information, neuronal metabolism, wiring distance, or consciousness.

## 6. Efforts to falsify the proposed consciousness interpretation

| Candidate claim | Counterexample / status | Disposition |
|---|---|---|
| A combined signal gives extra predictive information. | Exact XOR calculations verify synergy. | **Supported within model** |
| A richer trajectory universally beats every present-state model. | Include H in current state S=(Z,H). | **Rejected** |
| Matching normal behavior proves matching internal mechanisms. | A vs B intervention on H gives divergent responses. | **Rejected** |
| Higher-order information requires subjective experience. | XOR circuits implement the same pattern without an independent experience measure. | **Not established** |
| Tensor flattening rank measures conscious unity. | Rank also occurs in very small synthetic distributions. | **Not established** |
| The new geometric tensor theorem supplies a consciousness metric. | It addresses tensor invariants and arithmetic complexity, not experience calibration. | **Not established** |
| A causal effect of H proves H is 'felt'. | Causal influence can occur in ordinary digital control circuits. | **Rejected as sufficient test** |

## 7. Biology: what actually constrains a future phase

- The **COGITATE** adversarial study (Nature, 2025; n=256) found evidence for some predictions of two leading consciousness theories but also substantial challenges to both. Thus a UAD account must predict discriminating neural observations before examining the answer.
- A **May 2026 Nature** study reports hippocampal oddball discrimination, semantic processing and experience-related plasticity during general anesthesia. This illustrates that sophisticated neural information processing can persist when overt evidence of waking consciousness is absent. The study does not provide proof of absent subjective experiences on every trial.
- A **September 2026 Nature Neuroscience** cross-species investigation reports shorter intrinsic timescales and diminished interregional synchrony under anesthesia, with partial reversal during thalamic stimulation in macaques. This makes physical temporal organization an empirical candidate, not a confirmed consciousness identity.

## 8. Predeclared next biological study

**Hypothesis 0 (state sufficiency):** a prospectively specified collection of present neural and physiological variables predicts observed awareness proxies as well as a model that includes preceding history.  
**Hypothesis 1 (additional trajectory information):** multiscale temporal variables improve predictions beyond that specified measured state while controlling for attention, performance, memory, reporting demands, and anesthesia level.  
**Hypothesis 2 (causal requirement):** disrupting a specifically identified internally maintained trace changes the measured outcome differently from disrupting a matched passive replica.

Do not label an immediate perceptual report as phenomenal consciousness. Ideally use existing ethically collected clinical recordings first. Choose participant-level train/test splits, preregister a quantitative metric such as held-out log-score difference, and assess false positives under latent common-cause, reporting-bias, and measurement-error controls. Causal interventions would require appropriate research and clinical approvals.

**Failure criteria:** If a full-state baseline catches up, no history-specific advantage is established; if effects vanish under independent participants, the predictor is not robust; if memory and attention explain the effects, no awareness-specific interpretation is warranted; if a passive replay implements the same intervention dependence, the proposed 'ownership' distinction was inadequately targeted.

## 9. Verification log

- Exact fractions enumerate all 16 positive outcomes (8 settings of M,N,Z × 2 outputs), with normalized probabilities.
- Marginal independence, 90% history-predictive accuracy, 0.5310044064 bits of synergy, output-flattening rank 2, and reduced ranks 1 were checked.
- The endogenous and replay interventions were derived from their distinct structural equations.
- The cited OpenAI geometric shared-label special case was checked numerically, not its general theorem.
- **No human, brain, animal, or actual GPT activations were collected. No research breakthrough is asserted.**

## References

1. OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors* (November 24, 2026). https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md
2. OpenAI, manuscript source introduction and theorem. https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex
3. COGITATE Consortium, *Adversarial testing of global neuronal workspace and integrated information theories of consciousness*, Nature (April 30, 2025). https://doi.org/10.1038/s41586-025-08888-1
4. *Plasticity and language in the anaesthetized human hippocampus*, Nature (May 6, 2026). https://www.nature.com/articles/s41586-026-10448-0
5. *Comprehensive profiling of brain dynamics during anesthesia across phylogeny*, Nature Neuroscience (2026). https://pubmed.ncbi.nlm.nih.gov/42811119/
6. User-supplied *UAD Phase 28 Research Report* (December 5, 2026), emphasis on imperfect mediator measurement and awareness-report interpretation.
7. User-supplied *Causal Self-Model Study 01*, and *Adversarial Study 02*, emphasis on physical intervention semantics and limits on introspective interpretation.

## Reproduction

Run `python phase31_reproducible.py` using Python 3.10 or later. No third-party libraries required. The script regenerates `phase31_results.json`; use this file to check every numeric claim. This release has not been uploaded to GitHub or peer reviewed.