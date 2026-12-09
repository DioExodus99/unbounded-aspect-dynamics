# Reproduce phases 15159–16158

Run from the repository root with Python 3.12, NumPy 2.3.5, SciPy 1.17.0, pandas 2.2.3 and Matplotlib 3.10.8. All inputs for the computations are in this repository. The DOI links lead to the original papers. Results contain newly generated spectra and figures, source-linked selected numerical inputs and derived calculations.

```sh
out=$(mktemp -d)
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python reproducibility/pair_lifetime/run.py --out "$out"
python reproducibility/pair_lifetime/papers.py --out "$out"
python reproducibility/pair_lifetime/plot.py --out "$out"
python reproducibility/pair_lifetime/verify.py --out "$out"
(cd "$out" && sha256sum -c /absolute/path/to/repository/results/pair_lifetime/SHA256SUMS)
```

## Paper provenance and units

- [Barthel, Hetzenauer and Buchner 1992](https://doi.org/10.1002/bbpc.19920961015), pp. 1428 and 1431, Tables 3 and 5. source_aqueous.tsv uses solvent-shared pair fits and the CHS convention for sodium sulfate. Concentration in mol/L, K in L/mol, k_on converted from L mol⁻¹ s⁻¹ to L mol⁻¹ ns⁻¹. Source plus/minus entries are preserved. Covariance across inputs is unavailable. The alternative K ranges in papers.py are the minima and maxima of the literature values listed in Table 3. They are a post-design sensitivity check. They need not refer to the same operational definition of a pair.
- [Buchner and Barthel 1995](https://doi.org/10.1016/0167-7322(95)92021-3), pp. 64–66, Eq. 30, Fig. 3 and Table 1. source_systems.tsv records five entries with numerically reported rotational times. Use the constant-rotation rows for the two aqueous systems when generating spectra. The empirical aqueous cross-check instead uses the corresponding viscosity-dependent dissociation estimates. Multiplying the Table 1 dissociation column by 0.01 converts its numerical entries to ns⁻¹. The label L = 1/k_off assumes a first-order, memoryless breakup and a single pair definition. Repeated encounters after breakup are separate.
- figure3_markers.tsv contains manual centers of filled markers (Bu4NBr) and open markers (NaClO4 in DMF). To reproduce the coordinate system, use PDF page 11, printed page 65, and render crop (135,74,375,289) in PDF points with a top-left origin at 3× resolution. Pixels (76,497), (549,499), (74,157) correspond to plotted (0,5), (1,5), (0,15), respectively. The horizontal axis is the concentration of **one** free ion species in each symmetrical electrolyte. Multiply by two for the sum in Eq. 30. The vertical axis in units of 10⁹/s is numerically ns⁻¹. One thousand seeded uniform ±2-pixel perturbations of the marker centers assess coordinate-reading sensitivity conditional on the calibration. The two series contain only four visible markers each. Leave-one-out errors concern measured relaxation, with K provided in all fits for the physical constraints.

## Simulation and estimators

The 48 synthetic loss frequencies span 0.95–89 GHz. At each true dielectric time t in ns, u = 2πft. The solvent-subtracted loss is A u/(1+u²) + B/f. We set A=1 and select B so that conductive loss at the true pair peak is either 0, 1 or 30 times the pair peak height A/2. Equivalent real-unit conductivity is proportional to B. These are illustrative signal ratios. Noise standard deviation at each frequency is 0.02 × max(true loss, 0.05) in nonideal cases. A case with an erroneous K shares the same spectra as its moderate-masking reference. Ten truth draws per salt share their kinetic parameters across concentration spans. Each salt, draw and span uses common noise across noisy scenarios.

Each measured spectrum is fitted independently. Search dielectric times from 0.002 to 10 ns on a log grid of 321 points, then refine an interior optimum on the bracketing interval. At every time, minimize weighted squared loss with two nonnegative amplitudes. The fitting weights use 1/max(|observed loss|, 0.05). A grid-edge solution or pair amplitude no greater than 10⁻⁸ flags the spectrum. If any of a phase's six spectra is flagged, both methods abstain for scoring. A regular interior estimate can still be inaccurate.

For free concentration sums xⱼ and recovered rates rⱼ, define zⱼ = (xⱼ − mean(x))/span(x), pⱼ = rⱼ/Σr and qⱼ(g) = (1+g zⱼ)/n. The allowable interval is 0 ≤ g ≤ span(x)/(mean(x)+1/K). This guarantees nonnegative formation and rotation rates. Ordinary fitting minimizes Σ(pⱼ−qⱼ)², equivalent here to constrained least squares on the raw rates. Spherical fitting maximizes Σ√(pⱼqⱼ), minimizing the angle between the two square-root profiles. Both retain Σr; both decode k_on = g mean(r)/span(x), k_off = k_on/K. Either endpoint of the physical interval is marked unresolved, including the infinite lifetime at zero slope. A fit at the upper endpoint can have a finite numeric lifetime but implies zero rotation rate. The naive single-time comparator always returns its lowest-concentration fitted dielectric time.

The two UAD readings are mean rate a in units of 1/ns and dimensionless profile slope b = g. Encode them with the [project's sphere map](../../notes/PHASE_1353_SPHERICAL_DNE.md), S(a,b) = (2a,2b,a²+b²−1)/(1+a²+b²). Projecting back recovers the original readings. This chart is distinct from the square-root profile sphere used in the fit. Its purpose here is to preserve scale and shape in a single reversible representation.

Simulations use five salts/solvents as parameter anchors, six concentrations, and ten synthetic kinetic draws per salt. The controlled departures from constant rotation and the masking ratios are modeling choices. Finite instrument bandwidth, overlapping solvent responses, activities and multiple associated species can change real-data performance. Paper-derived conditional lifetimes and simulation recovery must be interpreted separately.

## Release files

| File | Contents |
|---|---|
| phases.tsv, summary.tsv, primary.tsv | Phase-level estimates, truth, abstentions, decision flags, two DNE readings and aggregate summaries |
| spectra_*.npz | The original simulated observations. Each file has a (200,6,48) loss array, the corresponding phase IDs and the shared frequency grid in GHz |
| relaxation_fits.tsv | 6,000 fitted apparent dielectric times, amplitudes, conductivity coefficients and boundary flags |
| same_signal.tsv | 200 pairs of indistinguishable constant-rotation signals with different breakup times |
| aqueous_check.tsv, figure3_points.tsv, figure3_fits.tsv, figure3_holdout.tsv | Source cross-checks, calibration and digitization sensitivity, and every held-out rate forecast |
| questions.tsv.gz, recovery.png, SHA256SUMS | Seven phase-specific questions and answers each, comparison figure and SHA-256 checksums |

verify.py cross-checks spectral fits using SciPy's nonnegative least-squares solver on a distinct time grid, tests the angular fits against direct minimization, checks ordinary slopes and source conversions, and verifies the non-identifiability pairs. [Research report](../../notes/ION_PAIR_LIFETIMES_15159_16158.md) · [Fixed comparison design](PROTOCOL.md)
