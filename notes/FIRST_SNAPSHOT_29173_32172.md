# Can a starting snapshot tell us which water around sodium will be replaced?

**The prespecified distance clue ranked waters at 51.7%, close to the 50% chance reference. A nearby-water clue did better inside the channel simulation, then lost to the simpler forecast in all four time blocks of a different salt-water simulation.** The earlier result about recognizing turnover using two snapshots still stands. Predicting individual water turnover from one snapshot is a harder test. [Original occupancy study](QUESTION_TREE_23173_26172.md) · [All 3,000 questions](../results/first_snapshot/README.md)

## What was measured

We followed named water oxygens around sodium and potassium in two public NavMs molecular-dynamics trajectories. Starting positions determined which ions and waters qualified, which chloride gave the direction, and every predictor. From the next snapshots we recorded whether the original water was outside the region and whether a new water was present. This definition of turnover allows several waters to enter or leave and does not pair an incoming molecule to a particular outgoing one. A water can also leave and return between saved snapshots.

The 600 question trees compare two ions, three horizons (50, 100 and 200 ps), two regions (the full shell or its chloride-facing cone), two outcomes, five starting clues and five baseline models. The five phases in each tree test forecast accuracy, ability to rank waters around the same ion, sphere versus ordinary pooling, generalization to excluded ions, and training on the other species. Each phase has four chronological checks and the Who, What, Where, Why, When, How, If and Can perspectives. Inputs comprise 74,908 starting water–region records across both species and 64 anchor times per species. A water can contribute to both regions and many times. [Protocol registered before extracting or scoring the new cases](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/6b174e768a1d98e608972fa1bc1e6c66c7ec98f1) · [Trofimov, Chugunov and Vassilevski, coordinate source](https://doi.org/10.5281/zenodo.14979942)

## The primary answer

At the start of each sodium observation, the clue was whether a water lay farther from the ion than the median water in the chloride-facing cone. At 50 ps, 2,794 of 3,581 original-water cases met the turnover definition. Across 91 sodium ions, only 72 ion–time groups contained both a positive and a negative outcome and could tell us which water the model ranked higher. Equal-weight within-group concordance was **51.7%**, counting tied predictions as half correct. The descriptive block-bootstrap interval was **44.2%–61.7%**. Shuffling outcomes within the same ion and time gave a one-sided permutation probability of **0.3905**. These tests condition on the fitted model and one trajectory. [Primary estimates, uncertainty and permutation counts](../results/first_snapshot/primary.json)

On identical cases the occupancy baseline had Brier error **0.169629**, ordinary pooling with radial rank **0.169650**, and sphere pooling **0.169650** when rounded to six decimal places. Lower error is better. The ordinary model improved in two windows and worsened in two. The sphere model's very small advantage over ordinary pooling at full precision did not restore an advantage over the baseline overall. Our data leave room for small effects in either direction. [Primary five phases](../results/first_snapshot/browse/phases_29173.md#phase-29173)

## A secondary clue and a test in another system

One prespecified clue was whether the tagged water had another water oxygen within 0.285 nm at the start. In the full sodium shell at 50 ps, that clue reduced Brier error and improved within-ion ranking in all four later NavMs windows. It also improved Brier error in all four windows when each test ion was excluded from fitting. We selected this clue for a separate test after seeing these results. Before scoring the second dataset, we froze the model, clue, cutoffs, comparator and decision rule. The target is Toyota Research Institute's bulk NaCl trajectory, previously used by UAD for other analyses. [Local phases 29498–29502](../results/first_snapshot/browse/phases_29473.md#phase-29498) · [Dated transfer plan](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/51dc2fadcb273fc2824f16918a5e82e9eee8d0b2) · [Toyota source](https://github.com/TRI-AMDD/htp_md/tree/4076e9baa8d2da0c9ee250bd2b75daa58d03986a/tests/test_data/nacl_water)

| Frozen NavMs model, applied to bulk salt water | Water cases | Informative ion–times | Occupancy Brier | Ordinary Brier | Sphere Brier | Within-ion ranking |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Distance rank, sodium cone | 646 | 12 | 0.110957 | 0.110947 | 0.110949 | 56.3% |
| Nearby water, full sodium shell | 2,270 | 214 | 0.124393 | 0.124921 | 0.124890 | 49.3% |

The radial model had too few informative groups in every external window (0, 4, 4 and 4), and its Brier advantage changed sign. The nearby-water model had adequate support and **worse Brier error than occupancy alone in four out of four windows**. Sphere pooling reduced that model's error slightly, but the occupancy baseline still scored best. Neither model met the transfer criterion. [All external windows and support](../results/first_snapshot/transfer/toyota.tsv) · [Original water IDs and outcomes in the external test](../results/first_snapshot/transfer/tagged_cases.tsv.gz)

A descriptive check after scoring illustrates why replication matters. With exactly six original waters in the shell, NavMs turnover occurred in **83.1%** of cases with a nearby water versus **80.4%** without one. In the bulk simulation the corresponding figures were **86.1%** and **87.1%**. This reversal in one occupancy stratum does not isolate the influence of the membrane, the electrolyte model or concentration. [Observed rates and frozen predictions for every measured occupancy](../results/first_snapshot/transfer/calibration_by_occupancy.tsv)

## What the full series showed

| Question asked in each of 600 settings | Passed all four | Failed all four | Mixed, all windows supported | At least one window lacked support |
| --- | ---: | ---: | ---: | ---: |
| Extra clue improves ordinary Brier score | 216 | 37 | 347 | 0 |
| Extra clue ranks waters around the same ion | 168 | 27 | 255 | 150 |
| Sphere improves on ordinary Brier score | 158 | 10 | 432 | 0 |
| Extra clue helps on excluded ion identities | 178 | 67 | 355 | 0 |
| Extra clue helps after training on the other species | 179 | 224 | 197 | 0 |
| **Total** | **899** | **365** | **1,586** | **150** |

The 12,000 window checks produced 7,278 passes, 4,372 failures and 350 insufficient-support results. These overlapping comparisons describe this study's settings. Their count is not evidence for 899 independent discoveries. In 47 phases, insufficient support left the compound question undetermined; in the other 103 incomplete series a supported failure settled the four-window question. A numerical gain can be very small. [Complete scores](../results/first_snapshot/checks.tsv.gz) · [Results by context and feature](../results/first_snapshot/summary.tsv)

## What work would change the answer?

1. **Collect independent trajectories under matched conditions.** Test the frozen neighbor and distance models on new seeds at the same concentration, temperature, water model and ion parameters. Compare those with runs that change one condition at a time. This would separate run-to-run instability from changes in the physical environment. Include multiple trajectories per condition and estimate uncertainty over runs.
2. **Save more frequent snapshots.** Record short gaps between frames so an excursion followed by a return can be distinguished from continuous residence. Keep same-ion ranking as an endpoint. A dataset with more mixed-outcome groups will be more informative than adding many nearly identical waters from the same frame. Decide in advance what improvement would be practically meaningful.
3. **Validate a physical measurement before a sensory study.** The prediction tests concern simulated oxygen identities. The independent physical question is whether a measurable signal distinguishes exchange from changes in occupancy or orientation at a known location. The human question still requires a validated local measurement and a person's report on the same fixed-dose trial. [Vacuum and tracer controls](VACUUM_HYDRATION_CONTROL.md) · [Paired sensory design](../reproducibility/experience_bridge/PAIRED_STUDY.md)
