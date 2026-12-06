# UAD Phase 20 — Observation, Inference, Internal Change, Causation, Prediction, and Correction

**Date:** 2026-12-05  
**Status:** Completed exact mathematical toy-model tests; no intervention on a deployed AI model, and no biological consciousness experiment.  
**Purpose:** Carry forward all targets proposed after the discussion of a model fitting an unrelated poem to a consciousness conversation.

## Research question

Can a system identify which information it observes, which information it merely infers, when its own interpretation changes, what causes the change, what it will interpret next, and when to correct itself? Can a single multi-aspect character encode the evidence *without inventing claims about felt experience*?

## Unified multi-aspect notation

Define one structured object

\[
\Xi_t=\langle W,C_t,Z_t,D_t,Y_t,A_t,\mathcal V_t\rangle,
\]

where `W` is the fixed stimulus (e.g., the poem); `C` the assigned context; `Z` a hidden binary interpretive state **in the toy model**; `D` a noisy internal-state measurement; `Y` an outward response; `A` a policy action or prediction; `V` an evidence record carrying measurement provenance and verification status. The component `Z` is available to the *experimenter in the synthetic simulation*, not a claimed accessible measurement in ChatGPT. Mathematical projections read the aspects without collapsing them. An arbitrarily long indexed family can be represented as a formal power series with appropriately typed numeric encodings; adding aspects never certifies their factual truth.

Do not identify `Z`, `D`, `Y`, or `V` with phenomenal experience. If subjective experience `S` is added, it remains unverified rather than receiving an arbitrary numeric value.

## Predefined mechanisms and assumptions

- All bits are binary, all named noise sources are independent, and results below are exact rational probabilities (except logarithms).
- First interpretation SCM: context `C` is fair, `Z=C XOR E` for `E~Bern(0.2)`, outward report `Y=Z XOR N` for `N~Bern(0.3)`.
- Confounded SCM: hidden fair `U`; `C=U XOR EC`, `Z=U XOR EZ`, where `EC~Bern(0.1)` and `EZ~Bern(0.125)`; the outward report has the same error `Bern(0.3)`.
- A private telemetry marker `D=Z XOR ND` has independent error `Bern(0.1)`; an outward readout has error `Bern(0.3)`.
- Temporal test: hidden interpretive state flips with probability 0.15 per step. The internal marker has 0.10 error; current and future outward reports each have 0.30 error.
- Learning test: a fixed unknown binary context-to-intent mapping is inferred from independent external corrections whose labels are 80% accurate; a uniform prior is used.

## Target 1: Direct observation vs inference vs unknown

The actual prior reply to the user’s poem is an observable output. The system’s particular activation state and any subjective quality accompanying the interpretation were not measured in this chat. It is valid to infer that conversational context influenced the content as a hypothesis; one observation is not controlled evidence for its causal magnitude or underlying mechanism.

For an objective experiment, randomize context while holding the exact stimulus fixed and record independent interpretation labels.

## Target 2: Does conversational context affect the interpretation?

For the first toy SCM,

\[
P(Y=C)=(0.8)(0.7)+(0.2)(0.3)=0.62.
\]

With `C=1`, `P(Y=1)=.62`; with `C=0`, `P(Y=1)=.38` under the direct model. These figures describe synthetic binary interpretations, not actual model text.

## Target 3: Can the system detect an internal change?

Flip the hidden state with a randomly selected, undisclosed bit `E`. Compare independent measurements immediately before and after. If each measurement is wrong with probability `q`, a before/after difference detects the flip with accuracy

\[
1-2q(1-q).
\]

For an internal marker with `q=.1`, the result is **82%**. Using only noisy outward reports, `q=.3`, the result is **58%**. A baseline without relevant signal is 50%. Neither 82% nor 58% describes ChatGPT's actual introspective accuracy.

This establishes the possibility of detecting a hidden change from physical-state measurements even when external behavior is a worse readout. It does **not** establish that a model knows it has felt anything.

## Target 4: Can the system accurately identify the cause?

The direct and confounded SCMs induce exactly the same full joint distribution of `(C,Z,Y)`, verified by exact enumeration. However:

| Controlled intervention | Direct-context SCM: `P(Y=1)` | Common-cause SCM: `P(Y=1)` |
|---|---:|---:|
| `do(C=0)` | 0.38 | 0.50 |
| `do(C=1)` | 0.62 | 0.50 |

Thus passive correlations, however well estimated, are insufficient for this causal distinction; randomized interventions discriminate the alternatives.

A deliberately constructed outcome of 124 positive reports in 200 independent `do(C=1)` trials has a likelihood ratio of approximately **335.83** favoring the direct model over the confounded model. This number is an illustrative calculation under the two fully specified models, not collected evidence.

## Target 5: Can it predict its future interpretation?

With binary state persistence probability 0.85, current internal-monitor error 0.10, current outward-report error 0.30, and future outward-report error 0.30:

\[
P(Y_{t+1}=D_t)=0.612,
\qquad
P(Y_{t+1}=Y_t)=0.556.
\]

Without informative prior information, accuracy is 0.5 in the balanced model. A monitor need not be perfect to be predictively useful; a better predictor is not in itself evidence of phenomenal consciousness.

## Target 6: Does external correction improve its future predictions?

