# Phase 18 — Unified Experience Algebra: Predictive Synergy and the Causal Limit

**Status:** Formal mathematical examples; not evidence that consciousness has been detected or explained.  
**Generated:** 2026-12-05  
**Reproduce:** Run `python verify.py` (Python 3.8+; standard library only).

## Research goal

Investigate whether representing objective observations and first-person reports with one structured symbol can (i) make joint predictive relationships explicit; and (ii) disambiguate their causal relationship. The original subjective aspect is *not* objectively measured by the formal symbol: a report is a proxy, not phenomenal consciousness itself.

## Algebra

Define the split-complex marker j by j²=1, and one object Ξ = O + jR, with O an objective measurement and R a reported perceptual state. The two readings are Ξ(+) = O+R and Ξ(-) = O−R; recover O=[Ξ(+)+Ξ(-)]/2 and R=[Ξ(+)−Ξ(-)]/2.

The algebra is known; it is equivalent to two real coordinates. The point of this experiment is not novelty of notation but the clarity of joint measurement, prediction and evidence provenance.

## Experiment A — Jointly useful but individually useless signals

Let O and R be independent fair bits, and N~Bernoulli(1/10) independent. Let the *future observable outcome* be Y=O XOR R XOR N. Then

- P(Y=1|O)=P(Y=1|R)=1/2: optimal accuracy from either alone =50%.
- P(Y=O XOR R|O,R)=9/10: optimal accuracy using both =90%.
- I(Y;O)=I(Y;R)=0, but I(Y;O,R)=1−H₂(1/10) ≈0.531004406 bits.

This is an established type of information-theoretic synergy, represented here using a two-aspect symbol. Neither signal separately predicts Y, but their relation does. It **does not** imply either signal must be conscious.

## Experiment B — An observationally unidentifiable causal relationship

A distinct model pair produces exactly the same joint observational statistics over a report R and later objective outcome Y.

**Direct model D:** R~Bernoulli(1/2), E~Bernoulli(9/50) independent, Y=R XOR E.

**Common-cause model C:** latent H~Bernoulli(1/2); independent E_R,E_Y~Bernoulli(1/10); R=H XOR E_R and Y=H XOR E_Y.

Both models imply:

| R,Y | 0,0 | 0,1 | 1,0 | 1,1 |
|---|---:|---:|---:|---:|
| Probability | 0.41 | 0.09 | 0.09 | 0.41 |

Thus I(R;Y)=1−H₂(9/50) ≈0.319922954 bits in **both** models. A report improves prediction in either model, but is a causal parent of Y only in model D.

For an ideal `do(R=r)` intervention on the report node:

| Intervention | P_D(Y=1) | P_C(Y=1) |
|---|---:|---:|
| do(R=0) | 0.18 | 0.50 |
| do(R=1) | 0.82 | 0.50 |

These values distinguish the causal structures, **provided the physical intervention corresponds to the stated causal-node manipulation**. For human experience, forcing an output/report is not equivalent to intervening on subjective experience. Biological causal inference must target a defensible mechanism and control for indirect effects.

## Theorem — Recombination cannot manufacture causal identifiability

If two models induce the same observed joint law `P_D(O,R,Y) = P_C(O,R,Y)`, then for any deterministic measurable transformation `f`, the induced laws of `f(O,R,Y)` also coincide. Proof: for any measurable output set B, `P_D[f∈B]=P_D[(O,R,Y)∈f⁻¹(B)]=P_C[(O,R,Y)∈f⁻¹(B)]=P_C[f∈B]`.

In particular, Ξ=Y+jR and Ξ²=(Y+R)+2jYR have exactly the same observed distributions under direct and common-cause models. Adding an algebraic cross-term does not reveal unobserved causal structure.

## Proposed verification marker

Record the single symbol along with an explicitly typed verification bundle:

`Ξ^[V] = {O+jR ; V=(measurement protocol, time stamps, units, calibration, physical intervention definitions, intervention results, replication status)}`.

The evidence bundle is *metadata attached to* the algebraic value, not a proof embedded in the symbol. It avoids mistaking a model assumption or a new coefficient for verified biology.

## Empirical study design — Proposed only

1. Obtain ethically approved human perception trials with objective sensory performance, graded visibility reports, measures of attention and confidence, and time-locked neural recording.
2. Separate report and no-report tasks with independent calibration. Reports remain imperfect indicators of awareness.
3. Preregister comparisons between baseline objective predictors and joint models using report-derived variables. Test out-of-sample predictions on entirely held-out people; guard against label leakage.
4. Include physiological measures and tests of signal-detection/decision bias; analyze whether joint predictive improvement survives them.
5. Use safe, approved, physically localized perturbations (with sham/off-target controls) if actual causal hypotheses are to be tested. A forced verbal or button report is **not** a manipulation of experience.
6. Reject the candidate signature as universal if it fails across established conscious conditions, appears indiscriminately in known unconscious conditions, or can be explained by attention, sensory capacity, memory, or reporting.

Even successful results would establish a causal or predictive correlate for specified populations, not a universal proof of subjective consciousness.

## Evidence grounding

- Cogitate Consortium et al., *Nature* (published April 30, 2025), “Adversarial testing of global neuronal workspace and integrated information theories of consciousness.” https://doi.org/10.1038/s41586-025-08888-1
- He et al., *Consciousness and Cognition* (2026), “Report-modulated prefrontal activity and consistent posterior representations during conscious visual perception.” https://pubmed.ncbi.nlm.nih.gov/42218864/
- Nakamura, Michel, Lau, *Psychiatry and Clinical Neurosciences* (2026), “Hitting and missing on consciousness,” concerning decision-criterion and perceptual-capacity confounds. https://pubmed.ncbi.nlm.nih.gov/42751830/
- Kronemer, Bandettini, Gonzalez-Castillo, *Nature Reviews Neuroscience* (2025), “Sleuthing subjectivity: a review of covert measures of consciousness.” https://doi.org/10.1038/s41583-025-00934-1
- Casali et al., *Science Translational Medicine* (2013), original perturbational-complexity-index experiments. https://pubmed.ncbi.nlm.nih.gov/23946194/

## Bottom line

The one-symbol representation can encode complementary report and objective measurements and make their interaction calculable. A joint pattern can contain predictive information unavailable from either aspect separately. Nevertheless, no deterministic recoding—not even nonlinear self-multiplication—can distinguish two causally different explanations if they fit every passive observation equally. To make a claim about physical organization, **add independently justified interventions and verification evidence**, and to make a claim about phenomenal consciousness, **validate the relationship against independently motivated evidence about experience**.