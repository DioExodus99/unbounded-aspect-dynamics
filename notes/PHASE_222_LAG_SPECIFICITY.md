# Phase 222 — Can the same signals lose all predictive value at the wrong lag?

Can the same signals lose all predictive value at the wrong lag?

Use a cyclic sequence covering all possible three-bit histories once. The target depends on the current and once-lagged values. Keep both marginal sequences but use the twice-lagged value at readout.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Aligned joint information (bits) | 1 | — | — |
| Wrong-lag joint information (bits) | 0 | — | — |
| Ones in correctly and incorrectly lagged second input | 4 | — | — |

Timing alone changes information about the target. This is a positive control for a timing-sensitive surrogate.

The lag was selected by construction; a real test must specify lags or correct for searching them.

[Williams and Beer, partial information decomposition](https://arxiv.org/abs/1004.2515) · [Luppi et al., definitions and limitations of measures of integration](https://doi.org/10.7554/eLife.88173). These are exact finite examples or explicitly specified thought experiments. They do not contain a label for private experience.

Run `python reproducibility/phase222_lag_specificity.py /path/to/data`. [Calculation](../reproducibility/phase222_lag_specificity.py) · [Full numerical result](../results/phase222_lag_specificity.json)
