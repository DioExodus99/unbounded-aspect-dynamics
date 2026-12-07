# Phase 112 — What happens at the independently fixed shortest mask delay?

What benchmark does the separate fixed-delay block supply?

Average accuracy equally over the two target intervals, then over people. Use the archived integer delay (the physical display interval was rounded in the log).

| Measurement | Result | Units averaged | Descriptive 95% interval |
|---|---:|---:|---:|
| Archived interval (integer ms) | 6 | — | — |
| Fixed-delay trials | 1000 | — | — |
| Mean balanced two-interval accuracy | 0.5625 | 20 | 0.5412 to 0.5837 |
| Chance | 0.5 | — | — |

A fixed block checks the baseline independently of selecting trials by a visibility rating or adaptive staircase.

There is no visibility response in this block. Low accuracy cannot establish absence of experience.

[Kiefer, Frühauf and Kammer, original article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10547206/) · [Original files](https://osf.io/bgezw/)

Run `python reproducibility/phase112_fixed_mask.py /path/to/data`. [Calculation](../reproducibility/phase112_fixed_mask.py) · [Full numerical result](../results/phase112_fixed_mask.json)
