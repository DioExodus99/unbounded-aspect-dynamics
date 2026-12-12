# What could survive the loss of every measured voluntary signal?

UAD 905,205–1,005,204. This computational design follows the [response-reversal finding](../../results/control_design/README.md). Freeze these questions, worlds, estimands and decision rules before scoring. The source papers and counts were already known. This is an internal plan, with no clinical registration or recruitment.

## Unit and question

All simulated episodes enter with no detected voluntary output during the target interval. Can later reports or passive readings distinguish two hypothesized states, A with experience and B without it? These labels are assigned by construction. In particular, a simulated association of experience with any readout is an assumption to challenge. Each phase is a full classification experiment with fresh cases, five readings per case, two equally frequent causes, eight rules and ten test conditions. Use 5,000 cases per cause per condition, giving 100,000 cases per phase. All phases share a model.

Each case has three simultaneous binary traces (local sensory, distributed, temporal) and two later answers (open recall, directed follow-up). Each answer can be affirmative, negative or unavailable. An inactive trace is a below-threshold reading, including failures. The words name abstract channels, never validated biomarkers. Choose one of ten channel pairs subject to a shared failure. Independently vary report availability, answer reliability, passive separation and shared failure rate over ten levels each. This gives 100,000 designs. The paired failure can erase both members together, so a second record need not be independent evidence.

## Challenges fixed in advance

1. Nominal distributions as specified in model.py. Score the same held-fixed rules in every condition.
2. Reduce passive separation to a quarter.
3. Introduce a positive recall bias, particularly in the directed question.
4. Give all five channels a common failure in 40% of cases.
5. Reverse the passive association while preserving both recall mechanisms.
6. Remove both later reports. Passive association still matches training.
7. Remove both reports and copy the first passive reading to all three positions before paired failure.
8. Remove both reports and reduce passive separation to a quarter.
9. Remove both reports and reverse passive association.
10. Equalize the two nominal distributions by using their common mixture as a negative control.

Benchmark ordinary squared error, report-only likelihood, passive-only likelihood, independence likelihood, marginal square-root voting, full joint square-root scoring, a sphere rule requiring agreement under both directions, and equal-mixture likelihood. Score decisions as one for correct, zero for wrong and half for no decision. Record decision coverage separately and conditional accuracy where defined. The new rule leaves disagreement undecided. It must never count abstention as a successful detection.

## Endpoints and stopping rules

The primary quantity is the strongest possible worst-direction performance when there is no later report and the passive association can point either way. Compare the two full distributions and prove or refute the proposed chance bound, even for randomized rules. Compute exact expected scores from all 72 possible records in each condition. Compare those expectations with the 10 billion sampled cases. Report ordinary and spherical results, ties, losses, nominal, equal-weight average and per-design minimum over the nine non-null conditions. Check UAD's direct chart on every joint versus agreement score pair. Flag null departures over 3 percentage points and stop interpretation if a pooled null mean departs by over 0.1 point or a replay fails.

For use when reports can return (first five conditions), call agreement a design improvement only if its exact worst score gains at least one percentage point over joint, its nominal cost is at most five points and its coverage stays at least 50% in all five. Compare separately to reports alone. State if a method cannot make a decision in the silent conditions. Give the independent probability of knowing passive direction required for a nominal passive-only rule to reach 60% expected accuracy without reports. This is a sensitivity calculation, never a clinically validated target. No significance testing over the grid. Use the first design of every family, phase 1,000,000 and the final design as fixed examples.

## Human evidence and verification

Reconstruct the question-by-question counts in Table 3 of Bajwa et al. (2025), keeping definite no distinct from missing or uncertain. Compare the answers recovered by each question after an uninformative other response and count disagreement. Distinguish raw answers from the authors' combined outcome. Separately inspect the imaging breakdown in Tables 2 and 3 of Bodien et al. (2024). Directly standardize the two behavioral groups to the pooled imaging mix. Give logical bounds on extra detections from a second test when only a union is known. Do not pool the studies, infer timing from recall or treat a task response as a direct measure of subjective experience.

Verify probabilities, integer counts, an independent sample replay, a separate implementation of representative distributions, sphere inversion, baseline likelihood parity and reversal identities. Supply an eight-perspective report, decision and branch per experiment. Retain the earlier phase identifiers and keep the index in numerical order.
