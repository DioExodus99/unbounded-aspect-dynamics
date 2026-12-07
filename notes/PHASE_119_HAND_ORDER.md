# Phase 119 — Does the order of the two stroking sessions matter?

Does the measured timing effect depend on which condition a person encounters first?

Calculate ownership changes separately for each order, then compare independent groups with a stratified participant bootstrap.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Synchronous-first ownership change | 1.524 | 185 | 1.238 to 1.805 |
| Asynchronous-first ownership change | 1.827 | 168 | 1.548 to 2.107 |
| Synchronous-first minus asynchronous-first | -0.3031 | — | — |
| Difference lower 95% bootstrap bound | -0.7038 | — | — |
| Difference upper 95% bootstrap bound | 0.09618 | — | — |

An order difference would raise the possibility of learning, anchoring or carryover.

Between-order differences are less precise than pairing two measurements in the same observer. This calculation cannot distinguish mechanisms of carryover.

[Lush et al., experiment and data availability](https://doi.org/10.1038/s41467-020-18591-6) · [Independent reanalysis with an alternative interpretation](https://doi.org/10.3389/fnhum.2022.834492)

Run `python reproducibility/phase119_hand_order.py /path/to/data`. [Calculation](../reproducibility/phase119_hand_order.py) · [Full numerical result](../results/phase119_hand_order.json)
