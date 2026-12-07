# Phase 131 — Is the report association spatially specific for alpha power?

Does a report-related alpha difference vary between a posterior and a frontal recording site?

Calculate the O1-minus-Fp1 difference in the 8–13 Hz share of 1–25 Hz power, then compare content vs no-content reports within person and stage. Both sites use the right mastoid reference.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| O1 minus Fp1 alpha gradient, content minus no content | -0.007662 | 23 | -0.02488 to 0.009889 |
| O1 alpha fraction, content minus no content | 0.0179 | 23 | -0.008456 to 0.05021 |

This contrast tests topographical specificity of a simple band measurement.

Frontal eye artifacts, volume conduction and different sensor noise undermine anatomical localization.

[Zhang and Wamsley recordings](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux recordings](https://doi.org/10.6084/m9.figshare.22210684.v1) · [DREAM metadata v10](https://doi.org/10.26180/22133105.v10). Download the archives as `zhang.zip` and `oudiette.zip`. Run [the preparation script](../reproducibility/prepare_perspective_eeg.py) on that directory before the phase calculation. Only aggregate results are distributed here.

Run `python reproducibility/phase131_posterior_front.py /path/to/data`. [Calculation](../reproducibility/phase131_posterior_front.py) · [Full numerical result](../results/phase131_posterior_front.json)
