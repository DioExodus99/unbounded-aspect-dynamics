# Reproduce phases 14059–14158

From the repository root, Python 3.12 with NumPy, pandas and Matplotlib can recreate the phase tables and figure. The analysis reads the frozen report table and forecasts already in the repository. It checks their SHA-256 digests before use. The files are small enough to reproduce on a laptop.

```sh
python reproducibility/dream_coding/run.py --out /tmp/uad-dream-coding
python reproducibility/dream_coding/verify.py --out /tmp/uad-dream-coding
python reproducibility/dream_coding/plot.py --out /tmp/uad-dream-coding
diff -qr results/dream_coding /tmp/uad-dream-coding
```

For optional verification against raw sources, download the original [Zhang/Wamsley archive](https://ndownloader.figshare.com/files/39504757) and [Oudiette/Lacaux archive](https://ndownloader.figshare.com/files/39472774) as zhang.zip and oudiette.zip. Pass their directory to verify.py using `--archives`. This verifies both archive and protocol-file hashes and compares participant counts and stage-by-report counts to Records.csv. The original extraction and model-fitting code are in the [prior reproduction guide](../ion_action/README.md). The release used Python 3.12, NumPy 2.3.5, pandas 2.2.3 and Matplotlib 3.10.8. Rendering can vary with fonts or library version.

## Statistical definitions

The target cohort is always held out of fitting. Record-level content scoring uses the published detail forecasts. For the hypothetical experience question, only the any forecasts trained on Oudiette/Lacaux have a training label that distinguishes the three categories. The five views are late, mean, mean plus unsigned change, mean plus signed change, and signed change with order reversed in the target cohort. A nuisance forecast uses coded stage and eye-channel band fractions. The all-stage subset can include stages missing in the other cohort. The five subsets overlap.

For models with probabilities p and q and a common label y, write d(y) = (p−y)² − (q−y)². At a known affirmative observation the contribution is d(1). At an unresolved observation take min(d(0),d(1)) for the lower bound and max(d(0),d(1)) for the upper bound. Sum with weight 1/(G nᵢ) for a record from person i with nᵢ included records among G people. Extrema are sharp because all weights are positive and each ambiguous label is free within this model. The attainable differences are discrete. A range spanning zero can permit either ranking without an assignment yielding an exact tie. The verifier enumerates all 64 N1 assignments for each of ten comparisons and reconciles the two endpoints independently.

For measured scores, each bootstrap draw samples G people with replacement and averages their paired errors, holding fitted forecasts fixed. The 95% percentile intervals are descriptive and have no multiple-comparison adjustment. These intervals describe target sampling. The bounds address label ambiguity in observed reports.

For coded-rate pairs (a,b), S(a,b) = (2a,2b,a²+b²−1)/(1+a²+b²). Report the angle between extremal points using atan2 of cross-product length and dot product. No interpolation or fitted direction is needed. A zero angle means the reported categories fix both empirical rates among the scored records, regardless of sampling uncertainty.

| File in results/dream_coding | Contents |
|---|---|
| content_scores.tsv | Phases 14059–14108, ordinary, sphere and baseline Brier scores, paired differences and bootstrap intervals |
| experience_bounds.tsv | Phases 14109–14158, limiting paired differences and whether every permitted assignment gives the same strict ranking |
| coding_and_dne.tsv | Episode counts, missing and separately unmeasured categories, rates and DNE endpoint coordinates |
| questions.tsv | Who, What, Where, Why, When, How and If for every numbered comparison |
| signed_comparisons.png | Primary recall results and signed sphere-versus-ordinary bounds |

The two missing count concepts differ. The missing field counts records lacking a report code. NA in a category count indicates that the protocol did not separately measure that category or that the field applies to the other protocol. The stage-specific inventories reuse records from the all-stage inventory.

[Report](../../notes/DREAM_CODING_14059_14158.md) · [Protocol](PROTOCOL.md)
