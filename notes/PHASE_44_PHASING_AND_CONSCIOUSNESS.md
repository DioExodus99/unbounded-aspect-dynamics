# Phase 44 — Phasing, neural coordination, and what consciousness research can actually test

**Date:** 2026-12-06  
**Status:** Literature-based hypothesis comparison + deterministic mathematical counterexamples. **No new neural recording analyzed, no human experiment, no physically observed tunneling, and no demonstrated origin of phenomenal consciousness.**

## 0. What does “phasing” mean?

The word refers to distinct phenomena which must not be conflated:

1. **Neural oscillatory phase** \(\phi(t)\): the position within a rhythmic cycle of electrical brain activity, and *phase synchronization* between regions.
2. **Quantum phase and tunneling:** complex quantum amplitudes and their interference or penetration of carefully defined potential barriers.
3. **Science-fiction solid-matter “phasing”:** a body passing through a wall without disruption. No supported physiological or engineered mechanism follows from either 1 or 2.

The user’s central physical question is **how a system's organization is associated with subjective experience at all**, not merely whether a report of awareness exists. Established brain-phase findings constrain mechanisms of perception and access but do not yet solve that explanatory problem.

## 1. Evidence before UAD

### Prestimulus phase can predict perceptual reports

Mathewson and colleagues (2009) reported that **posterior alpha EEG phase before a near-threshold stimulus predicted visual detection**, while also relating to stimulus-evoked activity. This demonstrates an experimentally testable link between ongoing neural cycle timing, excitability, and whether a participant reports seeing a target. It does **not** establish that alpha phase produces phenomenal experience.

Source: https://doi.org/10.1523/JNEUROSCI.3963-08.2009

### Synchrony alone is not consciousness

A 2025 intracranial EEG study with 73 propofol-anesthetized patients reported **increased functional connectivity in unconscious states**, accompanied by reduced overall complexity and efficiency. Other studies report different *frequency- and region-specific* changes. Thus "more synchronization always means more consciousness" is not supported.

Sources:
- Choe et al. 2025: https://doi.org/10.1097/ALN.0000000000005479
- Li et al. 2026: https://doi.org/10.1016/j.xcrm.2025.102581
- Casali et al. 2013, perturbational complexity under altered consciousness: https://doi.org/10.1126/scitranslmed.3006294

### Sensor synchrony can be spurious

Volume conduction, common reference, shared input, noise and trial-count bias can make EEG channels appear phase-locked despite no evidence of direct interaction. Vinck and colleagues (2011) developed weighted/debiased phase-lag indices addressing some of these issues. These metrics remain **correlational** and can miss genuine zero-lag interactions.

Source: https://doi.org/10.1016/j.neuroimage.2011.01.055

## 2. What UAD can calculate

For \(N\) phases \(\phi_j(t)\), one possible coherence descriptor is the established Kuramoto order parameter:

\[
r(t)=\left|\frac{1}{N}\sum_{j=1}^{N}e^{i\phi_j(t)}\right|,\quad 0\leq r(t)\leq 1.
\]

For two sources with phase differences \(\Delta\phi(t)\), the established phase-locking value is:

\[
\operatorname{PLV}=\left|\frac{1}{T}\sum_{t=1}^{T}e^{i\Delta\phi(t)}\right|.
\]

The weighted phase-lag index in a simplified equal-amplitude cross-spectral setting is:

\[
\operatorname{wPLI}_{\rm toy}=
\frac{|\mathbb E[\sin(\Delta\phi)]|}
{\mathbb E[|\sin(\Delta\phi)|]},
\]

provided the denominator is nonzero. In real EEG the weighting uses imaginary cross-spectral terms; this formula is a **toy reduction, not a validated EEG estimator**.

### Exact counterexamples

A system with four phases \((0,0,0,0)\) has **\(r=1\)**. A system with phases \((0,\pi/2,\pi,3\pi/2)\) has **\(r=0\)**. Nothing in these values assigns subjective experience.

If two sensor time series measure **one identical oscillating source**, \(\Delta\phi(t)=0\) and **PLV = 1**, although there need not be two neural sources connected to one another. For this exact zero-lag example, the toy wPLI has denominator zero and is **undefined**, not proof of absent connectivity.

