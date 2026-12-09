# What survives four different checks?

**Phases 20173–23172** contain 3,000 questions, 12,000 individual checks and 3,000 written conclusions. We analyzed 24,210 previously published case records across ten settings. All 3,000 questions and their decision rules were posted on GitHub before this analysis was scored. The checks within a series challenge the same proposition in different ways. Many share observations, so these are descriptive tests using existing data. [Browse every series](../results/question_series/README.md) · [Registration commit](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/e6b2c6c9a690a1084f1bafa3536fcb037c00072b) · [Reproduce the results](../reproducibility/question_series/README.md)

## The water-exchange result survived. Some information still went missing.

In phase **20473**, we followed water molecules in a 3.2 Å shell around a sodium ion, within a 60° cone pointing toward its named chloride. We asked whether replacement was more frequent when the cone held at least two waters in each of two snapshots. Replacement means at least one water left and another entered beyond the net count change. [Original identity measurements](ION_SHAPE_COMPRESSION_19168_19170.md) · [Full four-check series](../results/question_series/browse/water_enrichment.md#phase-20473)

| Check | Result |
| --- | --- |
| Earlier checkpoints | Replacement occurred in 111/126 cases with the rule present and 210/430 with it absent. Difference +39.3 percentage points. |
| Later checkpoints | 129/143 (90.2%) with it present and 216/426 (50.7%) with it absent. Difference +39.5 points. |
| Match on the other three clues | The difference was +37.3 points across six comparable groups covering 556 of 569 later checkpoints. |
| Remove any single later checkpoint | The smallest possible difference was still +39.4 points. |

So this rule reliably identified frequent replacement **within this trajectory**. A second series asked whether it was safe to discard the two individual counts once their combined yes/no answer was known. All four checks failed the ten-point tolerance. Among later checkpoints where the combined rule was false, the replacement fraction was 80/136 when both counts were low and 80/178 when only the later count was high. Those groups would receive the same label despite a 13.9-point difference. Occupancy also constrains what a replacement can be. Testing whether the relationship travels to another simulation requires an independently generated trajectory. [Phase 20474](../results/question_series/browse/water_compression.md#phase-20474) · [Prior sign-reversal result](DISTINCT_QUESTIONS_19173_20172.md)

A third series used the same two measurements to forecast exchange. It beat the frequency baseline with both clues visible and with either single clue missing throughout the test. When the missing clue could vary from case to case in whichever way produced the greater error, Brier error rose to **0.284**, above the **0.240** baseline. That last check is a worst-case sensitivity bound. We did not observe such a missing-data process in the physical simulation. [Phase 20476](../results/question_series/browse/water_erasure.md#phase-20476)

## Comparing sphere math with ordinary math

We took the event rate for a specified two-clue rule and the overall event rate from the same source split, both with half-count smoothing. The ordinary forecast averages these probabilities $p$ and $q$. The spherical forecast averages their angles:

$$
p_{\rm ordinary}=\frac{p+q}{2},\qquad
p_{\rm sphere}=\sin^2\!\left(\frac{\arcsin\sqrt p+\arcsin\sqrt q}{2}\right).
$$

Each series tested both Brier and log loss, first transferring estimates forward from calibration to evaluation, then reversing the roles of the splits. The reverse checks are retrospective. Of **600** series, sphere had lower error on all four checks in **143**, failed the improvement criterion on all four in **70**, gave mixed results in **359**, and lacked enough observations in **28**. In the forward Brier check alone, sphere improved 267 times, failed to improve 305 times, and 28 lacked support. The pooled-score comparisons use lower error as their endpoint, with tiny differences at or below the registered tolerance treated as failure to improve. Reading a count of wins as an effect size would be misleading. [Summary table](../results/question_series/summary.tsv) · [All scores](../results/question_series/checks.tsv.gz)

The water rule from phase 20473 was one of the 143 four-check successes. Forward Brier error decreased from **0.21748** with the ordinary midpoint to **0.21624** with the spherical midpoint. Forward log loss decreased from 0.62397 to 0.62079. Both reverse comparisons also improved. The earlier study compared midpoints of *two clue-specific estimates*. This study pools a *rule-specific estimate with the overall rate*. The two studies test different formulas for the inputs to the midpoint. [Phase 20475](../results/question_series/browse/water_sphere.md#phase-20475)

## How much can a compressed record tell us?

Suppose a group of $n$ cases includes $a$ primary events and $b$ companion events. If only the two counts survive, the number of cases with both events may be any integer from $\max(0,a+b-n)$ to $\min(a,b)$. Keeping marginal counts within distinct clue patterns can narrow that range. The lower and upper bounds add across disjoint groups. They describe information lost by discarding pairings and differ from statistical confidence intervals.

In phase **21697**, 110 of 140 later simulation cases satisfying the rule recovered the known ion-pair lifetime within a factor of two using the ordinary method. With pooled counts, anywhere from **0 to 13** of those 110 could also have had an unresolved spherical fit. Keeping counts for the five-clue patterns narrowed the answer to **0 to 2**, below the ten-percentage-point tolerance. The full paired records reveal that the number was **zero**. This example shows exactly what extra detail bought us and which uncertainty still remained. [Phase 21697](../results/question_series/browse/lifetime_overlap.md#phase-21697) · [Known-lifetime simulation design](ION_PAIR_LIFETIMES_15159_16158.md)

Every series also carries an ordinary integer and an equivalent point on the UAD sphere encoding the ordered pattern of its four check results. We added this representation after scoring and decoded all 3,000 records independently. The batch used 36 of the 81 possible patterns. A reader can recover *which* checks passed, failed or lacked support from either code. The case counts and error sizes live in the evidence table. The mapping provides an exact representation of the decisions and adds no evidence about how the physical system works. [Coordinates for every phase](../results/question_series/sphere_codes.tsv.gz) · [Map and inverse](../reproducibility/question_series/README.md#the-ordinary-and-spherical-decision-codes)

## What the conclusions mean

| Question asked | Phases | All four passed | All four failed | Mixed | Incomplete without mixed evidence |
| --- | ---: | ---: | ---: | ---: | ---: |
| Does a two-clue rule mark a higher event rate? | 600 | 194 | 160 | 179 | 67 |
| Does it preserve event rates within ten percentage points? | 600 | 11 | 220 | 196 | 173 |
| Does sphere pooling improve both losses in both directions? | 600 | 143 | 70 | 359 | 28 |
| Does its forecast survive loss of a measurement? | 600 | 25 | 82 | 485 | 8 |
| Do compressed counts sufficiently narrow possible overlap? | 600 | 43 | 383 | 87 | 87 |
| **Total** | **3,000** | **416** | **915** | **1,306** | **363** |

A mixed series contains at least one pass and one failure. It can also contain a check with inadequate support. An incomplete series has at least one unsupported check and no observed split between passes and failures. If the precise question demands **all four**, one failure settles the compound answer. That gave **416 yes, 2,408 no and 176 undetermined**. Across individual checks there were 4,425 passes, 6,543 failures and 1,032 with insufficient support. Each series includes the question, counts, scores, conclusion and responses to Who, What, Where, Why, When, How, If and Can. [Individual conclusions](../results/question_series/phases.tsv.gz) · [Check evidence](../results/question_series/checks.tsv.gz) · [Browse by setting and question](../results/question_series/README.md)

Water received 400 phases and the rotary pump 200 because fewer pairs of pump measurements make observably distinct rules. Each of the other eight settings received 300. Cases include related checkpoints in shared simulations, human reports collected in different protocols and exactly enumerated finite models. Some outcomes impose logical constraints by definition. In particular, bounds based solely on marginal counts deliberately set aside physical or definitional knowledge about which events can coexist. No new independent trajectory, biological intervention or paired ion-and-human-experience measurement was made. This batch answers questions about these records and models. The origin of conscious experience remains open. [Source definitions and cohort limitations](../reproducibility/distinct_questions/README.md)
