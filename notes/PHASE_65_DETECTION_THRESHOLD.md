# Phase 65 — Does one detection threshold decide which sequences we can see?

I varied the required number of like-signed responses out of 32 pulses, leaving the windows, scalp areas and two-bin rule fixed. A recording qualified as ordered only when at least two areas had different onset bins. Shared spread means at least one ordered recording of each report type had the same count of detected areas. It does not require the same area identities.

| Required votes | Ordered recordings with an experience report | Ordered recordings with a no-experience report | Shared spread values |
|---:|---:|---:|---|
| 20 | 8 | 2 | 3 and 4 areas |
| 21 | 3 | 0 | None |
| 22 | 2 | 0 | None |
| 23 | 1 | 0 | None |
| 24–26, each | 0 | 0 | None |

Changing a single required vote from 20 to 21 removes every ordered no-experience recording. The Phase 61 result therefore depends strongly on the detection rule. The more permissive rule makes the comparison possible to compute, yet classification counts alone give no reason to trust the newly detected sequences. Choosing 20 because it produces overlap would be a retrospective decision. All seven thresholds are reported, with no best threshold selected for prediction.

[Computed threshold grid](../results/phase65_thresholds.json) · [Code](../reproducibility/phase65_thresholds.py) · [Positive detection repeatability](PHASE_63_REPEATABILITY.md)
