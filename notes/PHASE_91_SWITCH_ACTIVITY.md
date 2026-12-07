# Phase 91 — Cortical activity around a perceptual switch

We asked whether every sampled cortical site reacts in the same way when a person reports a change of interpretation. Hardstone et al. compared high-gamma amplitude in a window extending 500 ms on either side of each button press with activity during subsequent stable periods more than 1 s from a press. We read the authors’ paired-test statistics at 1,321 recording contacts across 14 patients and classified them at the authors’ unadjusted p < .05 threshold. [Recording methods and Figure 2](https://doi.org/10.1038/s41467-021-26544-w)

For the cube, 151 contacts had higher activity around the report and 114 during maintenance. For face–vase, the counts were 120 and 71. The rest did not meet the threshold. Giving each person equal weight, 13.1% of their contacts favored switching for the cube and 10.0% for face–vase. Clinical electrode placement was uneven, neighboring sites are dependent, and testing many contacts can yield false classifications. This report-centered contrast includes preparation and movement. It cannot determine when perception changed relative to the button press.

Run `python reproducibility/phase91_switch_activity.py /path/to/data` from the repository root. [Calculation](../reproducibility/phase91_switch_activity.py) · [Numerical results](../results/phase91_switch_activity.json)
