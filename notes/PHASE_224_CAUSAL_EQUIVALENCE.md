# Phase 224 — Can identical observed joint information conceal different causal mechanisms?

Can identical observed joint information conceal different causal mechanisms?

Construct a causal parity circuit and a hidden generator that emits exactly its joint observational distribution. Intervene on the measured A channel while keeping latent values and B fixed.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Observational output agreement fraction | 1 | — | — |
| Causal circuit: fraction of outputs changed by forcing A to zero | 0.5 | — | — |
| Hidden-copy circuit: fraction changed after same intervention | 0 | — | — |
| Observational joint MI in either (bits) | 1 | — | — |

The observational distribution is identical; their counterfactual responses differ. This proves that this joint statistic alone cannot identify the causal circuit.

A clean intervention must selectively change the feature of interest. Direct stimulation can affect other pathways.

[Williams and Beer, partial information decomposition](https://arxiv.org/abs/1004.2515) · [Luppi et al., definitions and limitations of measures of integration](https://doi.org/10.7554/eLife.88173). These are exact finite examples or explicitly specified thought experiments. They do not contain a label for private experience.

Run `python reproducibility/phase224_causal_equivalence.py /path/to/data`. [Calculation](../reproducibility/phase224_causal_equivalence.py) · [Full numerical result](../results/phase224_causal_equivalence.json)