A fixed nonzero phase lag gives **PLV = 1 and toy wPLI = 1**, but can still be produced by delays from a common driver. These measurements are not sufficient to establish direction of influence or cause.

**All numerical checks are deterministic mathematical examples, not human EEG measurements.** See [script](../reproducibility/phase44_phasing_counterexamples.py) and [output](../results/phase44_phasing_counterexamples.json).

## 3. The proposed UAD interface (not a new law)

Extend the UAD verification record with a **neural-phase aspect** derived from actual, measured voltage histories:

\[
\Xi^{\langle V\rangle}_{44}=
\langle X,\mathcal P,H,M,N,E,K,Q_{\rm optional},
\Phi_{\rm EEG},C_{\Phi},R,\chi_?\rangle.
\]

- \(\Phi_{\rm EEG}\): explicitly defined band-limited phase, estimation method and uncertainty.
- \(C_\Phi\): temporal phase relationships across independently justified sensors/sources, with volume-conduction controls.
- \(R\): visible/unseen perceptual report or other *observable proxy*, not direct access to subjective experience.
- \(\chi_?\): phenomenal aspect remains **unmeasured**.
- \(K\): a causal relationship must be supported by an intervention; a high PLV or wPLI alone cannot populate it.
- \(V\): source, calibration, signal quality, uncertainty, and whether the phase variable is observed, derived, or unvalidated.

**Information-theoretic constraint:** If \(\Phi_{\rm EEG}=f(H_{\rm EEG})\) is fully computed from an observed EEG history \(H_{\rm EEG}\), then by the data-processing inequality,

\[
I(Y;\Phi_{\rm EEG})\leq I(Y;H_{\rm EEG}).
\]

Thus phase features can offer **more efficient finite-data modeling** or interpretable summaries but **cannot add information beyond the complete same history**. A full-history model given equivalent inputs is a mandatory comparator. Merely re-encoding phase in UAD notation cannot establish a novel fundamental physical law.

## 4. Next empirical phase test: conscious perception

**Target dataset:** OpenNeuro ds005273 (NEMAR on005273), the same public seen/unseen EEG study used in Phases 40–41. The public event-code audit has been performed, but raw waveform analysis has **not** been completed.

### Proposed hypothesis

**H1 (testable):** Posterior **prestimulus alpha phase** adds predictive utility for present-stimulus seen/unseen reports beyond stimulus strength, participant, task, alpha power, history/drift, stimulus orientation, and appropriate conventional EEG-history baselines. This is a prediction about **reports**, not the intrinsic nature of \(\chi_?\).

Circular covariates must be modeled using sine and cosine:

\[
\operatorname{logit}P(Y=1)
=\beta_0+\beta_s\sin\phi+\beta_c\cos\phi
+\beta_p\log(P_\alpha+\epsilon)+\gamma^\top Z.
\]

Here \(Z\) contains prespecified nuisance factors and \(\phi\) is extracted with an **explicit time window and causal/edge-aware signal-processing method**. Do not use poststimulus data to estimate a “prestimulus” phase or leak unseen trial outcomes through filtering. First verify an identifiable alpha spectral component rather than assigning a meaningless phase to a nonoscillatory signal.

**H2 (exploratory):** Additional lag-sensitive network features might improve generalization or interpretability, but only when phase-lag metrics are accompanied by controls for common-source coupling, power, sample size and amplitude. Direction or causation cannot be inferred from sensor phase alone.

### Essential adversarial tests

- Report a matched full-history baseline with the **same information access**; UAD may at most improve generalization/efficiency through inductive bias.
- Perform participant-held-out evaluation with predeclared splits and preserve the Phase 40–41 audit's exclusions and its held-out test cohort. **Phase 44 is exploratory and cannot silently become part of the already frozen confirmatory protocol.** A separate preregistered dataset is preferable for confirmation.
- Test orientation, timing, contrast, spectral power, noise and recording reference as confounders; add equal-trial-count checks and phase-randomized/surrogate controls.
- Check the distinction between detection, forced-choice discrimination, report confidence, motor-response timing, and no-report or dream-report conditions where possible.
- Reject a generic "phase causes consciousness" claim if the marker is equally common in well-characterized unconscious states, is reproducible by a common driver, or does not beat fair conventional comparators.
- Even if phase predicts reporting and selective stimulation changes detection, this does **not** alone identify the cause of phenomenal experience.

