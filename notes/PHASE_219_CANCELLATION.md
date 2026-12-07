# Phase 219 — Can synergy be hidden by simultaneous redundancy?

Can synergy be hidden by simultaneous redundancy?

Give both inputs the same independent bit plus separate private bits. The target includes the shared bit and the parity of the private bits.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Joint information (bits) | 2 | — | — |
| Sum of individual information (bits) | 2 | — | — |
| Net joint surplus (bits) | 0 | — | — |
| Recoverable parity bits given both inputs | 1 | — | — |

Shared information and a parity available only to the pair exactly cancel in the net-surplus statistic. A zero net result cannot exclude underlying synergy.

This is a constructive counterexample for one statistic, not a general claim about every decomposition.

[Williams and Beer, partial information decomposition](https://arxiv.org/abs/1004.2515) · [Luppi et al., definitions and limitations of measures of integration](https://doi.org/10.7554/eLife.88173). These are exact finite examples or explicitly specified thought experiments. They do not contain a label for private experience.

Run `python reproducibility/phase219_cancellation.py /path/to/data`. [Calculation](../reproducibility/phase219_cancellation.py) · [Full numerical result](../results/phase219_cancellation.json)
