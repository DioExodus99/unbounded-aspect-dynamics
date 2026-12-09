# Reproduce the matched-start hydration study

Run in a clean shell from the repository root with Python 3.12. The original environment used NumPy 2.3.5, SciPy 1.17.0, MDTraj 1.11.2 and OpenMM 8.6.1. Replaying the archived production data requires the first three packages. Generating new trajectories additionally requires OpenMM.

```bash
python -m pip install numpy==2.3.5 scipy==1.17.0 mdtraj==1.11.2
sha256sum -c reproducibility/matched_water/trajectory.sha256
python reproducibility/matched_water/design.py
python reproducibility/matched_water/extract_cases.py
python reproducibility/matched_water/evaluate.py
python reproducibility/matched_water/audit.py
git diff --exit-code -- reproducibility/matched_water/registered.tsv.gz results/matched_water
```

The audit separately evaluates periodic coordinate membership at seven specified starts per seed and all five sodium ions in both regions, including late origins with truncated horizons. An independently implemented estimator rechecks all 4,000 check values and both frozen models. It computes the sphere midpoint as a normalized vector sum and ranks by direct pair enumeration. The scored ledger can be regenerated from 1,604 complete coordinate snapshots across the four runs.

For a new simulation realization use an empty output directory. Give each of the four seeds its own invocation. The option below keeps the published inputs available for comparison. Floating-point libraries, hardware and engine versions can change stochastic trajectories.

```bash
python -m pip install openmm==8.6.1
export OPENMM_CPU_THREADS=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONHASHSEED=0
for seed in 32173 32373 32573 32773
do
    python reproducibility/matched_water/simulate.py "$seed" --output replay_trajectories
done
```

## Files and units

The XTC chunks in each seed directory contain every atom, packed in the MDTraj default XTC encoding. Each setup.json lists zero-based indices for Na, Cl, and water oxygen. Water hydrogens immediately follow their oxygen. Each run has 248 waters and five NaCl pairs in 8 nm³, about 1.04 mol/L after rounding ion numbers. XTC times in ps start at the end of warm-up. Steps are relative to that origin. The final chunk has one frame.

Each gzipped tab-separated cases file has one row per original water, ion, integer-ps origin and region. For features, low-to-high bits mean outer distance, facing chloride, outward water bisector, oxygen neighbor, and O–H tilt. Event columns use bits in increasing horizon order (1, 2, 5, 10, 50 ps). Only read bits for which origin + horizon ≤100 ps. Missing horizons are stored as zero and excluded from every analysis. The coarse_return column compares intermediate 10-ps snapshots aligned to the origin. The 50-ps comparison conditions on presence of the same original water at both ends. Counts represent water-origin observations and can include the same molecule multiple times.

The scripts import the previous release’s numerical estimator and backward-compatible TSV routines. The frozen models are reconstructed only from the archived first half of the prior NavMs sodium inputs. The per-seed fit for each numbered question excludes the entire scored run.

[Registered design and thresholds](PROTOCOL.md) · [Phase results](../../results/matched_water/README.md) · [OpenMM force field documentation](https://docs.openmm.org/latest/userguide/application/02_running_sims.html) · [Joung and Cheatham, ion parameters](https://doi.org/10.1021/jp8001614) · [Jorgensen et al., water model](https://doi.org/10.1063/1.445869)
