# Can sweetness predict saltiness? Can saltiness predict sweetness?

**Phases 50,201–55,200 · Taste and sensory reporting · Exploratory analysis of existing human data**

A person's report of a sweet finish gave little help in forecasting whether that person would report a salty beginning the next time the same recipe was served. The average gain was small, its uncertainty interval included zero, and the forecast improved in only one of the four recipes. Reversing the question also gave an inconclusive answer.

## What changed when we moved the words?

The [previous phase](../fixed_salt/README.md) found individual changes of answer even on an identical repeat. We took the four words “can sweetness predict saltiness” and enumerated their 24 orders. Swapping the two taste words gives “can saltiness predict sweetness.” These readings exchange what we know and what we want to forecast. We specified the time windows, comparison model and uncertainty calculation [before scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/b763e7472e0fc2dae19f1a809f01b1420a7608c6). Both forecasts proceed from the first presentation to the later repeat.

In the primary analysis, 49 people each tasted four recipes twice. On each occasion they later marked descriptors for the beginning, middle and finish as they remembered them. We first used the person's original salt report at the finish to forecast their salt report at the next beginning. We then added one clue, whether they had reported sweetness at the original finish. The prediction models learned from other people. This comparison measures the extra information in the clue.

| Forecast across the four recipes | Baseline error | Error with extra clue | Gain in Brier score (95% interval) |
|---|---:|---:|---:|
| Original sweet finish → repeat salty beginning | 0.07414 | 0.07313 | +0.00102 (−0.00703 to +0.00907) |
| Original salty beginning → repeat sweet finish | 0.09549 | 0.09673 | −0.00124 (−0.00668 to +0.00419) |
| Forward gain minus reverse gain | | | +0.00226 (−0.00762 to +0.01214) |

![Both forecast gains lie close to zero, and both 95% intervals cross zero.](directional_gains.png)

A positive gain means less error. Each baseline uses the original report of the target descriptor at the source period. Four-fold validation holds out people, keeping their tastings together. The 95% intervals use a full refit after each participant deletion, conditioning on these four recipes. The repeat salty beginning was selected on 15 of 196 person–recipe occasions, and the repeat sweet finish on 21 of 196. Different target frequencies affect the scale of prediction errors.

| Recipe | Sweet finish → salty beginning gain | Salty beginning → sweet finish gain |
|---|---:|---:|
| S02 | +0.00827 | −0.00275 |
| S08 | −0.00138 | −0.00010 |
| S11 | −0.00271 | −0.00005 |
| S14 | −0.00011 | −0.00206 |

## What the other comparisons establish

The 5,000 numbered questions cross four repeated recipes, five reporting rules, five cue descriptors, five target descriptors and ten combinations of original and repeat periods. Each has four checks: the cue alone versus a marginal forecast, the cue beyond the original target report, same-person versus different-person joint selection, and the corresponding reverse forecast. The three retrospective rules reuse one panel of 49. Two separate live-report panels contributed 50 people each. This yields 149 people and 1,192 tasting occasions in the repeated-program analysis. The live methods and retrospective reports have different definitions of a period and selection.

In the 4,000 questions with different cue and target descriptors, the extra clue reduced held-out error in 1,402 and increased it in 2,598. The other 1,000 added the same descriptor twice and tied by construction. Many questions reuse observations and nested thresholds. These counts describe how this particular predictor behaved across settings. They do not estimate the probability that two tastes interact.

For every phase, the standard joint table retains the four possible combinations of original cue and repeated target. We also encoded the two marginal report rates using the direct UAD spherical DNE map and recovered both rates in all 5,000 phases. The sphere coordinates carry the same information about those two rates. The same-person checks require pairing information from the original observations.

## Which branch opens now?

The main result leaves the value of this predictive clue unresolved. In each of the four recipes, actual oral salt arrival and a person's immediate experience in the first seconds remain unmeasured. All participants saw the same complex-recipe order. Stable reporting habits, other tastes and session position are possible explanations for a cross-tasting association. An archived “beginning” response is a retrospective judgment.

The next test addresses a different uncertainty. Use a common beginning and salt program, randomize the later sweetness while holding the other channels fixed, and include blinded identical repeats. Verify delivery timing, lock an early salt judgment before the endings diverge, then ask about that same beginning again after tasting. The two answers let us ask whether the remembered beginning changes when the earlier recorded answer and measured beginning agree. A change confined to later recall would direct attention to reporting or memory. A difference already present before the endings diverge would call for a check of delivery, carryover, anticipation and blinding. Neither outcome alone identifies the origin of a point of view. [Existing pilot design](../../../reproducibility/taste_awareness/LAB_DESIGNS.md)

## Browse all 5,000 phases

Each link opens 250 full questions and their four numeric checks. “Any”, “moderate” and “strong” are retrospective report thresholds. “Dominant” and “applicable” use the live panels. To open a single phase with the eight project perspectives, run the reader with its phase number. [Replay and phase reader](../../../reproducibility/taste_direction/README.md) · [24 word orders](word_orders.txt) · [Exact pooled estimates](summary.json)

| Recipe | Any | Moderate | Strong | Dominant | Applicable |
|---|---|---|---|---|---|
| S02 | [50,201–50,450](phases_50201_50450.tsv) | [50,451–50,700](phases_50451_50700.tsv) | [50,701–50,950](phases_50701_50950.tsv) | [50,951–51,200](phases_50951_51200.tsv) | [51,201–51,450](phases_51201_51450.tsv) |
| S08 | [51,451–51,700](phases_51451_51700.tsv) | [51,701–51,950](phases_51701_51950.tsv) | [51,951–52,200](phases_51951_52200.tsv) | [52,201–52,450](phases_52201_52450.tsv) | [52,451–52,700](phases_52451_52700.tsv) |
| S11 | [52,701–52,950](phases_52701_52950.tsv) | [52,951–53,200](phases_52951_53200.tsv) | [53,201–53,450](phases_53201_53450.tsv) | [53,451–53,700](phases_53451_53700.tsv) | [53,701–53,950](phases_53701_53950.tsv) |
| S14 | [53,951–54,200](phases_53951_54200.tsv) | [54,201–54,450](phases_54201_54450.tsv) | [54,451–54,700](phases_54451_54700.tsv) | [54,701–54,950](phases_54701_54950.tsv) | [54,951–55,200](phases_54951_55200.tsv) |

Data by Michel Visalli and Noëlle Béno, version 1, CC BY 4.0. The data paper describes the panels and timing procedures. The numbered analyses are our own. [Dataset](https://doi.org/10.17632/3j6h7mrxnf.1) · [Béno, Nicolle and Visalli, methods paper](https://doi.org/10.1016/j.dib.2023.109271)
