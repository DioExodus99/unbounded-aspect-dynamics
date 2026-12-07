# Phase 85 — Timing inputs at equal charge

We used the Phase 84 membrane to test the converse of refractoriness: can individually ineffective inputs work together if they arrive close enough? Each input lasted 1 ms. For each amplitude we held total injected charge fixed across spacings and included a single-input control. Spacing is measured between pulse onsets. [Membrane model](https://doi.org/10.1113/jphysiol.1952.sp004764)

At 5 µA/cm² a single pulse never triggered a spike. Two pulses triggered one spike at spacings of 1 or 2 ms, and none at 3, 5, 10 or 20 ms. At 3 µA/cm² even adjacent pulses failed. At 6 µA/cm² a 3 ms spacing still worked. All paired-pulse counts survived a halved integration step. Equal injected charge can yield different spike counts as the membrane integrates inputs over time. This calculation does not establish equal metabolic energy expenditure or say which patterns accompany a percept.

Run `python reproducibility/phase85_input_spacing.py` from the repository root. [Calculation](../reproducibility/phase85_input_spacing.py) · [Numerical results](../results/phase85_input_spacing.json)
