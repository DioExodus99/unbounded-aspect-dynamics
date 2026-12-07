# Phase 130 — Does posterior slow activity differ before a remembered experience?

For the same observer in the same sleep stage, is posterior slow activity associated with later recollection of content?

Use O1 referenced to A2, 10–30 seconds before the record ends. Divide 1–4 Hz power by 1–25 Hz power, with upper edges excluded. Use two-second overlapping Welch windows. Pair within participant and stage in Zhang and Wamsley.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| O1 slow-power fraction, recalled content minus no content | -0.04528 | 23 | -0.105 to 0.007933 |

A negative difference would mean less relative slow power before descriptions of content.

Zhang and Wamsley coded recall of any content; their two-way coding does not distinguish forgotten dreams. Marker timing can lag arousal. This analysis uses scalp signals, a fixed window and basic flat-channel screening.

[Zhang and Wamsley recordings](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux recordings](https://doi.org/10.6084/m9.figshare.22210684.v1) · [DREAM metadata v10](https://doi.org/10.26180/22133105.v10). Download the archives as `zhang.zip` and `oudiette.zip`. Run [the preparation script](../reproducibility/prepare_perspective_eeg.py) on that directory before the phase calculation. Only aggregate results are distributed here.

Run `python reproducibility/phase130_posterior_slow.py /path/to/data`. [Calculation](../reproducibility/phase130_posterior_slow.py) · [Full numerical result](../results/phase130_posterior_slow.json)
