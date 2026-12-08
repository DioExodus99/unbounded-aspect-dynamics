# Reproduce phases 5555–7054

Run from the repository root with Python 3.11 or later, NumPy, SciPy, openpyxl and Matplotlib. The workbooks are included. No network, credentials or random data download is necessary.

```sh
python reproducibility/growth/run.py --out /tmp/uad-growth-rebuild
python reproducibility/growth/verify.py /tmp/uad-growth-rebuild
diff -rq results/growth /tmp/uad-growth-rebuild
```

The release used NumPy 2.3.5, SciPy 1.17.0 openpyxl 3.1.5 and Matplotlib 3.10.8. The PNG depends on the plotting version and installed fonts. The tables print up to 12 significant digits. An empty depth means the criterion exceeded the search limit of 512. Equal-prior accuracy gives each true mechanism equal weight. The tracer table includes the complete terminal count histogram for each random stream.

| Publisher workbook | Extracted data |
|---|---|
| [Nichols, Lee & Shen · Figure 2 source](https://cdn.elifesciences.org/articles/100424/elife-100424-fig2-data1-v1.xlsx) | Figure 2–figure supplement 1A, columns B–D, 22 wild type, 33 unc-6 and 31 unc-40 raw degree values |
| [Nichols, Lee & Shen · Figure 3 source](https://cdn.elifesciences.org/articles/100424/elife-100424-fig3-data1-v1.xlsx) | Figure 3B, columns C–D, 24 slt-1 and 26 double-mutant raw degree values |
| [Baba et al. · Figure 7 turning-angle source](https://cdn.elifesciences.org/articles/34593/elife-34593-fig7-data2-v1.xlsx) | Sheet1, experiments 1–4, columns B–C, four reported means in each arm |

The original workbooks are redistributed unchanged under the articles' [Creative Commons Attribution 4.0 license](https://creativecommons.org/licenses/by/4.0/). See [Nichols et al.](https://doi.org/10.7554/eLife.100424.3) and [Baba et al.](https://doi.org/10.7554/eLife.34593). Only the named raw-angle sheets enter the analysis. Related sine, summary, velocity and duplicate-control panels are excluded. The smaller group count in Nichols Figure 3C's selected comparison is not used to truncate the Figure 2 supplement raw-angle sheet. Workbook row and column identify each scored record.

[Design](PROTOCOL.md) · [Nested-system supplement](NESTED_SYSTEMS.md) · [Regrowth supplement](REGROWTH.md) · [Report](../../notes/GROWTH_5555_7054.md) · [Result checksums](../../results/growth/SHA256SUMS)

The independent verifier reopens each source cell, refits empirical forecasts with separate formulae, recomputes the four tracer decisions from count histograms, sums exact binomial probabilities, and recomputes growth by transition-matrix powers. The complete rebuild also regenerates random draws, phase records and the chart. No simulation observation is presented as a measurement in brain tissue.
