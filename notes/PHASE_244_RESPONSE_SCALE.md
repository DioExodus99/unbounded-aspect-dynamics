# Phase 244 — Can a probability interaction in reports arise from an additive internal mechanism?

Can a probability interaction in reports arise from an additive internal mechanism?

Specify an internal log-odds score of −3+A+B for two binary signals. Convert it through the logistic report rule and evaluate the four-cell interaction on both scales.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Additive log-odds interaction | 0 | — | — |
| Reported probability interaction | 0.07796 | — | — |
| Baseline target probability | 0.04743 | — | — |
| Both-input target probability | 0.2689 | — | — |

A positive interaction on a bounded response scale can arise even when both inputs enter the internal score additively. The proposed mechanism needs a stated measurement scale and alternatives.

Synthetic demonstration. Real reports need not follow this exact logistic rule.

[Rerun the separate information-versus-additivity example](PHASE_218_ADDITIVE_SYNERGY.md).

Run `python reproducibility/phase244_response_scale.py /path/to/data`. [Calculation](../reproducibility/phase244_response_scale.py) · [Full numerical result](../results/phase244_response_scale.json)
