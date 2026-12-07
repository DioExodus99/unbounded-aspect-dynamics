# Phase 308 — Are frontal and posterior patterns related beyond what a time shift preserves?

Calculate mutual information between simultaneous frontal and posterior ordinal motifs. Subtract the mean information after five fixed circular shifts of one motif train, preserving its marginal motif counts.

| Measurement | Estimate | Descriptive 95% interval | Contributors |
|---|---:|---:|---:|
| SED minus eyes closed, raw joint motif information (bits) | 0.078692 | -0.023025 to 0.18939 | 20 |
| SED minus eyes closed after shift correction (bits) | -0.0034182 | -0.063762 to 0.049518 | 20 |

Scalp signals share reference and common inputs. Pairwise mutual information measures dependence here, while information synergy about an outcome requires a target and a further decomposition.

[Bajwa et al., awakening study](https://doi.org/10.1038/s41598-025-12695-z) · [OpenNeuro recording release](https://doi.org/10.18112/openneuro.ds005620.v1.0.0). Reanalyze 91 fixed excerpts from 20 people. Use common-average reference at O1 and F3 and a vertical eye channel, antialias to 100 Hz and take the two middle five-second windows. Equally weight people after averaging repeated sedation runs. The score target is the recorded condition.

[Calculation](../reproducibility/phase308_motif_alignment.py) · [Numerical result](../results/phase308_motif_alignment.json)
