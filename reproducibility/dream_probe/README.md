# Reproduce phases 14159–15158

The feature table bundled with this repository is sufficient to rerun every forecast. The original EDF data are available from the two study deposits. The release used Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0 and Matplotlib 3.10.8.

```sh
out=$(mktemp -d)
export OPENBLAS_NUM_THREADS=1
python reproducibility/dream_probe/score.py --out "$out"
python reproducibility/dream_probe/perspectives.py --out "$out"
python reproducibility/dream_probe/plot.py --out "$out"
python reproducibility/dream_probe/verify.py --out "$out"
```

To rebuild from original signals, download [Turku v1](https://ndownloader.figshare.com/files/41108117) and [Oudiette/Lacaux v1](https://ndownloader.figshare.com/files/39472774). Extract the Turku 7z file with 7-Zip. Give prepare.py the path to each original archive and the Turku extraction directory. No report narratives are used. The preparer checks the complete archives against the SHA-256 digests in code. It also records a digest over Records.csv and the sequence of used EDF file digests and a separate digest for each source protocol. [Archive and derived-input fingerprints](../../results/dream_probe/sources.tsv)

```sh
python reproducibility/dream_probe/prepare.py /path/oudiette.zip /path/turku.7z /path/turku-extracted --out "$out"
python reproducibility/dream_probe/score.py --source "$out" --out "$out"
python reproducibility/dream_probe/perspectives.py --out "$out"
python reproducibility/dream_probe/plot.py --source "$out" --out "$out"
python reproducibility/dream_probe/verify.py --source "$out" --out "$out"
```

## Methods

- Use O1, C3 and the left eye channel provided in each archive. Oudiette/Lacaux uses EOG G and Turku uses EOG-HL. Montage, eye channel, stage and elicitation differences are potential sources of domain shift. The prior UAD spectral extractor checks for flat segments and estimates Welch power on 2-second detrended segments with 50% overlap. Slow is [1,4) Hz and alpha is [8,13) Hz, each divided by [1,25) Hz power. Remaining power is the third fraction. Missing labels and incomplete waveforms receive zero scoring weight. Phase records cover all window lengths on a common complete-case sample.
- For each configuration, estimate one stage/eye probability vector and one vector in each scalp geometry. Use squared Euclidean distance for the eye slow/alpha mean vector and, separately, for the combined O1/C3 vector. For the sphere, place each single-window composition on the positive unit sphere using its elementwise square root before taking means and changes. The mean and change summaries themselves can have other lengths. Divide each distance block by its median positive pairwise squared distance in the training sample. A constant training block contributes zero. Stage mismatch contributes one. Let D be the sum of included scaled distances and the stage penalty, and K = exp(−D/2).
- For training labels yᵢ, weights wᵢ (summing to the number of training episodes) and class k, form the training prior πₖ = (Σ wᵢ 1[yᵢ=k] + 0.5)/(Σ wᵢ + 1.5). The forecast for a held-out record is (πₖ + Σ Kᵢ wᵢ 1[yᵢ=k])/(1 + Σ Kᵢ wᵢ). The frequency baseline uses π. All distance scales, weights and priors are computed without the held-out study or participant. Scalp comparisons share the same baseline predictors, smoothing and training folds. The two cohorts have disjoint stage support, so external transfer cannot identify within-stage effects across sites.
- A single distribution (p₀,p₁,p₂) supplies the five scored predictions as p₁+p₂, p₂, p₁/(p₀+p₁), p₂/(p₁+p₂), and the full vector. Restrict conditional scores to observed categories {0,1} or {1,2}. Use squared error for binary outcomes and sum of all three squared errors for the vector. Average episode losses within person before averaging people. Training and evaluation weights serve different roles. A score is a probability error, so differences should not be interpreted as changes in the percentage correct.
- Bootstrap 5,000 paired samples of target participants for the primary configuration. Use seed 1415915158 and keep fitted forecasts fixed. The other grid cells are descriptive with no multiplicity adjustment. The phase count tracks comparisons across reused recordings. Lower and upper masking bounds take, per unresolved record, the lesser or greater paired loss difference over its two common labels before participant-weighted aggregation.
- The DNE chart uses S(a,b) = (2a,2b,a²+b²−1)/(1+a²+b²) for any-report and recalled-content rates. The chart angle measures separation between two group-level pairs at the declared scale. Conditional forecasts and identification bounds use the original probability units.

## Released files

| File | Contents |
|---|---|
| inventory.tsv and features.tsv.gz | All 380 metadata records with eligibility and all matched, derived band fractions. Episode and person numbers are study-local. |
| phases.tsv | 1,000 numbered comparisons including all four Brier scores and the primary paired differences and intervals. NA interval fields indicate descriptive grid cells. |
| forecasts_*_*.tsv.gz | One ledger for each cohort/training regime. Each first_phase links to five consecutive endpoints. The four files contain 36,800 rows in total, each with all four three-category forecasts. |
| mask_reveal.tsv and dne.tsv | Four masked-versus-revealed comparisons and all primary-configuration dual readings. |
| questions.tsv.gz and primary.png | Seven questions and answers per phase and the primary comparison figure. |
| sources.tsv and SHA256SUMS | Source fingerprints and published-file checksums. |

The verifier reconstructs all 4,000 phase-level scores from the rounded released probabilities. It independently computes individual primary forecasts with explicit training exclusions in each target/regime, enumerates all 2,048 Finnish label assignments in each regime and checks sphere inversion. The archive-matching exception was recorded [before scoring](SOURCE_MATCH.md). [Study report](../../notes/DREAM_PROBE_14159_15158.md) · [Frozen design](PROTOCOL.md)
