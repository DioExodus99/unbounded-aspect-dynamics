# Reproduce phases 26173–29172

One primary question gets its own four-check series, conclusion and all eight perspectives. The 600 roots each have two children and two leaves. Computational inputs are the previous hydration ledger, the French and Finnish eight-second EEG/awakening-report records, and a newly extracted human saltiness dataset. The registration fixes the analysis before new contrasts were scored. Published results and sample metadata had been inspected. [Registration](PROTOCOL.md) · [Complete question manifest](registered.tsv.gz) · [Full report](../../notes/ION_EXPERIENCE_26173_29172.md)

## Inputs and attribution

- Lu-Lu Zhang (2020), public raw data for the NaCl and pungent-carrier psychophysics study, Mendeley Data, version 1, DOI **10.17632/b8w4vwgdnn.1**, [original publication of data](https://data.mendeley.com/datasets/b8w4vwgdnn/1), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We extracted anonymized A-number, condition-block index, ordinal salt level, supplied logarithmic rating and separately recorded water recognition threshold. We omitted summary rows and other workbook fields. The compressed table is a derivative. Adjacent condition blocks have designated controls. A27's one missing rating in the P3 water-control block at D6 stays missing. The native numeric threshold is used for ranking; no inverse transformation of ratings is needed. [Public extracted table](../../results/experience_bridge/taste.tsv.gz)
- Molecular source: previous UAD extraction from the public Na and K NavMs simulations by Trofimov, Chugunov and Vassilevski. Independent trajectories cover adjacent 50-ps snapshots with fixed atom IDs. [Extraction and validation](../question_tree/README.md) · [Data](https://zenodo.org/records/14979942)
- EEG source: the two archived studies contain measures near an awakening and reports of content, an impression without recalled content, or no reported experience. We used the single eight-second feature setting per eligible episode. [Original provenance](../dream_probe/README.md) · [Event table](../../results/dream_probe/features.tsv.gz)

## Commands

Use Python 3.12 with NumPy, SciPy and (for workbook extraction) openpyxl. The rate estimates are half-count smoothed. A spherical pooling step takes the sine squared of the mean of the two arcsine-square-root angles. The ordinary comparator averages the same two probabilities. All four ordered check outcomes also have an ordinary ternary code and a reversible UAD sphere code as in the prior release.

```sh
python -B reproducibility/experience_bridge/run.py --phase 26173
python -B reproducibility/experience_bridge/run.py --phase 26223
python -B reproducibility/experience_bridge/run.py --output /tmp/uad-experience-replay
python -B reproducibility/experience_bridge/verify.py --output /tmp/uad-experience-replay
diff -rq results/experience_bridge /tmp/uad-experience-replay
```

To extract the human ratings again, the following command downloads the public dataset ZIP, locates the named workbook and verifies its pinned SHA-256 before reading it. An already downloaded workbook can be passed with `--workbook`.

```sh
python -B reproducibility/experience_bridge/data.py --output /tmp/uad-taste-rebuilt.tsv.gz
python -B reproducibility/experience_bridge/run.py --taste /tmp/uad-taste-rebuilt.tsv.gz --output /tmp/uad-experience-from-source
python -B reproducibility/experience_bridge/verify.py --output /tmp/uad-experience-from-source
```

The standalone verifier recomputes all 12,000 metrics and supports from the observed inputs, with an alternate probability identity, contingency-cell calculations, exact marginal bounds and grouped sufficient statistics for the synthetic regressions. It checks all 3,000 conclusions, 24,000 perspective answers, card links through phase IDs, summaries, decision codes, human uncertainty interval and output checksums. Run the practical paired-data tool separately with `python reproducibility/experience_bridge/paired_study.py --demo`. [Paired study design](PAIRED_STUDY.md) · [Human contrast and confidence interval](../../results/experience_bridge/headline.json)

The confidence interval uses the 68 paired person differences. It assumes participants can be treated as independent for that calculation. Uncertainty from population selection, measurement validity and repeated source reuse is separate. The synthetic sensitivity table was added after scoring as a design diagnostic. It uses independent streams across effect sizes and the same generated people and ratings across misclassification rates within each effect size. All human and molecular observations retain source-specific identifiers. The examples that combine their marginal probabilities are explicitly hypothetical.
