# Phase 306 — Does preserving the power spectrum explain the phrase-count difference?

Randomize every interior Fourier phase of each five-second waveform, retaining its magnitude spectrum and endpoints in the Fourier domain. Compute observed minus surrogate dictionary counts before comparing states.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| Posterior state difference after subtracting phase-scrambled count | 0.1625 | -1.2667 to 1.6042 | 20 |
| Frontal state difference after subtracting phase-scrambled count | 0.37083 | -1.2336 to 2.0584 | 20 |

One deterministic surrogate per segment supplies a diagnostic with Monte Carlo noise. Fourier phase randomization also changes the amplitude distribution.

[Bajwa et al., awakening study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro recording release](https://doi.org/10.18112/openneuro.ds005620.v1.0.0). Reanalyze 91 fixed excerpts from 20 people. Use common-average reference at O1 and F3 and a vertical eye channel, antialias to 100 Hz and take the two middle five-second windows. Equally weight people after averaging repeated sedation runs. The score target is the recorded condition.

[Calculation](../reproducibility/phase306_spectral_surrogate.py) · [Numerical result](../results/phase306_spectral_surrogate.json)
