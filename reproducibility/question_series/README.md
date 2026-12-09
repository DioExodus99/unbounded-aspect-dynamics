# Reproduce the 3,000 four-test series

From phase 20173 onward, treat each primary UAD research question as its own series. Specify the question and its distinct checks, track the evidence for each, and publish the conclusion for the whole question. Keep a mixed or undetermined outcome when the evidence warrants it. A new experimental run, a different loss or a different wording alone does not make another primary phase.

The scorer uses Python 3.10+ and the standard library. The independently implemented verifier also uses NumPy (verified with 2.3.5). The computational inputs are already in the repository. The frozen source is the [previous release's case ledger](../../results/distinct_questions/case_ledger.tsv.gz), SHA-256 `668ad6a7ea3d7c437506a9b2ec7a3e5826ffd63ef1397701fa4e6555b44c5be0`. Run from the repository root.

```sh
python -B reproducibility/question_series/run.py --phase 20473
python -B reproducibility/question_series/run.py --output /tmp/uad-four-checks
python -B reproducibility/question_series/verify.py --output /tmp/uad-four-checks
diff -rq results/question_series /tmp/uad-four-checks
```

A single-phase command runs just the four analyses for that phase. The full command reads the catalog, checks it against the registered manifest and builds 3,000 cards, 12,000 check records, the outcome summaries and code representations. Each of the 50 browse pages groups one setting and one method. To find a card, choose a page and search for the phase number, or use the individual command above. Reproducible archives use fixed timestamps. Different zlib versions can change compressed bytes while preserving their contents. [Frozen questions](registered.tsv.gz) · [Public scoring protocol](PROTOCOL.md) · [Browse results](../../results/question_series/README.md)

The main scorer forms integer contingency tables for primary events, companion events and paired successes. The verifier independently reads binary case observations into arrays, recreates rule masks, calculates both losses case by case, reconstructs the erasure forecasts and checks every metric, support count, decision and conclusion. It checks uniqueness, figure decoding, summary totals, card contents and SHA-256 output hashes. Rates and interval thresholds use exact fractions in the main scorer.

## Reading the check records

Each row in `checks.tsv.gz` contains the phase, check name, pass/fail/insufficient decision, metric, value, support and human-readable evidence. A blank metric value means the registered support rule failed. Rates, gaps and interval widths are expressed as fractions, so 0.10 equals ten percentage points. Brier loss is a squared-probability error and log loss uses natural logarithms. For each forecast comparison, positive improvement favors the method named in the question. Look at the size as well as the sign. Source case keys, dictionaries and the original split rules are in the [prior reproduction guide](../distinct_questions/README.md).

| Series | Meaning of numeric support |
| --- | --- |
| Enrichment | Smaller rule-group size for raw rates, matched-case coverage for adjustment, or smallest remaining group after any single removal. |
| Compression | Smallest of four pattern counts for ordinary and flip checks, or number of evaluation cases covered by at least one eligible matched comparison. |
| Sphere | Smallest of four sample sizes across the two rule groups and both splits. |
| Erasure | Smallest relevant calibration group size or evaluation total, whichever is lower. The case-dependent worst erasure requires support for both missing-clue directions. |
| Overlap | Number of named-outcome cases with the rule present. The paired observation is reported alongside the bounds as a validation check. |

An exact or numerical tie in a strict-improvement comparison is a fail. A result exactly at an inclusive ten-point tolerance passes. An incomplete series can refute a four-part requirement if one completed check already failed. For this reason the four-way evidence summary and the compound yes/no/undetermined answer are stored separately.

## The ordinary and spherical decision codes

Write each of the four outcomes as a ternary digit, with fail = 0, pass = 1 and insufficient = 2. In registered order let $i=3d_1+d_2$ and $j=3d_3+d_4$. The ordinary code is $9i+j$. Set $u=i/8$, $v=j/8$ and $D=1+u^2+v^2$. The equivalent UAD point on the unit sphere is

$$
(X,Y,Z)=\left(2u/D,\ 2v/D,\ 1-2/D\right).
$$

Recover $i,j$ by rounding $8X/(1-Z)$ and $8Y/(1-Z)$ to the nearest integers. Base-three division recovers the four digits in order. There are 81 possible ordered records and each has a distinct code. The verifier checks the unit norm and round trip of every published point. This post-scoring encoding is a replay aid. The numerical effect size, case identity and raw measurements are separate data. [Per-phase sphere and ordinary codes](../../results/question_series/sphere_codes.tsv.gz)
