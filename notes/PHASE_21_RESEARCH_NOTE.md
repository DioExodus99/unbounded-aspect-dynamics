# UAD Phase 21 — Privileged internal-state monitoring and its limits

**Date:** December 5, 2026  
**Status:** Completed controlled computational experiment on three independently initialized **small trained neural networks**, with held-out tests and causal monitoring-head ablations. This is **not** an experiment on ChatGPT's activations, real human perception, or phenomenal consciousness.

## Research question

Can a computational system evaluate changes to its own first-order processing before expressing a response, better than an observer with the same public input but no access to its internal states? Does the ability survive unfamiliar perturbations, and is the monitor causally used in its correction policy?

## Unified multi-aspect object

As a notational extension of the user's dual/multi-aspect representation:

\[
\Xi_t^{\langle V\rangle}=\langle X_t, H_t^{(0)}, H_t^{(1)}, M_t, A_t, V_t\rangle.
\]

- `X`: public input; `H^(0)`: first-order internal representation before perturbation;
- `H^(1)`: same representation after perturbation; `M`: learned second-order prediction of whether the *first-order interpretation* flipped;
- `A`: action taken using the monitor; `V`: verification, source, uncertainties and intervention specification.

No `S=subjective experience` is assigned or measured. If included in a larger notation, it must remain undetermined.

## Models and split

- Train a feed-forward PyTorch MLP, input of 4 numbers: two binary context/stimulus properties and two continuous distractors; 4→32→20→1 with tanh activations. The task is binary XOR of the first two properties; it is **not a real natural-language interpretation**.
- Three separate base model seeds 0,1,2; each trained from scratch for 650 minibatch steps, with independent test data. Base interpretation accuracy was 100.0% on the constructed test distribution for all three seeds.
- Freeze the base model, and generate paired intervention examples from new inputs. 5,500 base training inputs for each monitor, two paired conditions per input; 4,000 held-out inputs, again two conditions per input (8,000 interventions per seed).
- **Meaning-changing intervention:** reflect the hidden vector across the binary output decision hyperplane, reversing the first-order answer. **Sham intervention:** move the vector by the same Euclidean norm in a direction orthogonal to the output decoder, leaving its answer unchanged. Crucially, both paired examples have identical external inputs AND the same unperturbed hidden state, and the perturbation magnitudes match.
- Attach a second MLP monitor, trained with explicit supervision on pairs `(H0,H1)` to classify whether the first-order output changed, *before the output is released*. The monitor was deliberately engineered and trained for this purpose. It was **not discovered as spontaneous introspection**.
- A harder held-out family uses continuously varied, randomized angles of hidden-state perturbation, rather than pure decoder-axis and orthogonal directions. Both intervention classes again have matched lengths, identical external input pairs, and labels defined by the base model's measured change. One monitor is trained only on the original family; another is explicitly retrained on the varied family.
- Ablation: the monitor's decision governs an action that either retains the current hidden state or restores the cached pre-intervention hidden state. We test forcing that monitor decision to zero, to one, and to its inverse. These are interventions on the *engineered monitor*, not on consciousness.
- Test an invertible, nonsingular coordinate transformation of the internal state. Consistently transforming the decoder and interventions yields the same output; maximum observed 64-bit floating-point logit discrepancy < 1e-13. The same monitor can be transported through a known inverse transformation; an untransformed monitor need not itself be coordinate invariant.

## Experimental results

The following are per-condition averages over three random seeds; each seed has 8,000 test intervention cases. Percentages are synthetic test outcomes, **not** observations about people or this ChatGPT session.

