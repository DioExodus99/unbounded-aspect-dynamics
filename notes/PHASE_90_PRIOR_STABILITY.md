# Phase 90 — Predicting a later perceptual preference

Can two earlier sessions predict which way an individual will interpret the same ambiguous image in a third session at least a week later? We averaged that person’s signed bias statistics from sessions 1 and 2 and predicted the sign in session 3. As a comparison, we predicted the majority sign among the other 23 people’s earlier-session averages. No third-session responses entered either rule. [Study and sessions](https://doi.org/10.1038/s41467-021-26544-w) · [Archived signed statistics](https://github.com/BiyuHeLab/NatCommun_Hardstone2021/tree/fec2ee0a08a26559fc4a33d1c0d1527ff866b03e/ExperimentalFigures)

For face–vase, the person’s own history got 18/24 signs correct versus 14/24 for the group rule. For the cube, both got 17/24. Rank correlations of earlier score with final score were .635 for face–vase and .457 for cube. The majority baseline matters when one interpretation is common. These small prospective-in-time comparisons use previously collected data. Stable viewing habits, report preferences and perceptual priors could all contribute. They do not locate a physical memory trace.

Run `python reproducibility/phase90_prior_stability.py /path/to/data` from the repository root. [Calculation](../reproducibility/phase90_prior_stability.py) · [Numerical results](../results/phase90_prior_stability.json)
