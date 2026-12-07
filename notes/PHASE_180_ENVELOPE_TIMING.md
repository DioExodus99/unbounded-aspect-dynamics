# Phase 180 — Do alpha envelopes rise and fall together at the scale of seconds?

Do alpha envelopes rise and fall together at the scale of seconds?

Rank-correlate ten one-second alpha fractions at O1 and F3. Compare the observed pairing with all nine nonzero cyclic offsets of one envelope.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Sedation corrected temporal alignment | 0.5173 | 20 | 0.4368 to 0.5893 |
| Sedation minus eyes closed, alignment surplus | 0.1085 | 20 | -0.08339 to 0.3048 |

The control preserves each channel’s pattern while changing which seconds coincide. A state may alter the strength of that coincidence.

With ten samples, all cyclic offsets are dependent. The mean of offsets is a reference, not an independent null distribution. Eye and common-field artifacts remain possible.

[Bajwa et al., propofol study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro ds005620 version 1.0.0](https://doi.org/10.18112/openneuro.ds005620.v1.0.0) · [Feature preparation](../reproducibility/prepare_action_sedation.py). Brier gain is the decrease in mean squared probability error. Intervals resample people and describe this sample.

Run `python reproducibility/phase180_envelope_timing.py /path/to/data`. [Calculation](../reproducibility/phase180_envelope_timing.py) · [Full numerical result](../results/phase180_envelope_timing.json)
