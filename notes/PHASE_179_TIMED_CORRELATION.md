# Phase 179 — Does a frontal–posterior correlation survive a time-shift control?

Does a frontal–posterior correlation survive a time-shift control?

Calculate absolute correlation between O1 and F3 at zero lag, then cyclically shift one trace by one second. The shift preserves each full trace’s sample values.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| EC same-time minus one-second-shift absolute correlation | 0.2577 | 20 | 0.1498 to 0.3596 |
| EO same-time minus one-second-shift absolute correlation | 0.3664 | 20 | 0.2506 to 0.482 |
| SED same-time minus one-second-shift absolute correlation | 0.2912 | 20 | 0.2086 to 0.3741 |

A surplus at zero lag measures a temporal alignment that separate channel histograms cannot express.

Common source, reference, periodicity and eye activity can create alignment. Correlation is not information synergy or causation.

[Bajwa et al., propofol study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro ds005620 version 1.0.0](https://doi.org/10.18112/openneuro.ds005620.v1.0.0) · [Feature preparation](../reproducibility/prepare_action_sedation.py). Brier gain is the decrease in mean squared probability error. Intervals resample people and describe this sample.

Run `python reproducibility/phase179_timed_correlation.py /path/to/data`. [Calculation](../reproducibility/phase179_timed_correlation.py) · [Full numerical result](../results/phase179_timed_correlation.json)