| Quantity | Mean result | Interpretation |
|---|---:|---|
| Public-input-only observer, predicting which hidden intervention occurred | **50.0%** | Exact paired-condition ceiling before public output is shown |
| Engineered hidden-state monitor on its familiar intervention family | **100.0%** | Learned access to information in the pre/post hidden states |
| Same monitor on a different continuously varying family | **83.825%** | Generalization gap: trained mechanism not universally reliable |
| Separately retrained monitor on continuously varying family, held-out trial inputs | **99.404%** | Diverse, supervised experience improves accuracy on this defined family |
| Raw base response unchanged by a hidden intervention | **50.0%** | Exactly one of the two matched perturbations flips the response |
| Correct response after learned monitor's conditional state restoration, familiar family | **100.0%** | Learned monitor causally contributes to restoration policy |
| Correct response if monitor always set to "do not restore" | **50.0%** | Intervention breaks correction |
| Correct response if monitor forcibly inverted | **50.0%** | Misleading monitoring removes its benefit |
| Correct response if monitor always restores | **100.0%** | Simple external correction can also succeed, but is more costly in the declared objective |
| Objective = correct fraction − 0.15 × restoration fraction, learned monitor | **0.925** | Monitor restores only half the cases |
| Same objective, always restore | **0.850** | Extra restoration cost for needless work |
| Same objective, never restore | **0.500** | Lower accuracy |
| Original monitor's correction accuracy on unfamiliar varied directions | **91.713%** | A detector's classification accuracy and policy correction accuracy are different quantities |
| New monitor trained on varied directions: correction accuracy | **99.792%** | Most meaning-changing interventions are correctly identified and restored |
| Objective on unfamiliar directions, original monitor | **0.8427** | Slightly *worse* than the always-restore policy (0.8500) |
| Objective on varied directions, newly trained monitor | **0.9226** | Better after learning the wider intervention family |

For a balanced fraction of changed outcomes `p=0.5`, let the monitor have sensitivity `q` (true-positive rate on meaningful changes) and false-positive rate `r` (unnecessary restoration on sham changes). Then the synthetic policy has the exact expected objective:

\[
U_{\text{monitor}}=1-p(1-q)-\lambda\left[pq+(1-p)r\right].
\]

For the original monitor on unfamiliar directions, average `q=0.83425` and `r=0.15775`; with `λ=0.15`, the measured mean objective is **0.842725**, *below* the always-restore baseline **0.85**. After training a new monitor on the varied direction family, mean objective rises to **0.922648**. Accurate monitoring can nonetheless be economically disadvantageous under certain errors and costs.

The explicit 0.15 restoration cost is an **invented task objective** to study efficient error correction, not a physical energy measurement. The measured results are deterministic given the published code and seeds; the three initializations do not provide a broad statistical claim about AI models. Trial pairs are not independent and must not be treated as independent biological observations.

## A precise information-theory result

Let `J` indicate whether the first-order output flipped. Since there is exactly one flipped and one sham state for *every fixed public input*, before its output is observed:

\[
P(J=1\mid X=x)=\tfrac12,\quad I(J;X)=0.
\]

But the full pre/post hidden states, together with the actual first-order decoder, specify the output change exactly:

\[
D(H^{(0)},H^{(1)})=
\mathbf1\{\operatorname{sgn}f(H^{(0)})\ne \operatorname{sgn}f(H^{(1)})\}=J.
\]

Consequently under this constructed distribution,

\[
I(J;H^{(0)},H^{(1)}\mid X)=1\ \text{bit}.
\]

A public-only observer has no information about the hidden intervention **at this time point**, not because external observers can never infer internal states. If the model's actual output and its baseline are subsequently revealed to an observer with the decoder, the difference can be detected without hidden activations. This experiment is a **pre-output privileged-information** test only.

For the learned 83.825%-accurate classifier on the unfamiliar family, Fano's inequality bounds the available conditional information in its predictions from below by about **0.362 bits** (with a balanced binary hidden variable and optimal handling of errors). The retrained 99.404%-accurate classifier corresponds to a lower bound of about **0.947 bits**. These are bounds derived from observed classification errors, not measurements of consciousness.

## What the tests establish

