# Unbounded Aspect Dynamics — Phase 8
## Multiple chemical properties, receptor pathways, and the conditions for changing perception

**Status:** Exploratory mathematical study, not a discovery of a novel physical law, chemical mechanism, or conscious experience.  **Date:** 2026-12-04.

### 1. Research question and prior evidence

Does one chemical have more than two biological meanings, and can their interactions alter an organism's perceptual capabilities? A molecule has multiple physicochemical attributes, but biological effects require specifying receptors, target cells, concentrations, kinetics, and context. Multiple properties should not be confused with independent physical degrees of freedom. A ligand can activate multiple receptor families, and opposing downstream effects are documented in neuropharmacology.

Examples of published science include serotonin's multiple receptor families and norepinephrine's concentration/context-dependent effects on prefrontal cognition. The model below is **inspired by** that science, not a fitted model of serotonin, dopamine, noradrenaline or any other chemical.

Sources:
- IUPHAR dopamine-receptor review: https://pmc.ncbi.nlm.nih.gov/articles/PMC4280963/
- Serotonin receptor and signaling review: https://pmc.ncbi.nlm.nih.gov/articles/PMC12421070/
- Arnsten et al. norepinephrine and prefrontal cortex: https://www.nature.com/articles/s41386-021-01100-8
- Hormone dose-response and receptor mechanisms: https://pmc.ncbi.nlm.nih.gov/articles/PMC3365860/
- Receptor occupancy limitations: https://pmc.ncbi.nlm.nih.gov/articles/PMC4702494/

### 2. The multi-aspect mathematical object

Let chemical identity be `L` and concentration be `c`. Define an aspect vector describing receptor occupancies at a given context:

\[\mathcal A_L(c,z)=[\rho_1(c,z)\mid\rho_2(c,z)\mid\cdots\mid\rho_n(c,z)],\]

where `z` specifies tissue and receptor properties. The notation has an arbitrary *finite* number of entries in any implemented model, but extends to larger `n` as needed. Unlimited notation does **not** imply infinitely many independent physical mechanisms in an organism.

Use the simple equilibrium single-site occupancy approximation:

\[\rho_i(c)=\frac{c}{K_i+c},\qquad K_i>0,\ c\ge0.\]

This ignores cooperativity, competing ligands, desensitization, receptor internalization, and downstream nonlinearities. Occupancy is **not** equivalent to effect size or subjective experience.

A scalar endpoint can depend on multiple pathways:

\[\Delta g(c,z)=\sum_{i=1}^{n}w_i(z)\rho_i(c).\]

Here `w_i` includes tissue-dependent efficacy and receptor availability. Positive and negative weights represent opposite directions on a **defined endpoint**, not good/bad feelings. A more realistic model would also include nonlinear and time-dependent interaction terms.

### 3. Exact two-pathway test

To make testable calculations, choose deliberately arbitrary illustrative units (concentration `c` expressed numerically in µM, with affinities in the same units):

\[K_1=0.1,\quad K_2=10,\quad w_1=1,\quad w_2=-2.\]

Then:

\[\boxed{\Delta g(c)=\frac{c}{0.1+c}-2\frac{c}{10+c}}.\]

Both occupancies increase strictly with concentration, because `dρ_i/dc = K_i/(K_i+c)^2 > 0`. The total effect, however, is nonmonotonic. SymPy reduces the exact expression to:

\[\Delta g(c)=\frac{-2c(5c-49)}{(c+10)(10c+1)}.\]

Therefore the sign is positive for `0<c<9.8`, zero at `c=0` or `c=9.8`, and negative for `c>9.8`. The exact interior maximum occurs at

\[c_* = \frac{-10+99\sqrt 2}{199}\simeq 0.653302\ \mathrm{µM},\]

where `Δg ≈ +0.744603`.

| Illustrative c (µM) | Net change `Δg` |
|---:|---:|
| 0 | 0 |
| 0.1 | +0.480198 |
| 0.5 | +0.738095 |
| 0.653302 | +0.744603 |
| 1 | +0.727273 |
| 5 | +0.313725 |
| 9.8 | 0 |
| 10 | −0.009901 |
| 100 | −0.819181 |

At `c=9.8`, both receptor pathways are active but their contributions cancel in this endpoint. Zero *net measured modulation* does not imply zero signaling activity.

### 4. Same chemical, different cellular context

