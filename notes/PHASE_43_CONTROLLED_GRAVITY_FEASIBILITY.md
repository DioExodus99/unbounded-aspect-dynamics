# Phase 43 — Controlled gravity-source perturbation (feasibility only)

**Status, December 2026:** Standard-physics numerical calculation and falsification proposal. **No laboratory experiment, observed anomaly, mind-driven spacetime effect, or UAD-specific physical law.**

## Research question

Can UAD consistently represent a *controlled, experimentally defined change in external spacetime-related observables* without confusing that representation with a mechanism for changing reality? We use a simple laboratory mass source whose predictions are entirely derived from established Newtonian gravity and the weak-field limit of general relativity.

## Geometry and assumptions

Model a stationary, compact, approximately spherical mass \(M=1000\ {\rm kg}\) with two measurement points along the same radial line, separated by \(0.1\ {\rm m}\). Both points must lie outside the source.

- **Position A:** source-to-sensor distances \(r_1=1.0\ {\rm m}\) and \(r_2=1.1\ {\rm m}\).
- **Position B:** relocate the same mass so the distances are \(r_1=3.0\ {\rm m}\) and \(r_2=3.1\ {\rm m}\).

The mass is *moved*, not switched off. Compare settled intervals only. The model omits Earth gravity, neighboring bodies, noise, source mass distribution errors, vibrations during motion, electromagnetic coupling, temperature and tides. A real lab must account for them.

Adopt \(G_N=6.67430\times10^{-11}\ {\rm m^3\,kg^{-1}\,s^{-2}}\) (2022 CODATA) and exact \(c=299792458\ {\rm m\,s^{-1}}\).

## Observable 1: source-induced acceleration difference

For an external spherical source, \(a(r)=G_NM/r^2\). The near-minus-far magnitude difference is

\[
d_a(r_1,r_2)=G_NM\left(r_1^{-2}-r_2^{-2}\right).
\]

**Predictions:**

| Modeled quantity | Value |
|---|---:|
| \(d_a(A)\) | \(1.1583495868\times10^{-8}\ {\rm m/s^2}=1.15835\ \mu{\rm Gal}\) |
| \(d_a(B)\) | \(4.7072759857\times10^{-10}\ {\rm m/s^2}=0.047073\ \mu{\rm Gal}\) |
| **Modulation \(d_a(A)-d_a(B)\)** | **\(1.1112768269\times10^{-8}\ {\rm m/s^2}=1.11128\ \mu{\rm Gal}\)** |

Here \(1\ \mu{\rm Gal}=10^{-8}\ {\rm m/s^2}\). This is a *model prediction for differential acceleration*, not a direct curvature measurement. A properly calibrated differential gravimeter or atom interferometer is a plausible type of apparatus to investigate the principle, but the exact setup remains unvalidated.

For a nominal \(5\sigma\) detection of that modulation, the **total combined** standard uncertainty would have to be no larger than approximately \(0.2223\ \mu{\rm Gal}\), under simplified Gaussian assumptions. Practical success is not established.

## Observable 2: gravitational frequency shift

For two stationary clocks in the weak exterior field of the same source,

\[
y(r_1,r_2)\simeq\frac{G_N M}{c^2}\left(r_1^{-1}-r_2^{-1}\right).
\]

A numerical stability check uses the exact static exterior Schwarzschild clock-rate formula

\[
d\tau/dt=\sqrt{1-\frac{2G_N M}{rc^2}}.
\]

The weak and exact descriptions agree to the calculated numerical precision. Their tiny differences are evaluated without catastrophic floating-point cancellation.

| Modeled quantity | Value |
|---|---:|
| \(y(A)\) | \(6.7510547901\times10^{-26}\) |
| \(y(B)\) | \(7.9851185689\times10^{-27}\) |
| Modulated frequency difference | \(5.9525429332\times10^{-26}\) |
| Proper-time difference over one 86,400 s coordinate day, position A | 5.833 zeptoseconds |

The published 2022 JILA clock study reported a \(7.6\times10^{-21}\) fractional-frequency uncertainty for a millimeter-scale redshift measurement. That number is approximately **112,575 times larger** than our \(y(A)\) value. This is an **illustrative scale comparison**, not an instrument-independent sensitivity threshold or a matched experimental prediction.

## Physical test strategy

The appropriate next experiment is therefore **a controlled differential-gravity measurement**, rather than a claim that human consciousness can bend spacetime or a proposal to resolve the tiny clock shift immediately.

An equipped laboratory would need to:

1. Pre-register the primary quantity \(d_a(A)-d_a(B)\), geometry, exclusions and systematic uncertainty budget.
2. Measure source mass, radii, positions and environmental gravity; randomize the near/far source order.
3. Record independent differential-gravity data after each source motion settles.
4. Use apparatus-motion controls to diagnose vibration, heating, magnetic effects and other artifacts.
5. Compare measurements against **standard Newtonian / GR predictions with measured source geometry**, not only the ideal numbers printed here.
6. Verify unexplained residuals with a second sensing method and independent replication.

Atom interferometry with movable source masses is **already established**, including a 2007 cesium gradiometer study measuring a field change when a known Pb source moved. A 2014 precision atom-interferometry study also evaluated systematic uncertainties. These are precedents for a known-gravity measurement, not prior evidence of UAD.

## What would count as a UAD prediction?

Phase 42 appended a geometric block \(\mathcal G=(g_{\mu\nu},T_{\mu\nu},\nabla_\mu)\) to the UAD research notation. The notation **still reproduces GR's existing predictions**; it supplies no distinct coupling.

We can define a diagnostic residual, but not call it a discovery:

\[
\epsilon_i=d_{a,i}^{\rm observed}-d_{a,i}^{\rm standard}.
\]

To make UAD more than bookkeeping, a future model must **predefine** a physically meaningful correction to stress-energy or field dynamics with units, covariance/conservation, and a quantitative observable not already predicted by GR. Only then would it be appropriate to investigate it experimentally. Unexplained instrument residuals do not automatically validate UAD.

**Consciousness is not manipulated or measured in this phase.** This study does not establish reality control, exotic warp drive construction, or any link between awareness and gravitational fields.

## Reproducibility

- Source: [Python 3 standard-library program](../reproducibility/phase43_lab_gravity_feasibility.py)
- Output: [numerical predictions JSON](../results/phase43_lab_gravity_feasibility.json)
- Self-test command: python reproducibility/phase43_lab_gravity_feasibility.py --self-test
- Result: **PASS**, checking zero mass, linear mass scaling, distance decay, exact/weak-field agreement, invalid inputs and an Earth clock-rate sanity check.

## Sources and references

1. [NIST CODATA recommended fundamental constants](https://physics.nist.gov/cuu/Constants/).
2. [NIST JILA gravity redshift at millimeter scale](https://www.nist.gov/news-events/news/2022/02/jila-atomic-clocks-measure-einsteins-general-relativity-millimeter-scale), 2022.
3. [Bothwell et al., Nature 602, 420–424](https://www.nature.com/articles/s41586-021-04349-7), 2022.
4. [Fixler et al., Science 315, 74–77](https://pubmed.ncbi.nlm.nih.gov/17204644/), 2007.
5. [Atom-interferometric determination of G and systematic uncertainty review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4173270/), 2014.
6. [Bobrick and Martire, physical warp drives](https://doi.org/10.1088/1361-6382/abdf6e), 2021, for distinct, highly constrained engineered-metric discussions.
