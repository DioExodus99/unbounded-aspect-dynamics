# Phase 111 — Does the requested discrimination change the gap between fitted thresholds?

Does the relation between subjective and objective thresholds depend on what the observer is asked to identify?

For each observer subtract the fitted objective from subjective threshold, average the two contrasts and compare tasks.

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Subjective minus objective, detection (ms) | -1.184 | 20 | -4.892 to 2.268 |
| Subjective minus objective, case (ms) | -1.918 | 20 | -6.033 to 2.458 |
| Case minus detection in threshold gap (ms) | -0.7344 | 20 | -4.839 to 3.638 |

The difference of gaps tests whether task demands change the alignment of two otherwise plausible measures.

Task instructions and stimulus structure covary. This cannot isolate a change in experience from a change in decision demands.

[Kiefer, Frühauf and Kammer, original article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10547206/) · [Original files](https://osf.io/bgezw/)

Run `python reproducibility/phase111_task_threshold_gap.py /path/to/data`. [Calculation](../reproducibility/phase111_task_threshold_gap.py) · [Full numerical result](../results/phase111_task_threshold_gap.json)
