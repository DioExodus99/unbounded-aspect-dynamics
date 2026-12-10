# Same total salt, different recipes: what changed for the same tasters?

**Phases 60,205–65,204 · December 10, 2026**

In a panel of 49 people recalling the start of two mixtures, 27 described S13 as salty and 18 described S12 as salty. Each recipe had the same total programmed salt. S13 delivered a larger share early. It also replaced the acid in S12 with lemon flavoring. The records support a difference in reports for this pair. A salt-timing explanation, a background-flavor explanation and an interaction all remain possible.

## First look at the pump, then the people

Among the 91 pairs of original recipes, 10 pairs redistributed at least one ingredient over time while holding its 30-second total fixed. Two pairs redistributed two channels apiece. Every eligible pair also changed another ingredient. None held the other four channels fixed second by second. Of the 10 pairs, S12/S13 was the only one with equal total salt and different salt quantities in the first ten seconds.

S12 provided 190 of 800 salt units in seconds 1–10 (23.75%). S13 provided 270 of 800 (33.75%). Over all 30 seconds S12 had 800 programmed acid units and zero lemon units, whereas S13 had zero acid units and 800 lemon units. This compares settings within each pump channel. Quantities from different channels are not chemically interchangeable. Neither recipe supplied a measurement of sodium at the tongue during the same tasting. [All five channel histories summarized by pair](summary.json)

## Primary paired result and two live panels

The primary endpoint was specified before opening the paired reports. The outcome is whether the person selected “salty” for the beginning. The panel naming a dominant taste and the panel checking all applicable tastes reported live. For them we used selection for at least 20% of their own first reporting third. Consumers were assigned to different panels; a live reporting third and a remembered beginning use different clocks.

| Report | People | Salty on S12 | Salty on S13 | Only S12 / only S13 | S13 minus S12, percentage points (approx. 95% interval) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Recalled after tasting | 49 | 18 | 27 | 1 / 10 | +18.4 (+5.7 to +31.0) |
| Dominant taste live | 50 | 26 | 33 | 4 / 11 | +14.0 (−1.2 to +29.2) |
| All applicable tastes live | 50 | 31 | 42 | 2 / 13 | +22.0 (+7.6 to +36.4) |

In the recall panel, 17 people selected salty on both recipes and 21 selected it on neither. All four participant subsets gave a positive difference in the primary comparison. The other panels' estimates also pointed toward S13. The dominant-taste interval included zero. The intervals describe variation across tasters for these fixed recipes. Presentation order and recipe background remain alternative explanations.

The previous recognition result pooled the two recipes. Of the 22 recall participants who had named simple salt, 7 selected “salty” on S12 and 14 on S13. Among the seven who gave another answer to the simple salt sample, the counts were 0 and 1. The 20 who never received simple salt contributed 11 and 12 selections. This unpacks the earlier result from the same people. For these two recipes, each person's S12 report also improved held-out prediction of the S13 report over a marginal baseline (Brier gain 0.0794 in the recall panel). [Paired data and all estimates](summary.json)

## Look from four unusual standpoints

**Taster and pump operator.** Across the entire tasting, 29 of 49 recall participants selected lemon for S12, which had no programmed lemon, and 14 selected acid for S13, which had no programmed acid. Eight did both. If we randomly paired the two lists of people while preserving both totals, the expected overlap would be 8.29. The striking descriptions were real recorded selections. Their overlap was close to what the two common individual selections would predict. The comparable numbers were 5 observed versus 3.96 expected for live dominance and 8 versus 7.68 for live applicability. Familiar descriptions can match more than one mixture. No one in the archive was asked what they meant by choosing a particular word.

**Observer watching only salt.** In the recall panel 38 people gave the same salty-beginning response on both recipes. Three of those nevertheless went from “acid” without “lemon” at the start of S12 to “lemon” without “acid” on S13. Two belonged to the 17 who reported salt both times, and one to the 21 who reported it neither time. One person with stable salt reports made the reverse switch. An answer about one part of the experience can stay constant while the rest of the person's description changes.

**Observer who knows what the pumps never delivered.** Across the two salt-free programs S04 and S05, one of 49 recall participants selected “salty” and “mint” in the same reported period. Neither ingredient was programmed. In the live check-all panel three of 50 people met the same-period rule; in the dominant-taste panel none of 50 did. Nobody met it on both salt-free programs in any panel. Period overlap permits selections at different instants. These sparse observations do not identify the source of a sensation or establish an anomaly beyond chance. [Three combinations, decisions fixed before calculation](../../../reproducibility/taste_redistribution/UNUSUAL_PROTOCOL.md)

**Reader who never tasted the samples.** Hide the recipe names and give a fixed rule just the acid and lemon words from each person's two reports. Assign the more lemon-relative-to-acid report to S13. Record ties explicitly. This reverses the question from “what word did the person choose?” to “how much can someone reconstruct from the words alone?”