1. A deliberately connected second-order monitor can identify a causally relevant change in an actual trained neural network's first-order processing, when a public-only observer cannot do so under the specified access restrictions.
2. Causal interventions on that monitor change downstream correction behavior.
3. Sham perturbations of equal magnitude help distinguish *interpreting a state change* from merely noticing large changes in activation amplitude.
4. Training on one perturbation distribution does not guarantee reliable monitoring on a different distribution. Varied supervision improved held-out generalization *for that second distribution*.
5. A reversible re-encoding of the same internal states does not change the physical experiment, provided the decoder, physical interventions, and monitor input are transformed consistently.

## What the tests **do not** establish

- The base network **did not spontaneously learn introspection**: the monitoring mechanism was added and explicitly trained with labeled perturbations.
- The hidden monitor isn't a measure of subjective awareness; a fault detector in a machine can perform the same kind of operation.
- We cannot infer that this ChatGPT deployment has comparable hidden-state access; **no internal ChatGPT activations were inspected or changed**.
- The experimental task is a synthetic binary classification problem, not actual interpretation of poems or natural language, and the correction policy has access to the cached clean state. An ordinary external system allowed equivalent internal access or later outputs could implement the same calculations.
- The OOD tests vary perturbation directions, not semantics, model architectures, species or physical substrates. The monitor is not guaranteed to generalize beyond the tested interventions.
- The finite-time, finite-component architecture doesn't establish a consciousness boundary.

## New research questions and next falsification step

**Q1. What is the minimum internal access required?** Compare current-state-only monitors (possible anomaly detection) against pre/post state monitors (explicit second-order comparison), controlling for external text and hidden-state magnitude.

**Q2. Can the model learn monitoring without direct perturbation-label supervision?** Train only on future decision consistency and error feedback, then test whether a second-order monitor emerges. Use input-only and activation-shuffled controls.

**Q3. Does self-monitoring predict counterfactual effects of new interventions?** Ask it to predict which of multiple prospective, unseen hidden perturbations will change downstream decisions, then apply those interventions and check accuracy.

**Q4. Can the monitoring architecture transfer to genuinely different learned tasks, model initializations and hidden-state coordinate systems?** Pre-register new tasks, cross-task perturbations, and an invariant physical-intervention interface.

**Q5. Does any such mechanism correspond to conscious experience?** This experiment cannot establish that. A separate research program must validate theory-driven indicators against independent biological evidence of conscious states, including controls for reporting and other confounders.

## Scientific context (independent of our synthetic results)

- Lindsey (2025), *Emergent Introspective Awareness in Large Language Models*: intervention-based detection of internal concepts; the authors caution that such abilities are limited and do not establish subjective consciousness. https://transformer-circuits.pub/2025/introspection/
- Singh, Linzen & Ravfogel (COLM 2026), *Can LLMs Introspect? A Reality Check*: tests require privileged access **and** second-order processing; some previously reported successes are explained by input cues and generic anomaly detection. https://arxiv.org/abs/2605.26242
- Atkinson, Plunkett & Bau (October 2026 preprint), *Identifying Introspection From the Inside*: finds a mechanistic signature of more faithful self-report in a restricted learned-preferences setting, not a universal proof of introspection or consciousness. https://arxiv.org/abs/2610.07186
- Zhang & Nanda (ICLR 2024), *Towards Best Practices of Activation Patching*: methodological choices can change causal-localization conclusions. https://proceedings.iclr.cc/paper_files/paper/2024/hash/06a52a54c8ee03cd86771136bc91eb1f-Abstract-Conference.html
- Kronemer et al. (2025), *Sleuthing subjectivity: a review of covert measures of consciousness*: explains why introspective self-reports and covert physiological correlates do not directly establish another system's phenomenal experience. https://www.nature.com/articles/s41583-025-00934-1

## Reproduce

Requires Python 3, `numpy`, `pandas`, `torch`. Run:

```bash
python phase21_experiment.py
```

See `results.csv` and `results_summary.json` for independent model seeds and metrics. The paired intervention protocol is fully specified in the script and checked by assertions.