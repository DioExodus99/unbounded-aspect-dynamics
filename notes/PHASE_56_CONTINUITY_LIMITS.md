# Phase 56 — How much continuity can observation establish?

A lucid dreamer traced an infinity sign with their gaze. The physical eye record and the waking account both gave evidence of following a path. An eye position is something we can sample thousands of times. Whether experience was present at each of those instants is a different measurement problem. We worked out exactly what increasing the sampling rate would buy if we *did* have a reliable momentary indicator. [LaBerge, Baird & Zimbardo, 2018](https://doi.org/10.1038/s41467-018-05547-0) · [Original three-panel infinity-sign figure, Supplementary Figure 2](https://pmc-oa-opendata.s3.amazonaws.com/PMC6098118.1/41467_2018_5547_MOESM1_ESM.pdf#page=3)

## One long pause versus many short ones

Assume every observation perfectly establishes that experience is present at its timestamp. Include both endpoints of the observation period. Order the gaps between timestamps from widest to narrowest, with widths $g_1, g_2, \ldots, g_m$. A single uninterrupted pause must fit between adjacent observations. With at most $K$ pauses, the sharp upper bounds are

$$
L_{\max}=g_1,\qquad A_{\max}=\sum_{j=1}^{\min(K,m)} g_j \quad (K\geq 1).
$$

Here $L$ is the longest pause and $A$ is the total time spent paused. Both bounds are zero for $K=0$. Multiple pauses within the same gap can occupy at most that gap's width. The bounds are attained by putting one pause in each of the widest gaps, leaving the timestamps themselves positive. They remain limiting bounds if each positive observation must have a nonzero neighborhood of unknown duration.

For ten seconds with a positive observation at every whole second, including zero, any single missed pause can last at most one second. If only two pauses are possible, their total can be at most two seconds. Without an independent limit on their number or duration, they can occupy nearly the entire ten seconds. Equally many observations can give different coverage when their timing differs, so the actual timestamp spacings matter.

| Observation times in seconds | Allowed pauses | Longest missed pause | Total missed time |
|---|---:|---:|---:|
| Every whole second from 0 to 10 | At most 2 | 1 s | 2 s |
| 0, 2, 4, 6, 8, 10 | At most 2 | 2 s | 4 s |
| 0, 1, 2, 6, 9, 10 | At most 2 | 4 s | 7 s |
| 0, 1, 2, 6, 9, 10 | Unrestricted | 4 s | 10 s |

Joe Lewis's dual numerical convention lets us retain both answers. Divide the two bounds by the observation duration $T$ and encode them as $[L_{\max}/T\mid 2^{A_{\max}/T}]$. The irregular two-pause schedule decodes to $[0.4\mid0.7]$. The two numbers are fractions of time with distinct meanings. The pause count is an assumption, external to the readings. [Dual arithmetic](PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md) · [Computed bounds](../results/phase56_continuity_limits.json)

## At the limit of infinitely many observations

Start with the two endpoints and keep adding the midpoint of every gap. After $n$ rounds the widest gap is $T/2^n$. For any proposed pause of positive duration there is a finite round whose spacing is shorter. If a *fixed history* is positive at every point in the union of all those grids, no interval of positive duration can have been entirely empty of experience. Infinitely many readings clustered in just one part of the record would give no such guarantee.

There is a precise qualification. Even the union of all midpoint grids omits individual times. On a normalized unit interval it misses $1/3$, for instance. A hypothetical absence only at that point would escape every check. If every absence must persist for some positive interval, the dense checks rule out all absences. That persistence assumption is about the phenomenon. The sampling argument alone supplies no biological time scale. Even a perfect presence record would still lack a measurement of *whose* experience continued.

## Estimating total missed time with random checks

Let $q$ be the fraction of a fixed interval spent without experience. Take $n$ independent, uniformly timed checks that leave the history undisturbed and correctly report the current state. The chance that *every* check finds experience is $(1-q)^n$, regardless of how the absent time is distributed. After all-positive checks, the exact one-sided 95% upper confidence limit is $1-0.05^{1/n}$.

| Desired upper limit on time absent | Minimum all-positive random checks | Resulting upper limit |
|---|---:|---:|
| Below 5% | 59 | 4.951% |
| Below 1% | 299 | 0.997% |

For example, if absence occupied at least 5% of the period, 59 such checks would all be positive less than 5% of the time. These are design calculations. Repeated eye-position samples, selecting only successful replies, and probes that wake a dreamer do not satisfy these assumptions.

## What the human recording contributed

Six of seven selected frequent lucid dreamers completed a tracking task in a lucid dream. Participant 4 performed the infinity-sign variant. The supplement shows the eye path during waking perception, REM dreaming and waking imagination. Its separate circle-tracking summary gives a mean smooth-pursuit ratio of 87.02% in dreaming and 64.76% in waking imagination, a descriptive difference of 22.26 percentage points. The waking-perception mean was 90.03%. These are eye-movement measures across the reported circle condition, not percentages of time conscious or individual values for the infinity-sign trial. [Study methods](https://doi.org/10.1038/s41467-018-05547-0) · [Supplementary Figure 2 and Table 1](https://pmc-oa-opendata.s3.amazonaws.com/PMC6098118.1/41467_2018_5547_MOESM1_ESM.pdf)

The authors report acquisition at 250–1000 Hz and a 25-point median filter for the eye signal. At 250 Hz the nominal sample spacing is 4 ms. In a synthetic signal otherwise equal to one, twelve consecutive zero-valued samples (48 ms of bins) disappear completely after a 25-point median: every window still has a majority of ones. Thirteen consecutive zeros (52 ms of bins) do survive in that example. This illustrates a limit of one filter for one constructed input. The study did not show a 48 ms lapse in anyone's experience, and nobody calibrated every eye sample as an instantaneous test of awareness. The published supplement was inspected; the underlying raw recordings were not reanalyzed. [Method and data availability](https://pmc.ncbi.nlm.nih.gov/articles/PMC6098118/)

For the individual-core proposal, the next useful evidence would be a marker with a measured delay and a known response to interruptions of different lengths. A higher recording rate would then tighten a meaningful bound. Until that relationship is established, the eye path supports a sustained task at the level measured, and the upper limits above apply to the ideal detector.

[Recorded plan](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/dcc2ad74cd949efac3f3f733f8212a7cc7ee7631/notes/PHASE_56_CONTINUITY_LIMITS_PLAN.md) · [Reproducer](../reproducibility/phase56_continuity_limits.py) · [Computed examples and checks](../results/phase56_continuity_limits.json)

The script checks the spacing formulas by enumerating every placement of unobserved unit intervals on all 64 endpoint-inclusive observation schedules over seven units. It also recomputes both random-probe thresholds, the synthetic filter example and the published circle-condition contrast. Run with Python 3.10 or newer.

```bash
python3 reproducibility/phase56_continuity_limits.py
```