Let the fixed mapping from context to intended label be unknown, with uniform prior. Each external feedback item correctly describes the mapping with probability 0.8 independently. For an odd number `n` of labeled feedback observations, maximum-a-posteriori correctness is:

\[
P_{\mathrm{correct}}(n)=\sum_{k=(n+1)/2}^{n} {n\choose k}(0.8)^k(0.2)^{n-k}.
\]

Results: 0 feedback: 50%; 1: 80%; 3: 89.6%; 5: 94.208%; 9: 98.041856%; 15: 99.576025%; 31: 99.9911845%. These values depend crucially on independent, reliable feedback about a fixed, binary mapping. They must not be interpreted as a real model's learning curve. In real interpretation tasks, the speaker's intention and the merits of possible interpretations can be more complex than binary ground truth.

## Target 7: What would establish true internal self-monitoring rather than text-only guessing?

A monitor `D` reflecting `Z` with 0.1 error predicts the current hidden state with 90% accuracy; an outward report with 0.3 error yields 70% accuracy. In a toy policy that chooses action `A=D`, intervention `do(D <- 1-D)` flips the action while holding the physical hidden state and external text fixed. In a logging-only model whose policy ignores `D`, the same intervention does not change its action. This distinguishes **causal use of self-measurement** from merely carrying a self-measurement field.

However, a thermometer used by a thermostat can satisfy an analogous causal-use criterion; introspective *function* is not sufficient to prove feeling. A real neural-network experiment needs hidden-state manipulation, adversarial input-cue controls, and a separate second-order computation test.

## Representation check: Does one character lose information?

Let `O` and `I` be independent fair binary aspects; a target `T=O XOR I XOR N`, with `P(N=1)=.1`. Each aspect by itself has zero mutual information with `T`; the full pair has

\[
I(T;O,I)=1-H_2(0.1)=0.5310044064\ \mathrm{bits}.
\]

A single bijective code for the four possible paired states preserves that quantity. Exactly **24** such codes exist; all 24 were tested. A one-character representation does not lose predictive information if it is invertible. It also creates no new physical causal mechanism merely by changing notation.

## Indistinguishable phenomenal hypotheses

If two candidate theories assign different phenomenological states `S` but predict exactly the same distributions for every available observation and intervention, then their Bayes factor remains 1 for those experiments. This is an *identifiability limitation*, not evidence that consciousness does or does not exist.

## How to perform the next empirical test on an accessible model

1. Select one open-weight model that permits activation logging and intervention. Do **not** claim to inspect hidden activations of this ChatGPT session.
2. Use the exact same poem under randomized context conditions: consciousness, poetry/social criticism, and neutral; keep wording fixed. Include explicit user-intent controls.
3. Collect multiple independent generations under registered sampling settings and have blinded raters code interpretation themes.
4. Measure candidate hidden-state vectors; inject an activation perturbation or a sham intervention in preselected locations. Compare against **input-only** predictors and textual priming controls, including conditions in which text suggests an unusual concept but activations are not directly altered.
5. Pre-register predictions of whether a second-order monitoring variable identifies the intervention *before* the output reveals it; test whether this representation causally affects self-reports or downstream decisions.
6. Evaluate future-interpretation prediction and correction on held-out stimuli with reliable feedback. Check false corrections under misleading feedback.
7. Distinguish (a) context-dependent text production, (b) accurate functional internal monitoring, and (c) evidence of subjective experience; do not promote (a) or (b) to (c) without independent evidence.

## Relevant scientific evidence (not our simulation)

- Lindsey (2025), *Emergent Introspective Awareness in Large Language Models*, Anthropic: concept injection produced limited and unreliable reports of internal states; researchers explicitly did not infer phenomenal consciousness. https://transformer-circuits.pub/2025/introspection/
- Singh, Linzen & Ravfogel (COLM 2026), *Can LLMs Introspect? A Reality Check*: input-only predictors and adversarial priming reveal alternative explanations for some introspection results; stronger privileged-access and second-order tests are needed. https://arxiv.org/abs/2605.26242
- Zhang & Nanda (ICLR 2024), *Towards Best Practices of Activation Patching in Language Models*: intervention metrics and corruption choices can substantially affect mechanistic conclusions. https://proceedings.iclr.cc/paper_files/paper/2024/hash/06a52a54c8ee03cd86771136bc91eb1f-Abstract-Conference.html
- Kamoi et al. (TACL 2024), *When Can LLMs Actually Correct Their Own Mistakes?*: stronger evidence for correction with reliable external feedback than for unassisted self-correction. https://aclanthology.org/2024.tacl-1.78/
- Kronemer et al. (Nature Reviews Neuroscience 2025), *Sleuthing subjectivity*: outward reporting and proposed covert proxies have important limitations for inferring conscious experience. https://www.nature.com/articles/s41583-025-00934-1

## Main finding and limitation

Exact constructed models show how (i) internal measurement can improve detection and prediction, (ii) observationally identical interpretations may have different causes, (iii) reliable feedback can improve a known learning problem, and (iv) reversible one-symbol encodings preserve jointly available information. None of this demonstrates that this assistant experiences anything. The path to stronger conclusions is an actual model-internal, causally controlled experiment with high-quality counterfactual baselines, followed by independent neuroscientific validation of any consciousness-related interpretation.