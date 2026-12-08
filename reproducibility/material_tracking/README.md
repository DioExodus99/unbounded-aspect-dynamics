# Reproduce phase 7055

Run from the repository root with Python, NumPy, SciPy, Matplotlib and openpyxl. The script imports the original DNE projection already used for axon angles. Its input is the seven published fractions transcribed in gal_figure1e.tsv. All remaining observations are simulated and regenerated from fixed random seeds.

```sh
OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python reproducibility/material_tracking/run.py --out /tmp/uad-track-rebuild
OPENBLAS_NUM_THREADS=1 python reproducibility/material_tracking/verify.py /tmp/uad-track-rebuild
diff -rq results/material_tracking /tmp/uad-track-rebuild
```

The environment used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and openpyxl 3.1.5. The PNG can differ with the plotting environment and installed fonts. The verifier independently evaluates all primary accuracy and online-error comparisons using alternative forms of the geodesic and likelihood equations. It also rechecks all adaptation results, data checksums, source percentages and the identity counterexample.

**Source.** Assaf Gal and colleagues, *Trace-Element Incorporation into Intracellular Pools Uncovers Calcium-Pathways in a Coccolithophore*, Advanced Science (2017), Figure 1E. The values were transcribed from the printed experimental labels, omitting the two laboratory reference spectra. The source PDF was visually checked. Its SHA-256 is d6c0a2e4a9924f87986cf1fc1b6ececcff8b183c2f4c8158caa994deda55342b. [Article](https://doi.org/10.1002/advs.201700088) · [Source PDF](https://pure.mpg.de/rest/items/item_2463470_9/component/file_2503176/content)

The primary archive **observations.npz** stores a single uint8 array called counts. Axes are true shape (nominal, weaker and delayed), compartment fidelity (0, 0.5, 1), history (persistent, onsets 3, 6, 9, 12), replicate (0–127), tick (0–17), depth (4, 16, 64) and compartment (core, surface, fluid). Depths are nested random draws. The primary experiment has 3,840 distinct simulated trajectories before reuse across depth, schedule and method. Each of 72 analysis settings contains 640 histories scored by each of four methods. Per-tick online error is the mean across those 640 histories. Adaptation counts use fresh seeds and axes (four test shapes, five histories, 256 replicates, 18 ticks, three compartments), with 16 readings per tick. Test shapes are ordered by increasing amplitude and, within each amplitude, by extra duration. False alarms in adaptation.tsv are conditional on a true persistent history. Ties receive fractional credit. Probability-sphere outputs use the square-root probability representation already documented in the project. [Earlier method](../../notes/REFINING_DNE_2455_3454.md)

[Study specification](PROTOCOL.md) · [Adaptive follow-up](ADAPTATION.md) · [Findings](../../notes/PHASE_7055_MATERIAL_TRACKING.md) · [Result checksums](../../results/material_tracking/SHA256SUMS)