| Reports available to the reader | Correct recipe ordering | Tied | Reversed | Score with half credit per tie (approx. 95% interval) |
| --- | ---: | ---: | ---: | ---: |
| Recalled after tasting | 21 | 23 | 5 | 66.3% (56.9–75.8%) |
| Dominant taste live | 30 | 14 | 6 | 74.0% (64.0–84.0%) |
| All applicable tastes live | 29 | 18 | 3 | 76.0% (67.3–84.7%) |

The rule knew the recipes' ingredient mappings but did not use serving order, participant identity, or true recipe labels to break ties. Random assignment has expected score 50%. These are scores for a rule on this pair, with many ambiguous individual records. No prospective human reader was tested. [Reverse-reading rule](../../../reproducibility/taste_redistribution/REVERSE_READING.md) · [All supplemental numbers](unusual.json)

## Two missing combinations determine the next experiment

Use the salt schedule from the row and the complete background of other flavors from the column. The cells describe the fraction reporting a salty beginning.

| Salt schedule | S12 background, contains acid | S13 background, contains lemon |
| --- | --- | --- |
| S12, less salt early | 18/49 observed | Missing |
| S13, more salt early | Missing | 27/49 observed |

The two diagonal values alone permit an equal-background salt contrast anywhere from **−40.8 to +59.2 percentage points** as the two missing rates vary from 0 to 1. This is an exact mathematical range for completing a table at the observed diagonal rates. It is separate from the sampling interval for the difference between the observed recipes, and it takes no account of presentation order. The project's spherical chart recovers both observed rates exactly in real arithmetic. It cannot supply the missing crossed tastings. The bound and attainability of every value in it were checked in Lean. [Derivation](../../../reproducibility/taste_redistribution/MISSING_CELLS.md) · [Lean proof](../../../reproducibility/taste_redistribution/CrossedSchedules.lean)

For the simplest salt-only question, keep the flavor background identical, blind the recipe codes, vary only salt timing at equal total and counterbalance order. To test whether the background changes the timing effect, run all four schedule/background combinations with the same people. An identical-program repeat helps quantify ordinary answer changes. Measuring oral sodium on the same tasting would address whether programmed delivery reached the mouth as intended. Busch and colleagues previously found greater saltiness for early two-second NaCl pulses in a controlled gustometer experiment. Our outcome here is how often someone selected a descriptor for a mixture. It addresses a different comparison. [Prior controlled salt-pulse study](https://doi.org/10.1093/chemse/bjp007)

## Browse the 5,000 phases

All 5,000 questions and all 20,000 participant-fold checks were computable. They share a dataset of 149 people and 10 eligible recipe pairs. The table includes paired counts, the two ordinary components, the result, the spherical point, the fold sizes and four checks for each phase. Use the [phase reader](../../../reproducibility/taste_redistribution/phase.py) for a single card with its prerequisite, eight perspectives, answer and open branch. The four supplementary perspectives are additional analyses outside the numbered grid.

| Recipe pair | Ingredient redistributed at fixed total | Phase records |
| --- | --- | --- |
| S01-S11 | Sweet | [60,205–60,454](phases_60205_60454.tsv) · [60,455–60,704](phases_60455_60704.tsv) |
| S01-S14 | Lemon | [60,705–60,954](phases_60705_60954.tsv) · [60,955–61,204](phases_60955_61204.tsv) |
| S02-S09 | Sweet, Lemon | [61,205–61,454](phases_61205_61454.tsv) · [61,455–61,704](phases_61455_61704.tsv) |
| S03-S09 | Salty, Sweet | [61,705–61,954](phases_61705_61954.tsv) · [61,955–62,204](phases_61955_62204.tsv) |
| S03-S11 | Lemon | [62,205–62,454](phases_62205_62454.tsv) · [62,455–62,704](phases_62455_62704.tsv) |
| S04-S05 | Lemon | [62,705–62,954](phases_62705_62954.tsv) · [62,955–63,204](phases_62955_63204.tsv) |
| S06-S07 | Acid | [63,205–63,454](phases_63205_63454.tsv) · [63,455–63,704](phases_63455_63704.tsv) |
| S10-S13 | Lemon | [63,705–63,954](phases_63705_63954.tsv) · [63,955–64,204](phases_63955_64204.tsv) |
| S11-S14 | Sweet | [64,205–64,454](phases_64205_64454.tsv) · [64,455–64,704](phases_64455_64704.tsv) |
| S12-S13 | Salty | [64,705–64,954](phases_64705_64954.tsv) · [64,955–65,204](phases_64955_65204.tsv) |

Michel Visalli and Noëlle Béno published the original dataset under CC BY 4.0. Béno, Nicolle and Visalli described how it was collected. UAD reanalyzed those public records. [Dataset](https://data.mendeley.com/datasets/3j6h7mrxnf/1) · [Methods paper](https://doi.org/10.1016/j.dib.2023.109271) · [Frozen phase protocol](../../../reproducibility/taste_redistribution/PROTOCOL.md) · [Replay instructions](../../../reproducibility/taste_redistribution/README.md)