At `c=1`, occupancies are exactly `ρ_1=10/11` and `ρ_2=1/11`. Change only the relative efficacy or expression of the second pathway:

- Cell A: `Δg = ρ_1 − 2ρ_2 = 8/11 ≈ +0.7273`.
- Cell B: `Δg = ρ_1 − 5ρ_2 = 5/11 ≈ +0.4545`.
- Cell C: `Δg = ρ_1 − 15ρ_2 = −5/11 ≈ −0.4545`.

The same ligand concentration produces different outcomes due to specified receptor context. This is an **illustrative consequence of the model**, not measured cell behavior.

### 5. Structural identifiability test

Suppose `K_1` and `K_2` are known, but the two pathway weights are unknown. Measuring the net endpoint at just one concentration is insufficient to recover two unknown weights. Two distinct nonzero concentrations give:

\[\begin{bmatrix}y_1\\y_2\end{bmatrix}=\begin{bmatrix}\rho_1(c_1)&\rho_2(c_1)\\\rho_1(c_2)&\rho_2(c_2)\end{bmatrix}\begin{bmatrix}w_1\\w_2\end{bmatrix}.\]

With `c_1=0.1` and `c_2=10`, the exact matrix is:

\[M=\begin{bmatrix}1/2&1/101\\100/101&1/2\end{bmatrix},\quad\det M=9801/40804\ne0.\]

The exact measured response pair in our simulation is `[97/202, −1/101]`. Solving the linear system recovers the planted weights `[1, −2]` exactly.

For general positive `K_1,K_2,c_1,c_2`, the determinant is proportional to `(K_2−K_1)(c_2−c_1)` and becomes zero if the affinities or tested concentrations are identical. With unknown affinities, measurement error, or additional mechanisms, identifiability is more complicated. Separate receptor perturbations and biochemical measurements would be needed to establish the actual causal pathways.

### 6. A counterexample that prevents overclaiming

An arbitrary **single effective response law**, with feedback, can be defined to reproduce the exact same observed dose-response curve. Thus a rising-then-falling curve does not uniquely prove the existence of *two* receptors. It contradicts only the narrow one-receptor model with constant-sign efficacy and monotonic single-site occupancy.

Similarly, a zero net response at `c=9.8` does not mean the chemical has ceased interacting. The opposing active components cancel *at one measured endpoint*.

### 7. Relevance to sensory perception and consciousness

A measurable sensory effect can be modeled by combining the gain `g_0+Δg(c,z)` with a specified stimulus and measurement noise. For example, conditional on a positive gain and Gaussian noise, a two-class discrimination task could have `P(correct)=Φ(g/σ)`. This illustrates how chemical context might change **functional discrimination**, not the presence or quality of felt perception. Real biological pathways have additional complexity.

The testable hypothesis is that varying chemical concentration or receptor expression changes selected sensory or cognitive responses in ways that a receptor-blind model fails to predict. The necessary experiment would measure stimulus, receptor context, dose, response, time, and appropriate pharmacological/other selective interventions.

**The mathematical tests do not prove that any chemical causes consciousness, that consciousness is an independent physical plane, or that AI systems have biochemical feelings.** They supply a precise language for multi-channel regulation.

### 8. What was actually verified

`test_multiaspect_chemistry.py` executed **60,045 assertions** successfully. They include symbolic identities and derivatives, analytic crossing and maximum, two-dose coefficient recovery, receptor-pathway ablations, cellular context counterexamples, and 20,001-point numerical checks of the expected response sign and exact rational formulas. Numerous checks are related; they are not 60,045 independent biological experiments. No biological data were collected.

### 9. Next discriminating experiment

Test three candidate models on held-out data from an actual receptor-mediated assay:
1. One monotonic pathway with fixed efficacy.
2. Two opposing receptor pathways.
3. A single pathway with nonlinear feedback or adaptation.

Design distinct concentration interventions and receptor-specific perturbations, pre-register predictions, and compare their out-of-sample accuracy. Measure multiple outputs rather than relying only on a single net response. An improvement in predictions would support the selected mechanistic explanation **only under the controls and assumptions of that experiment**.

For UAD, the central outcome is a mathematical lesson: an entity can have many concurrent mechanisms, their net effect can disguise them, and **recovering the underlying aspects requires measurements and interventions chosen for identifiability**.