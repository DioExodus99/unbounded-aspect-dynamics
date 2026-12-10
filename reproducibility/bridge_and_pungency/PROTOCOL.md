# Which waters stay shared, and which taste measures predict one another?

Two five-phase trees, each with a root, two branches, and two terminal follow-ups. Prior project findings, literature, study design and workbook headings were visible. New episode statistics, threshold–rating correlations and forecast losses were not scored when these questions were fixed. No new human intervention. These two source families have no common experimental unit.

## Tree 1 · Shared water in four archived molecular simulations

Start a new episode when the same water oxygen newly enters the overlap of the first shells of one named sodium (Na–O ≤0.32 nm) and one named chloride (Cl–O ≤0.36 nm). At entry require that chloride to be the sodium’s nearest chloride at a distance of 0.40–0.60 nm inclusive. Thereafter follow that triplet even if the ion spacing or nearest neighbor changes. Exclude episodes already present in frame zero or directly continuing from the previous frame. Record first exit of either shell, ties, and right censoring at the final frame. Samples are 0.25 ps apart. Distance cutoffs and trajectories are the same as in the existing near-3-molal batch. Use each of the four independent initial seeds as one check per question.

| Phase | Parent | Primary question and measurement |
|---:|---:|---|
| 46183 | 46182 | How long does a newly observed shared-water episode last? Estimate the median by discrete Kaplan–Meier and probability that the first observed exit is strictly later than 1 ps. The exit time is measured from first observed overlap. |
| 46184 | 46183 | Which shell boundary ends the overlap first? Count sodium-only, chloride-only and simultaneous observed first exits. Primary direction compares the chloride-only and sodium-only proportions among observed exits. |
| 46185 | 46183 | Does an O–H group pointing toward chloride at entry mark longer persistence? Compare probability of remaining continuously shared through 1 ps (all four subsequent frames) for angle O–H···Cl ≥140° in either hydrogen versus neither. Use entries with a full 1-ps recording window. |
| 46186 | 46184 | How much apparent loss comes from a one-frame interruption? For the exact same eligible strict starts used in 46183, tolerate one missing frame, record the first of two consecutive absent frames as exit, and require the second to be observed. At the right boundary censor conservatively at the last assessable frame. Report median and 1-ps survival against the strict rule. Multiple starts can then refer to the same tolerant episode. |
| 46187 | 46185 | After matching entry geometry, does orientation still mark longer persistence? Bin initial Na–O and Cl–O separately at 0.01 nm by flooring. Retain bins containing both orientation groups within each seed. Weight their rate differences by the smaller group count in each bin and report support from both groups. |

Report all four seeds and their denominators. A direction recurring in four runs is descriptive support in this force field. Show the direct UAD chart for the two matched probabilities in 46187 and verify its recoverability. A trajectory sampled every 0.25 ps can miss shorter exits and returns.

## Tree 2 · Independent taste measures under four pungent carrier conditions

Use the 68-person public workbook deposited by Lu-Lu Zhang, DOI 10.17632/b8w4vwgdnn.1. Pair by explicit participant ID; use section 3.2’s reported recognition thresholds and section 3.4’s logarithms of reported intensity. Keep the source’s carrier codes P1–P4 and ordinal NaCl levels D1–D8. Censor missing values by comparison. Replicates of a source condition, carrier checks and fold losses are not independent cohorts. Primary conclusions here are descriptive. The individual-prediction phase uses four disjoint test groups.

| Phase | Parent | Primary question and measurement |
|---:|---:|---|
| 46188 | 46182 | Does changing the carrier shift the concentration at which saltiness is recognized? For each carrier compare paired log2(water threshold / carrier threshold). Report geometric mean threshold ratio, lower/tied/higher counts and an approximate paired t interval on the log scale back-transformed. |
| 46189 | 46188 | Do people with a larger threshold reduction also give a larger boost to weak salt ratings? Per carrier, Spearman correlation across people between the log2 threshold shift and mean carrier-minus-matched-water log rating at D1–D4. Require all four weak levels. |
| 46190 | 46188 | Does the carrier affect low and high nominal salt levels equally? Compute the difference between the mean paired log-rating changes at D1–D4 and D5–D8 for each person, requiring all eight levels. Report the individual-weighted mean and uncertainty for each carrier. |
| 46191 | 46190 | How often do adjacent salt levels get the expected rating order, and how does that compare with four levels apart? In each matched water block use within-person pairs, reporting correct orders, reversals and ties and the mean within-person correct fraction at both spacings. Equal ratings remain ties. These are rankings of separate ratings, not new forced-choice trials. |
| 46192 | 46189 | Do independent threshold measurements help predict the size of a low-dose carrier effect in people held out of training? OLS baseline uses four carrier-specific intercepts and shared slopes for the person’s matched low-dose water mean and log2 water recognition threshold. Add one shared slope for the person’s log2 threshold shift. All four carrier rows from a held-out person stay together, folds (ID−1) modulo 4. Give each person equal weight in final losses. Require positive MSE gain in all folds and a full-refit participant jackknife 95% interval above zero for a consistent predictive gain. |

All source data, exclusions and per-phase checks will be linked from the phase cards. Recognition thresholds and ratings come from distinct recorded tasks. Correlation cannot show that a threshold change caused an intensity judgment.
