# Phase 30 — Tensor Geometry Meets Unbounded Aspect Dynamics
**Date:** 5 December 2026  
**Status:** Exact toy-model study and mathematical comparison. No participants, neural data, or consciousness measure.

## Research question
Can a multi-aspect description expose information available jointly from two mechanisms but unavailable from either alone? Does that observation establish process-based consciousness? (First question: yes under the stipulated model; second: no.)

## Basis in the November 24 preprint
OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, November 24, 2026, describes compatible tensor prices for indices placed in a real Hilbert space. For a single shared binary label on finitely many sites, the proposed price is the normalized mean width of their convex hull. For a triangle, this equals half the perimeter. This is a claimed mathematical theorem in a preprint, **not** a measured energetic cost, and it does not apply directly to an arbitrary neuronal tensor without additional definitions and work.

Source: https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/README.md  
Manuscript source: https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex

## Experiment 1: information synergy
Let M and N be independent, unbiased binary variables, E be independent Bernoulli noise with probability 0.1 of 1, and Y=M XOR N XOR E. We stipulate that M is a molecular-regulation bit and N is a neural-event bit **only as functional labels**. They are not measured molecular or neural data.

Conditional probability tensor, rows Y=0,1 and columns (M,N)=(0,0),(0,1),(1,0),(1,1):

```
                   00     01     10     11
Y=0               .90    .10    .10    .90
Y=1               .10    .90    .90    .10
```

Exact probability enumeration gives:
- I(Y;M)=0 bits.
- I(Y;N)=0 bits.
- I(Y;M,N)=1-h2(0.1)=0.5310044064107187 bits.
- Best output classification using M alone or N alone: 50%.
- Best classification using both M and N: 90%.
- The matrix flattening of the conditional three-index tensor along Y vs MN has rank 2. Marginalized Y-vs-M and Y-vs-N conditional probability matrices each have rank 1.

The nonzero joint information is fully captured by ordinary multivariate probability and information theory as well. UAD notation or tensor indexing makes it explicit, not newly available.

## Experiment 2: interventions and context
Under physical-intervention assumptions corresponding to changing M without changing N, the model predicts:

| Held N fixed | P(Y=1 after M=0) | P(Y=1 after M=1) |
|---|---:|---:|
| 0 | 0.1 | 0.9 |
| 1 | 0.9 | 0.1 |

The effect reverses with the context N. If N is left unobserved and uniform, either M intervention yields an unconditional probability of Y=1 equal to 0.5. Thus *zero marginal predictive or causal effect* can hide a real conditional interaction in this specified generative model. It does not prove any biological relationship.

## Experiment 3: the specific geometry of a shared label
Place mathematical sites at A=(0,0), B=(1,0), C=(0,1). The triangle perimeter is 2+sqrt(2)=3.4142135624. Under the November 24 preprint's shared-label rule, the geometric price of a **single shared binary label across the three sites** is (2+sqrt(2))/2=1.7071067812; the product of three **independent edge-wire tensors** has geometric price equal to the perimeter, 3.4142135624. These encode different structures, not two alternative costs of implementing an identical physical brain operation. The result does not provide a price for the XOR tensor in Experiment 1.

## What is actually established
1. The toy model has a joint predictive relationship not present in individual marginalized variables.
2. A conditional intervention can have a strong effect even though a corresponding marginal intervention effect vanishes.
3. The paper's theorem gives a geometric example in which the organization and sharing of labels matter for a particular tensor invariant.
4. UAD's one-character notation can organize measured aspects and proposed higher-order interactions without erasing their individuality.

## What is NOT established
- Tensor interaction or higher-order information synergy does **not** establish consciousness.
- The experiment does not determine whether consciousness is a thing, property, process, or relation.
- No direct comparison to real EEG, neural perturbation, pharmacological or first-person reports has been done.
- No calculation here proves the mathematical preprint in full, or supplies the new paper's spectral price for arbitrary tensor networks.
- Nothing proves UAD mathematically stronger than conventional full-state tensor and probability methods.

## Phase 31 preregistration candidate
Fit baseline models that use individually informative molecular and neural features versus models incorporating their joint history and interactions; compare *held-out* immediate perceptual reports, with delayed-memory, attention, sensory strength, and report-condition controls. Compare an additive model, a full conventional interaction/tensor model, and a UAD-encoded model with identical inputs and complexity budgets. Then test preregistered interventions where ethically appropriate. Improvement is only evidence for better prediction of report proxies, not proof of phenomenal experience.

## Reproduction
Run `python phase30_experiment.py` with Python 3.10 or later. It uses only standard-library `fractions`, `math`, and `json`, and writes `phase30_results.json`.