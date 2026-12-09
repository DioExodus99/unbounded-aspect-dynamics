# Reproduce phases 16159–17158

The protocol commit is ae179eebac161839a275dbb54cb071e355268a32. The code uses Python 3, NumPy and SciPy (run with NumPy 2.3.5 and SciPy 1.17.0), and Git for retrieving the open event tables. From the repository root, use an empty or dedicated data folder. The fetch option checks out the necessary files in its two dataset clones.

```sh
python -m pip install numpy==2.3.5 scipy==1.17.0
python reproducibility/kinetics_visibility/run.py /tmp/uad-events /tmp/uad-results --fetch
python reproducibility/kinetics_visibility/verify.py /tmp/uad-results
diff -ru results/kinetics_visibility /tmp/uad-results
```

## Sources and clocks

The two Git snapshots are [ds006171](https://github.com/OpenNeuroDatasets/ds006171/tree/6e95574c171bed376b9e1c0c1507a7bd556a787c) and [ds005273](https://github.com/OpenNeuroDatasets/ds005273/tree/b77f33dbfd9bcc9612d38bbc0a2abe49cc917f7b). Every input is checked against its Git blob and listed with a SHA-256 digest in the [file manifest](../../results/kinetics_visibility/input_files.tsv). The [report](../../notes/KINETICS_VISIBILITY_16159_17158.md) links the exact task code and the acoustic Table 2. The molecular-dynamics durations and previous dielectric estimates in the discussion are literature comparisons and never enter training or scoring.

For each published continuous-time rate set, let Q be the generator restricted to D, S and C, with the transition to free ions removed from the off-diagonal but counted in the D exit rate. If e selects the initial state, survival until the first visit to F is eᵀ exp(tQ) 1. The mean is eᵀ (−Q)⁻¹ 1. The time to first exit from state i is exponential with mean −1/Qᵢᵢ. We generate the joint inspection counts by a single multinomial draw over the six exit intervals plus the surviving tail. This is equivalent to inspecting 256 independent model lifetimes at those times. One phase uses its integer phase number as its random seed. SHA-256 ranks the human trial identifiers and verifies data integrity.

## Geometry and forecasting

For survival probability p, the square-root probability point is (√(1−p), √p) and its angle is θ(p) = arcsin √p. Fit the same single-exponential survival candidate q(t) at six times. Ordinary loss is the sum of (p−q)² and spherical loss is the sum of (θ(p)−θ(q))². The true mean of a multistate first-passage distribution can differ from the single-exponential fit. An unresolved fit has a blank estimate, a blank fold error and success zero.

For human forecasts, the ordinary method equally averages the smoothed probabilities of other participants with data for the relevant condition. The sphere equally averages their angles and converts back with sin². A third forecast uses a participant-weighted ordinary mean without condition. A blank label means the recorded trial was ineligible for scoring, even when a response marker was present. Predictions remain archived for those rows. For ds006171 the trial identifier is the BIDS trial number. For ds005273 it is the one-based ordinal of marker 10 before experimental filtering.

The UAD dual numerical equivalency map for two dimensionless numbers a and b is (2a, 2b, a²+b²−1)/(1+a²+b²). Its inverse is (x/(1−z), y/(1−z)). The columns dne_a through dne_z retain input and output values. For chemistry, a and b are the first and last observed survival fractions. For visibility they are the two condition-aware forecasts. The display is supplementary and does not contribute additional measurements to either fit.

## Outputs

- [phases.tsv](../../results/kinetics_visibility/phases.tsv) holds one numbered record per simulated cohort or selected trial.
- [chemistry_summary.tsv](../../results/kinetics_visibility/chemistry_summary.tsv) scores cohorts on all denominators. The table also reports median fold error among resolved fits.
- [published_rate_clocks.tsv](../../results/kinetics_visibility/published_rate_clocks.tsv) gives transition rates in ns⁻¹ and model mean times in ns.
- [visibility_summary.tsv](../../results/kinetics_visibility/visibility_summary.tsv) gives scored outcomes and Brier scores by condition.
- [event_audit.tsv](../../results/kinetics_visibility/event_audit.tsv) covers all eligible trials before hash selection. Blank count cells represent zero for the corresponding category.
- [questions.tsv.gz](../../results/kinetics_visibility/questions.tsv.gz) contains seven questions and answers per phase.
- [SHA256SUMS](../../results/kinetics_visibility/SHA256SUMS) covers all generated research tables.

The verifier independently checks the chemistry by conditioning on the next transition. If h is the mean time to reach D from S including returns through C, h=(1+k_SC/k_CS)/k_SD. Then t_D=(1+k_DS h)/k_DF and t_S=h+t_D. It also checks per-trial scores, numerical inversion of the spherical display and the phase and question inventories.