**Data access blocker:** no full participant EEG waveforms were downloaded or analyzed in this phase. Existing phase results remain synthetic and literature-based.

## 5. The other meaning: “phasing through solid matter”

Quantum tunneling is a real phenomenon for well-described microscopic particles. For a single nonrelativistic particle incident on a rectangular potential barrier of width \(L\) and energy deficit \(\Delta E=V-E>0\), the leading exponential WKB factor is

\[
T_{\rm exp}\approx\exp\left(-\frac{2L\sqrt{2m\Delta E}}{\hbar}\right).
\]

This **exponential alone is not a complete, exact transmission probability**; prefactors and boundary conditions matter.

Illustrative mathematical cases:

- **Electron:** \(L=1\,\mathrm{nm},\Delta E=1\,\mathrm{eV}\). The leading exponent is **10.2463** and the exponential factor is about **\(3.55\times10^{-5}\)**. An exact transmission coefficient requires the specified incident energy, barrier shape and prefactors.
- **Artificial massive single-particle extrapolation:** \(m=1\ \mathrm{kg},L=0.1\ \mathrm{m},\Delta E=1\ \mathrm J\). The exponent is approximately **\(2.68\times10^{33}\)**, giving \(\log_{10}T_{\rm exp}\approx-1.16\times10^{33}\). This is **not a physically valid model of a person or an intact macroscopic object**; macroscopic bodies are many interacting particles, with environmental decoherence, electrical interactions and material constraints.

The calculation demonstrates why quantum tunneling of microscopic particles cannot be casually scaled into a person passing through a wall. Adjusting neural oscillatory phase does not remove atomic interactions, material exclusion or constraints on chemistry. No UAD evidence establishes solid-matter phasing.

Reference: OpenStax, [The Quantum Tunneling of Particles through Potential Barriers](https://openstax.org/books/university-physics-volume-3/pages/7-6-the-quantum-tunneling-of-particles-through-potential-barriers).

## 6. Scientific conclusion

**SUPPORTED:** Phase timing matters in some visual detection tasks; anesthesia-associated consciousness changes involve frequency- and region-specific connectivity/complexity changes; quantum tunneling exists for appropriately prepared physical systems.

**CONSISTENT WITH UAD:** Temporal histories and phase features can be represented as measurable aspects with explicit checks and conventional comparator models. The form of the representation is established mathematics, not new physics.

**NOT ESTABLISHED:** That one phase/synchrony variable is sufficient or necessary for consciousness; that phase coordination explains why neural processing is experienced; that human thoughts collapse quantum states or enable passage through matter.

**Most valuable next experiment:** Reanalyze actual, existing human EEG waveforms with frozen seen/unseen labels, adversarial phase controls, and independent validation. Then ask which *causal intervention*, if any, changes reported perception beyond established attention/excitability models.

## Sources (original scholarly literature)

1. Mathewson et al. (2009), prestimulus alpha phase and visual detection. https://doi.org/10.1523/JNEUROSCI.3963-08.2009
2. Vinck et al. (2011), debiased phase-lag connectivity and volume conduction. https://doi.org/10.1016/j.neuroimage.2011.01.055
3. Choe et al. (2025), connectivity during propofol-induced unconsciousness. https://doi.org/10.1097/ALN.0000000000005479
4. Li et al. (2026), parietal/occipital alpha connectivity during propofol anesthesia. https://doi.org/10.1016/j.xcrm.2025.102581
5. Casali et al. (2013), perturbational complexity in wake, sleep and anesthesia. https://doi.org/10.1126/scitranslmed.3006294
6. OpenStax, quantum tunneling in a finite potential barrier. https://openstax.org/books/university-physics-volume-3/pages/7-6-the-quantum-tunneling-of-particles-through-potential-barriers

Research assembled with AI assistance; not peer reviewed. Neither experimental collaborators nor outside reviewers have endorsed the claims.
