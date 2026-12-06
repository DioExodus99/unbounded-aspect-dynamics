# Phase 52 — How long does a change cue leave a behavioral trace?

A GO instruction asks for an ordinary arrow-matched pedal press. When the preceding trial contained a change cue, the next correct GO response was **63.0 ms slower on average**, with a descriptive 95% participant-bootstrap interval of **47.7 to 78.3 ms**. The estimated difference was positive for 23 of the 24 participants. This is an observable consequence of recent trial history, with several possible mechanisms.

## Translating experience into a test

Joe Lewis proposed that experience can change preparedness even when the person continues pursuing the same goal. Let $C_t=1$ for a trial with a change cue and $0$ for an ordinary GO trial. Define a candidate internal state $h_t$ just before trial $t$. A simple update and observation model are

$$
h_{t+1}=\rho h_t + \alpha C_t, \qquad E[R_t\mid h_t,Z_t]=m(Z_t)+\gamma h_t,
$$

where $R_t$ is correct GO reaction time in milliseconds, $Z_t$ contains task covariates, and $0\le\rho<1$. If two otherwise identical sequences differ by one change cue, the model-implied differences in expected reaction time on subsequent GO trials are $\gamma\alpha$, $\gamma\alpha\rho$, and $\gamma\alpha\rho^2$. The first factor measures how large a trace appears in behavior, and the ratio $\rho$ controls its persistence under the model assumptions. Even with ideal data, this observation model only identifies the product $\gamma\alpha$: rescaling the unobserved state and inversely rescaling its readout leaves all reaction times unchanged. A different reaction time cannot, on its own, tell us what the underlying state represents.

For the empirical test we let the three effects vary independently. For each participant $i$, on eligible GO trials, we fitted

$$
R_{it}=a_{i,b(t)} + d_i p_t + q_i(s_t) +
\beta_{i1} C_{i,t-1}+\beta_{i2} C_{i,t-2}+\beta_{i3} C_{i,t-3}+\epsilon_{it}.
$$

Here $a_{i,b(t)}$ is a block intercept, $p_t$ is scaled trial position, and $q_i(s_t)$ is an adjustment for the current trial's recorded pulse category. Each coefficient compares a prior change cue with a prior GO cue at the specified lag, adjusting for the other two lags. We averaged participant coefficients with equal weights. For accuracy, we used the same linear model with 100 for a correct response and 0 otherwise; the coefficients are percentage-point differences.

## Results on the original trial sequences

| Trials since the change cue | Correct GO reaction time, ms (descriptive 95% interval) | GO accuracy, percentage points (descriptive 95% interval) |
|---:|---:|---:|
| 1 | +63.0 (+47.7 to +78.3) | −1.51 (−2.87 to −0.21) |
| 2 | +13.4 (+7.6 to +19.9) | −0.70 (−1.79 to +0.30) |
| 3 | +14.2 (+7.6 to +20.6) | −0.24 (−1.34 to +0.92) |

The primary, one-trial latency effect was also **+63.8 ms** without covariate adjustment. The later estimates were smaller and similar to each other. Uncertainty in these exploratory lags, omitted more distant history and possible person-to-person differences preclude a unique decay rate. The result does not show the effect ends after three trials. Slower responses at lag one came with slightly lower accuracy on average; these data give no evidence of an immediate accuracy benefit from that slowing.

## What these measurements can distinguish

The measurable effect belongs to the bundle of events on a change trial, which includes a reversal, motor demands, a stimulation pulse and potentially an error or feedback. A response following that bundle can differ even if nothing was learned permanently. Previous stop-signal research also documented slowing and examined competing explanations including shifts in priorities, errors and surprise. [Bissett & Logan, 2011](https://doi.org/10.1037/a0021800)

The detour example raises a different identification problem. A person who learned the detour and a person who never learned it can both choose the familiar route whenever it is open. Repeatedly observing that choice cannot distinguish them. A stronger test would randomly vary prior detour experience, restore the familiar route, then after a delay give both groups the same blockage with no directions. The between-group difference in the probability of independently reaching the original destination would estimate the benefit of prior experience under that probe. The present task offers neither a delayed probe of that kind nor a measure of why experience feels like one's own.

## Data, verification and reproduction

We used the same public Experiment 1 change blocks as Phase 51. The analysis plan was committed before calculating the lag coefficients. There were 7,778 eligible ordinary GO trials for accuracy and 7,258 correct GO trials in the 150–1,000 ms latency window. Of the latter, 2,528 immediately followed a change and 4,730 immediately followed a GO. Histories never cross a block boundary. We used outcome positions 7–89 so all three preceding cues came from the randomized interior. Intervals used 10,000 participant bootstrap draws and condition on the recorded sessions. The later lags and accuracy results are exploratory and uncorrected for multiple comparisons. This extends an already explored dataset. [Analysis plan](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/72c6a7a86e79eaa390ccbf846a7b521aed54811d/notes/PHASE_52_CARRYOVER_PLAN.md) · [Hervault & Wessel, original experiment](https://doi.org/10.1523/JNEUROSCI.1537-24.2025)

All 24 latency coefficient vectors were checked by a second calculation that removed the block, position, and pulse effects before regressing on residualized history. Injecting a known 40, 20, 10 ms lag sequence into each participant's trial schedule recovered all three values. The [script](../reproducibility/phase52_trial_history.py) verifies the source SHA-256 and prints the [results](../results/phase52_trial_history.json).

```bash
curl -fLsS https://osf.io/download/4an3y/ -o SCM1_Task.zip
python reproducibility/phase52_trial_history.py SCM1_Task.zip
```

Requires Python 3.11 or later, NumPy and SciPy. No raw participant files are included.

[Dual Numerical Equivalency addendum: joint timing and accuracy calculation](PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md)
