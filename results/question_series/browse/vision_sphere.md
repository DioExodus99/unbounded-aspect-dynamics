# First-person visual reports · Spherical versus ordinary pooling

Every heading opens one four-test series. Score means ordinary loss minus spherical loss.

## Phase 21075

First-person visual reports. Outcome: an explicit seen report. Rule: both [a rightward spatial cue] and [the second target orientation code]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.60978535898882e-08 | 881 | Ordinary 0.2497556832, sphere 0.2497557293. Source rule groups 1524/3020, 448/1017. Destination 1352/2680, 411/881. |
| Forward log loss | fail | -9.26089704922362e-08 | 881 | Ordinary 0.6926581423, sphere 0.6926582349. Source rule groups 1524/3020, 448/1017. Destination 1352/2680, 411/881. |
| Reverse Brier loss | pass | 1.58817152845492e-07 | 881 | Ordinary 0.2495193515, sphere 0.2495191926. Source rule groups 1352/2680, 411/881. Destination 1524/3020, 448/1017. |
| Reverse log loss | pass | 3.18102779672813e-07 | 881 | Ordinary 0.6921854555, sphere 0.6921851374. Source rule groups 1352/2680, 411/881. Destination 1524/3020, 448/1017. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21080

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [a rightward spatial cue] and [the second target orientation code]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.27478373967982e-08 | 881 | Ordinary 0.2494545193, sphere 0.2494545321. Source rule groups 1364/3020, 467/1017. Destination 1248/2680, 430/881. |
| Forward log loss | fail | -2.56957454203288e-08 | 881 | Ordinary 0.6920590317, sphere 0.6920590574. Source rule groups 1364/3020, 467/1017. Destination 1248/2680, 430/881. |
| Reverse Brier loss | pass | 4.21176578613291e-08 | 881 | Ordinary 0.2481487389, sphere 0.2481486968. Source rule groups 1248/2680, 430/881. Destination 1364/3020, 467/1017. |
| Reverse log loss | pass | 8.44320965365242e-08 | 881 | Ordinary 0.6894412709, sphere 0.6894411865. Source rule groups 1248/2680, 430/881. Destination 1364/3020, 467/1017. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21085

First-person visual reports. Outcome: an explicit seen report. Rule: both [a rightward spatial cue] and [signed target contrast above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -8.41725966704843e-10 | 893 | Ordinary 0.2500026874, sphere 0.2500026882. Source rule groups 1481/3041, 491/996. Destination 1310/2668, 453/893. |
| Forward log loss | fail | -1.68406388834086e-09 | 893 | Ordinary 0.6931525719, sphere 0.6931525736. Source rule groups 1481/3041, 491/996. Destination 1310/2668, 453/893. |
| Reverse Brier loss | pass | 1.71797798209639e-10 | 893 | Ordinary 0.2499047888, sphere 0.2499047886. Source rule groups 1310/2668, 453/893. Destination 1481/3041, 491/996. |
| Reverse log loss | pass | 3.43795103496802e-10 | 893 | Ordinary 0.6929567477, sphere 0.6929567474. Source rule groups 1310/2668, 453/893. Destination 1481/3041, 491/996. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21090

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [a rightward spatial cue] and [signed target contrast above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.03274230278672e-08 | 893 | Ordinary 0.2495421311, sphere 0.2495421414. Source rule groups 1368/3041, 463/996. Destination 1269/2668, 409/893. |
| Forward log loss | fail | -2.08580455129947e-08 | 893 | Ordinary 0.6922357748, sphere 0.6922357957. Source rule groups 1368/3041, 463/996. Destination 1269/2668, 409/893. |
| Reverse Brier loss | pass | 8.9174326256547e-09 | 893 | Ordinary 0.2482199305, sphere 0.2482199216. Source rule groups 1269/2668, 409/893. Destination 1368/3041, 463/996. |
| Reverse log loss | pass | 1.78838673869919e-08 | 893 | Ordinary 0.6895842592, sphere 0.6895842413. Source rule groups 1269/2668, 409/893. Destination 1368/3041, 463/996. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21095

First-person visual reports. Outcome: an explicit seen report. Rule: both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.7122466212125e-09 | 901 | Ordinary 0.2500060883, sphere 0.250006092. Source rule groups 1462/3030, 510/1007. Destination 1311/2660, 452/901. |
| Forward log loss | fail | -7.42932526609508e-09 | 901 | Ordinary 0.6931594025, sphere 0.69315941. Source rule groups 1462/3030, 510/1007. Destination 1311/2660, 452/901. |
| Reverse Brier loss | pass | 1.15655762744638e-10 | 901 | Ordinary 0.249874911, sphere 0.2498749109. Source rule groups 1311/2660, 452/901. Destination 1462/3030, 510/1007. |
| Reverse log loss | pass | 2.31383356918968e-10 | 901 | Ordinary 0.6928969913, sphere 0.6928969911. Source rule groups 1311/2660, 452/901. Destination 1462/3030, 510/1007. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21100

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [a rightward spatial cue] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.68981053938877e-08 | 901 | Ordinary 0.249476581, sphere 0.2494766379. Source rule groups 1358/3030, 473/1007. Destination 1249/2660, 429/901. |
| Forward log loss | fail | -1.1462184124067e-07 | 901 | Ordinary 0.6921037607, sphere 0.6921038753. Source rule groups 1358/3030, 473/1007. Destination 1249/2660, 429/901. |
| Reverse Brier loss | pass | 2.01021288503966e-09 | 901 | Ordinary 0.2481301698, sphere 0.2481301678. Source rule groups 1249/2660, 429/901. Destination 1358/3030, 473/1007. |
| Reverse log loss | pass | 4.03362243606153e-09 | 901 | Ordinary 0.6894041819, sphere 0.6894041778. Source rule groups 1249/2660, 429/901. Destination 1358/3030, 473/1007. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21105

First-person visual reports. Outcome: an explicit seen report. Rule: both [a rightward spatial cue] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -6.45192366199865e-09 | 1590 | Ordinary 0.250102483, sphere 0.2501024895. Source rule groups 1065/2214, 907/1823. Destination 990/1971, 773/1590. |
| Forward log loss | fail | -1.29184141162142e-08 | 1590 | Ordinary 0.6933522829, sphere 0.6933522959. Source rule groups 1065/2214, 907/1823. Destination 990/1971, 773/1590. |
| Reverse Brier loss | fail | -1.66264391143756e-09 | 1590 | Ordinary 0.2499923363, sphere 0.249992338. Source rule groups 990/1971, 773/1590. Destination 1065/2214, 907/1823. |
| Reverse log loss | fail | -3.3269103028033e-09 | 1590 | Ordinary 0.6931318621, sphere 0.6931318654. Source rule groups 990/1971, 773/1590. Destination 1065/2214, 907/1823. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21110

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [a rightward spatial cue] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -6.24526311499007e-08 | 1590 | Ordinary 0.249562139, sphere 0.2495622015. Source rule groups 986/2214, 845/1823. Destination 940/1971, 738/1590. |
| Forward log loss | fail | -1.26123583576998e-07 | 1590 | Ordinary 0.6922763366, sphere 0.6922764627. Source rule groups 986/2214, 845/1823. Destination 940/1971, 738/1590. |
| Reverse Brier loss | pass | 1.63613282089248e-08 | 1590 | Ordinary 0.2482215147, sphere 0.2482214983. Source rule groups 940/1971, 738/1590. Destination 986/2214, 845/1823. |
| Reverse log loss | pass | 3.28199603050194e-08 | 1590 | Ordinary 0.6895874164, sphere 0.6895873836. Source rule groups 940/1971, 738/1590. Destination 986/2214, 845/1823. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21115

First-person visual reports. Outcome: an explicit seen report. Rule: both [the second target orientation code] and [signed target contrast above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.39404548910238e-08 | 843 | Ordinary 0.2500693869, sphere 0.2500694208. Source rule groups 1493/3018, 479/1019. Destination 1342/2718, 421/843. |
| Forward log loss | fail | -6.79960400207236e-08 | 843 | Ordinary 0.6932861221, sphere 0.6932861901. Source rule groups 1493/3018, 479/1019. Destination 1342/2718, 421/843. |
| Reverse Brier loss | pass | 3.50427048489976e-10 | 843 | Ordinary 0.2499393661, sphere 0.2499393658. Source rule groups 1342/2718, 421/843. Destination 1493/3018, 479/1019. |
| Reverse log loss | pass | 7.00874913661664e-10 | 843 | Ordinary 0.6930259113, sphere 0.6930259106. Source rule groups 1342/2718, 421/843. Destination 1493/3018, 479/1019. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21120

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [the second target orientation code] and [signed target contrast above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -9.69511887438657e-10 | 843 | Ordinary 0.2495460825, sphere 0.2495460835. Source rule groups 1361/3018, 470/1019. Destination 1300/2718, 378/843. |
| Forward log loss | fail | -1.97743410534912e-09 | 843 | Ordinary 0.6922437017, sphere 0.6922437037. Source rule groups 1361/3018, 470/1019. Destination 1300/2718, 378/843. |
| Reverse Brier loss | pass | 1.51439172590973e-08 | 843 | Ordinary 0.2482469096, sphere 0.2482468945. Source rule groups 1300/2718, 378/843. Destination 1361/3018, 470/1019. |
| Reverse log loss | pass | 3.03068556917196e-08 | 843 | Ordinary 0.6896383117, sphere 0.6896382814. Source rule groups 1300/2718, 378/843. Destination 1361/3018, 470/1019. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21125

First-person visual reports. Outcome: an explicit seen report. Rule: both [the second target orientation code] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.02036259838923e-09 | 872 | Ordinary 0.250041786, sphere 0.25004179. Source rule groups 1483/3020, 489/1017. Destination 1325/2689, 438/872. |
| Forward log loss | fail | -8.04813649057934e-09 | 872 | Ordinary 0.6932308193, sphere 0.6932308274. Source rule groups 1483/3020, 489/1017. Destination 1325/2689, 438/872. |
| Reverse Brier loss | pass | 3.77180342514549e-10 | 872 | Ordinary 0.2499340895, sphere 0.2499340892. Source rule groups 1325/2689, 438/872. Destination 1483/3020, 489/1017. |
| Reverse log loss | pass | 7.54385887091757e-10 | 872 | Ordinary 0.6930153557, sphere 0.6930153549. Source rule groups 1325/2689, 438/872. Destination 1483/3020, 489/1017. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21130

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [the second target orientation code] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.62232799866469e-08 | 872 | Ordinary 0.2494060613, sphere 0.2494060976. Source rule groups 1361/3020, 470/1017. Destination 1241/2689, 437/872. |
| Forward log loss | fail | -7.29765450291353e-08 | 872 | Ordinary 0.6919613775, sphere 0.6919614505. Source rule groups 1361/3020, 470/1017. Destination 1241/2689, 437/872. |
| Reverse Brier loss | pass | 1.12364267168541e-07 | 872 | Ordinary 0.2481482613, sphere 0.2481481489. Source rule groups 1241/2689, 437/872. Destination 1361/3020, 470/1017. |
| Reverse log loss | pass | 2.25182660629208e-07 | 872 | Ordinary 0.6894399382, sphere 0.689439713. Source rule groups 1241/2689, 437/872. Destination 1361/3020, 470/1017. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21135

First-person visual reports. Outcome: an explicit seen report. Rule: both [the second target orientation code] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.47125307770057e-08 | 1593 | Ordinary 0.2498928337, sphere 0.2498928484. Source rule groups 1120/2223, 852/1814. Destination 995/1968, 768/1593. |
| Forward log loss | fail | -2.94606362638561e-08 | 1593 | Ordinary 0.6929328011, sphere 0.6929328306. Source rule groups 1120/2223, 852/1814. Destination 995/1968, 768/1593. |
| Reverse Brier loss | pass | 1.63740918879274e-08 | 1593 | Ordinary 0.2497464777, sphere 0.2497464614. Source rule groups 995/1968, 768/1593. Destination 1120/2223, 852/1814. |
| Reverse log loss | pass | 3.27651326070821e-08 | 1593 | Ordinary 0.6926400588, sphere 0.692640026. Source rule groups 995/1968, 768/1593. Destination 1120/2223, 852/1814. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21140

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [the second target orientation code] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.3511921803655e-08 | 1593 | Ordinary 0.2494888066, sphere 0.2494888201. Source rule groups 1000/2223, 831/1814. Destination 928/1968, 750/1593. |
| Forward log loss | fail | -2.72589744110263e-08 | 1593 | Ordinary 0.6921282033, sphere 0.6921282306. Source rule groups 1000/2223, 831/1814. Destination 928/1968, 750/1593. |
| Reverse Brier loss | pass | 6.47149556165516e-11 | 1593 | Ordinary 0.2481566795, sphere 0.2481566794. Source rule groups 928/1968, 750/1593. Destination 1000/2223, 831/1814. |
| Reverse log loss | pass | 1.29859456521331e-10 | 1593 | Ordinary 0.6894573847, sphere 0.6894573846. Source rule groups 928/1968, 750/1593. Destination 1000/2223, 831/1814. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21145

First-person visual reports. Outcome: an explicit seen report. Rule: both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.4416730848873e-08 | 841 | Ordinary 0.2496398687, sphere 0.2496398243. Source rule groups 1432/3000, 540/1037. Destination 1308/2720, 455/841. |
| Forward log loss | pass | 8.88481264116336e-08 | 841 | Ordinary 0.6924267852, sphere 0.6924266963. Source rule groups 1432/3000, 540/1037. Destination 1308/2720, 455/841. |
| Reverse Brier loss | pass | 4.55219635320248e-08 | 841 | Ordinary 0.2495940208, sphere 0.2495939753. Source rule groups 1308/2720, 455/841. Destination 1432/3000, 540/1037. |
| Reverse log loss | pass | 9.11347460830214e-08 | 841 | Ordinary 0.6923350703, sphere 0.6923349792. Source rule groups 1308/2720, 455/841. Destination 1432/3000, 540/1037. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21150

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.6822230231891e-08 | 841 | Ordinary 0.2494810089, sphere 0.2494810558. Source rule groups 1346/3000, 485/1037. Destination 1277/2720, 401/841. |
| Forward log loss | fail | -9.43408688947045e-08 | 841 | Ordinary 0.6921126362, sphere 0.6921127305. Source rule groups 1346/3000, 485/1037. Destination 1277/2720, 401/841. |
| Reverse Brier loss | pass | 2.76822142986077e-09 | 841 | Ordinary 0.2481337481, sphere 0.2481337454. Source rule groups 1277/2720, 401/841. Destination 1346/3000, 485/1037. |
| Reverse log loss | pass | 5.55376877819924e-09 | 841 | Ordinary 0.6894113594, sphere 0.6894113538. Source rule groups 1277/2720, 401/841. Destination 1346/3000, 485/1037. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21155

First-person visual reports. Outcome: an explicit seen report. Rule: both [signed target contrast above the calibration median] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.5269677733929e-09 | 1519 | Ordinary 0.2497365568, sphere 0.2497365533. Source rule groups 1057/2232, 915/1805. Destination 973/2042, 790/1519. |
| Forward log loss | pass | 7.08528180570767e-09 | 1519 | Ordinary 0.692620101, sphere 0.6926200939. Source rule groups 1057/2232, 915/1805. Destination 973/2042, 790/1519. |
| Reverse Brier loss | pass | 3.18143039135244e-08 | 1519 | Ordinary 0.2496751169, sphere 0.2496750851. Source rule groups 973/2042, 790/1519. Destination 1057/2232, 915/1805. |
| Reverse log loss | pass | 6.36816019916608e-08 | 1519 | Ordinary 0.6924972797, sphere 0.692497216. Source rule groups 973/2042, 790/1519. Destination 1057/2232, 915/1805. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21160

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [signed target contrast above the calibration median] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.62520669977351e-08 | 1519 | Ordinary 0.249519853, sphere 0.2495198692. Source rule groups 1003/2232, 828/1805. Destination 973/2042, 705/1519. |
| Forward log loss | fail | -3.27989484461e-08 | 1519 | Ordinary 0.6921908465, sphere 0.6921908793. Source rule groups 1003/2232, 828/1805. Destination 973/2042, 705/1519. |
| Reverse Brier loss | pass | 1.64118930390256e-08 | 1519 | Ordinary 0.248188734, sphere 0.2481887175. Source rule groups 973/2042, 705/1519. Destination 1003/2232, 828/1805. |
| Reverse log loss | pass | 3.29326728110146e-08 | 1519 | Ordinary 0.6895216388, sphere 0.6895216059. Source rule groups 973/2042, 705/1519. Destination 1003/2232, 828/1805. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21165

First-person visual reports. Outcome: an explicit seen report. Rule: both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -8.00185573357481e-09 | 1606 | Ordinary 0.2499492581, sphere 0.2499492661. Source rule groups 1049/2196, 923/1841. Destination 952/1955, 811/1606. |
| Forward log loss | fail | -1.60140775085083e-08 | 1606 | Ordinary 0.6930456943, sphere 0.6930457104. Source rule groups 1049/2196, 923/1841. Destination 952/1955, 811/1606. |
| Reverse Brier loss | pass | 4.3011129935433e-09 | 1606 | Ordinary 0.2498259065, sphere 0.2498259022. Source rule groups 952/1955, 811/1606. Destination 1049/2196, 923/1841. |
| Reverse log loss | pass | 8.60499738131182e-09 | 1606 | Ordinary 0.6927989608, sphere 0.6927989522. Source rule groups 952/1955, 811/1606. Destination 1049/2196, 923/1841. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21170

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: both [a cue-side switch from the previous trial] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.9589800593951e-08 | 1606 | Ordinary 0.2494247866, sphere 0.2494248462. Source rule groups 979/2196, 852/1841. Destination 905/1955, 773/1606. |
| Forward log loss | fail | -1.20159102112716e-07 | 1606 | Ordinary 0.6919992442, sphere 0.6919993644. Source rule groups 979/2196, 852/1841. Destination 905/1955, 773/1606. |
| Reverse Brier loss | pass | 4.12256630777375e-08 | 1606 | Ordinary 0.2481002992, sphere 0.248100258. Source rule groups 905/1955, 773/1606. Destination 979/2196, 852/1841. |
| Reverse log loss | pass | 8.27476459575038e-08 | 1606 | Ordinary 0.6893440872, sphere 0.6893440045. Source rule groups 905/1955, 773/1606. Destination 979/2196, 852/1841. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21175

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [a rightward spatial cue] and [the second target orientation code]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -6.15840711759574e-11 | 886 | Ordinary 0.2500211067, sphere 0.2500211068. Source rule groups 495/1016, 1477/3021. Destination 442/886, 1321/2675. |
| Forward log loss | fail | -1.23239418670096e-10 | 886 | Ordinary 0.6931894264, sphere 0.6931894265. Source rule groups 495/1016, 1477/3021. Destination 442/886, 1321/2675. |
| Reverse Brier loss | pass | 1.42600486974231e-10 | 886 | Ordinary 0.2499138718, sphere 0.2499138717. Source rule groups 442/886, 1321/2675. Destination 495/1016, 1477/3021. |
| Reverse log loss | pass | 2.85217627293832e-10 | 886 | Ordinary 0.6929749192, sphere 0.6929749189. Source rule groups 442/886, 1321/2675. Destination 495/1016, 1477/3021. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21180

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [a rightward spatial cue] and [the second target orientation code]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -6.9805432822978e-09 | 886 | Ordinary 0.2495067607, sphere 0.2495067676. Source rule groups 457/1016, 1374/3021. Destination 434/886, 1244/2675. |
| Forward log loss | fail | -1.40913928303732e-08 | 886 | Ordinary 0.6921643959, sphere 0.69216441. Source rule groups 457/1016, 1374/3021. Destination 434/886, 1244/2675. |
| Reverse Brier loss | pass | 6.44558648121851e-08 | 886 | Ordinary 0.2482087244, sphere 0.24820866. Source rule groups 434/886, 1244/2675. Destination 457/1016, 1374/3021. |
| Reverse log loss | pass | 1.29169386631212e-07 | 886 | Ordinary 0.6895615236, sphere 0.6895613944. Source rule groups 434/886, 1244/2675. Destination 457/1016, 1374/3021. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21185

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -6.01992619087e-08 | 992 | Ordinary 0.2499396195, sphere 0.2499396797. Source rule groups 453/992, 1519/3045. Destination 477/994, 1286/2567. |
| Forward log loss | fail | -1.2074113531213e-07 | 992 | Ordinary 0.6930264387, sphere 0.6930265594. Source rule groups 453/992, 1519/3045. Destination 477/994, 1286/2567. |
| Reverse Brier loss | pass | 2.18365496795769e-08 | 992 | Ordinary 0.2497715169, sphere 0.2497714951. Source rule groups 477/994, 1286/2567. Destination 453/992, 1519/3045. |
| Reverse log loss | pass | 4.37004962217102e-08 | 992 | Ordinary 0.6926901273, sphere 0.6926900836. Source rule groups 477/994, 1286/2567. Destination 453/992, 1519/3045. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21190

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -6.89210025439646e-08 | 992 | Ordinary 0.2495060446, sphere 0.2495061136. Source rule groups 437/992, 1394/3045. Destination 468/994, 1210/2567. |
| Forward log loss | fail | -1.39341829630268e-07 | 992 | Ordinary 0.6921631653, sphere 0.6921633047. Source rule groups 437/992, 1394/3045. Destination 468/994, 1210/2567. |
| Reverse Brier loss | pass | 3.67874897211351e-11 | 992 | Ordinary 0.2481538224, sphere 0.2481538224. Source rule groups 468/994, 1210/2567. Destination 437/992, 1394/3045. |
| Reverse log loss | pass | 7.38218375317956e-11 | 992 | Ordinary 0.6894516518, sphere 0.6894516517. Source rule groups 468/994, 1210/2567. Destination 437/992, 1394/3045. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21195

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.9108455363035e-10 | 897 | Ordinary 0.2500162893, sphere 0.2500162897. Source rule groups 482/995, 1490/3042. Destination 441/897, 1322/2664. |
| Forward log loss | fail | -7.82689579814644e-10 | 897 | Ordinary 0.6931797876, sphere 0.6931797884. Source rule groups 482/995, 1490/3042. Destination 441/897, 1322/2664. |
| Reverse Brier loss | pass | 1.98731642253591e-10 | 897 | Ordinary 0.2499075163, sphere 0.2499075161. Source rule groups 441/897, 1322/2664. Destination 482/995, 1490/3042. |
| Reverse log loss | pass | 3.9752812153182e-10 | 897 | Ordinary 0.6929622068, sphere 0.6929622064. Source rule groups 441/897, 1322/2664. Destination 482/995, 1490/3042. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21200

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.47558872620746e-08 | 897 | Ordinary 0.249459599, sphere 0.2494596138. Source rule groups 443/995, 1388/3042. Destination 413/897, 1265/2664. |
| Forward log loss | fail | -2.97952533756529e-08 | 897 | Ordinary 0.6920692786, sphere 0.6920693084. Source rule groups 443/995, 1388/3042. Destination 413/897, 1265/2664. |
| Reverse Brier loss | pass | 2.46906221301746e-08 | 897 | Ordinary 0.2481366691, sphere 0.2481366444. Source rule groups 413/897, 1265/2664. Destination 443/995, 1388/3042. |
| Reverse log loss | pass | 4.95967512614826e-08 | 897 | Ordinary 0.6894171344, sphere 0.6894170848. Source rule groups 413/897, 1265/2664. Destination 443/995, 1388/3042. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21205

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [a rightward spatial cue] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 8.1554502040504e-10 | 176 | Ordinary 0.2500079299, sphere 0.2500079291. Source rule groups 92/191, 1880/3846. Destination 81/176, 1682/3385. |
| Forward log loss | pass | 1.63254232354859e-09 | 176 | Ordinary 0.6931630556, sphere 0.693163054. Source rule groups 92/191, 1880/3846. Destination 81/176, 1682/3385. |
| Reverse Brier loss | fail | -4.86082807338306e-09 | 176 | Ordinary 0.2499147704, sphere 0.2499147752. Source rule groups 81/176, 1682/3385. Destination 92/191, 1880/3846. |
| Reverse log loss | fail | -9.74126823649613e-09 | 176 | Ordinary 0.6929767141, sphere 0.6929767238. Source rule groups 81/176, 1682/3385. Destination 92/191, 1880/3846. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21210

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [a rightward spatial cue] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.93948124069554e-09 | 176 | Ordinary 0.2495026811, sphere 0.2495026761. Source rule groups 89/191, 1742/3846. Destination 78/176, 1600/3385. |
| Forward log loss | pass | 9.94152604683052e-09 | 176 | Ordinary 0.6921561194, sphere 0.6921561095. Source rule groups 89/191, 1742/3846. Destination 78/176, 1600/3385. |
| Reverse Brier loss | fail | -1.23751401348571e-08 | 176 | Ordinary 0.2481831299, sphere 0.2481831423. Source rule groups 78/176, 1600/3385. Destination 89/191, 1742/3846. |
| Reverse log loss | fail | -2.49406746366532e-08 | 176 | Ordinary 0.6895104777, sphere 0.6895105027. Source rule groups 78/176, 1600/3385. Destination 89/191, 1742/3846. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21215

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.26465504735052e-12 | 940 | Ordinary 0.2500209149, sphere 0.2500209149. Source rule groups 500/1023, 1472/3014. Destination 451/940, 1312/2621. |
| Forward log loss | pass | 2.53053134002812e-12 | 940 | Ordinary 0.6931890422, sphere 0.6931890422. Source rule groups 500/1023, 1472/3014. Destination 451/940, 1312/2621. |
| Reverse Brier loss | fail | -5.1414630886093e-10 | 940 | Ordinary 0.2499342948, sphere 0.2499342953. Source rule groups 451/940, 1312/2621. Destination 500/1023, 1472/3014. |
| Reverse log loss | fail | -1.02950470370899e-09 | 940 | Ordinary 0.6930157649, sphere 0.6930157659. Source rule groups 451/940, 1312/2621. Destination 500/1023, 1472/3014. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21220

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [the second target orientation code] and [signed target contrast above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.65334129615036e-09 | 940 | Ordinary 0.2494606129, sphere 0.2494606166. Source rule groups 459/1023, 1372/3014. Destination 429/940, 1249/2621. |
| Forward log loss | fail | -7.371960153435e-09 | 940 | Ordinary 0.6920712841, sphere 0.6920712915. Source rule groups 459/1023, 1372/3014. Destination 429/940, 1249/2621. |
| Reverse Brier loss | pass | 4.08868479628843e-08 | 940 | Ordinary 0.2481532841, sphere 0.2481532432. Source rule groups 429/940, 1249/2621. Destination 459/1023, 1372/3014. |
| Reverse log loss | pass | 8.2151771829686e-08 | 940 | Ordinary 0.6894504069, sphere 0.6894503247. Source rule groups 429/940, 1249/2621. Destination 459/1023, 1372/3014. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21225

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -7.21618031995774e-09 | 864 | Ordinary 0.2500229151, sphere 0.2500229223. Source rule groups 520/1013, 1452/3024. Destination 433/864, 1330/2697. |
| Forward log loss | fail | -1.44466280049826e-08 | 864 | Ordinary 0.6931930871, sphere 0.6931931015. Source rule groups 520/1013, 1452/3024. Destination 433/864, 1330/2697. |
| Reverse Brier loss | fail | -3.14715753457762e-11 | 864 | Ordinary 0.2498644607, sphere 0.2498644607. Source rule groups 433/864, 1330/2697. Destination 520/1013, 1452/3024. |
| Reverse log loss | fail | -6.28860297169354e-11 | 864 | Ordinary 0.6928760894, sphere 0.6928760895. Source rule groups 433/864, 1330/2697. Destination 520/1013, 1452/3024. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21230

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [the second target orientation code] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -7.13130593466005e-09 | 864 | Ordinary 0.2494930975, sphere 0.2494931046. Source rule groups 455/1013, 1376/3024. Destination 413/864, 1265/2697. |
| Forward log loss | fail | -1.43962074483639e-08 | 864 | Ordinary 0.6921368322, sphere 0.6921368466. Source rule groups 455/1013, 1376/3024. Destination 413/864, 1265/2697. |
| Reverse Brier loss | pass | 9.14201092605538e-09 | 864 | Ordinary 0.2481701705, sphere 0.2481701614. Source rule groups 413/864, 1265/2697. Destination 455/1013, 1376/3024. |
| Reverse log loss | pass | 1.83344180948453e-08 | 864 | Ordinary 0.6894844189, sphere 0.6894844005. Source rule groups 413/864, 1265/2697. Destination 455/1013, 1376/3024. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21235

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [the second target orientation code] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.15986326099105e-09 | 175 | Ordinary 0.2500457086, sphere 0.2500457075. Source rule groups 96/190, 1876/3847. Destination 82/175, 1681/3386. |
| Forward log loss | pass | 2.31974905950949e-09 | 175 | Ordinary 0.6932386441, sphere 0.6932386418. Source rule groups 96/190, 1876/3847. Destination 82/175, 1681/3386. |
| Reverse Brier loss | fail | -1.37457205062752e-08 | 175 | Ordinary 0.2499418857, sphere 0.2499418995. Source rule groups 82/175, 1681/3386. Destination 96/190, 1876/3847. |
| Reverse log loss | fail | -2.7527604862243e-08 | 175 | Ordinary 0.6930309765, sphere 0.693031004. Source rule groups 82/175, 1681/3386. Destination 96/190, 1876/3847. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21240

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [the second target orientation code] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.40554656644387e-09 | 175 | Ordinary 0.2494901335, sphere 0.2494901379. Source rule groups 90/190, 1741/3847. Destination 82/175, 1596/3386. |
| Forward log loss | fail | -8.86363205054863e-09 | 175 | Ordinary 0.6921308578, sphere 0.6921308666. Source rule groups 90/190, 1741/3847. Destination 82/175, 1596/3386. |
| Reverse Brier loss | fail | -2.24243956736814e-11 | 175 | Ordinary 0.2481578353, sphere 0.2481578353. Source rule groups 82/175, 1596/3386. Destination 90/190, 1741/3847. |
| Reverse log loss | fail | -4.50172121801984e-11 | 175 | Ordinary 0.6894597044, sphere 0.6894597044. Source rule groups 82/175, 1596/3386. Destination 90/190, 1741/3847. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21245

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.62729349387314e-09 | 929 | Ordinary 0.2499381349, sphere 0.2499381322. Source rule groups 486/1030, 1486/3007. Destination 443/929, 1320/2632. |
| Forward log loss | pass | 5.26825771896e-09 | 929 | Ordinary 0.6930233811, sphere 0.6930233758. Source rule groups 486/1030, 1486/3007. Destination 443/929, 1320/2632. |
| Reverse Brier loss | pass | 1.69897943769204e-08 | 929 | Ordinary 0.2498361882, sphere 0.2498361712. Source rule groups 443/929, 1320/2632. Destination 486/1030, 1486/3007. |
| Reverse log loss | pass | 3.40059793657588e-08 | 929 | Ordinary 0.6928194908, sphere 0.6928194568. Source rule groups 443/929, 1320/2632. Destination 486/1030, 1486/3007. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21250

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.1396210815069e-08 | 929 | Ordinary 0.2494709297, sphere 0.2494709811. Source rule groups 454/1030, 1377/3007. Destination 432/929, 1246/2632. |
| Forward log loss | fail | -1.03876164669892e-07 | 929 | Ordinary 0.6920922634, sphere 0.6920923673. Source rule groups 454/1030, 1377/3007. Destination 432/929, 1246/2632. |
| Reverse Brier loss | pass | 9.93058099640898e-09 | 929 | Ordinary 0.2481321105, sphere 0.2481321005. Source rule groups 432/929, 1246/2632. Destination 454/1030, 1377/3007. |
| Reverse log loss | pass | 1.99392758970518e-08 | 929 | Ordinary 0.6894080449, sphere 0.6894080249. Source rule groups 432/929, 1246/2632. Destination 454/1030, 1377/3007. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21255

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.60309642572143e-07 | 178 | Ordinary 0.250088524, sphere 0.2500890843. Source rule groups 74/178, 1898/3859. Destination 97/197, 1666/3364. |
| Forward log loss | fail | -1.13091140019339e-06 | 178 | Ordinary 0.6933251451, sphere 0.693326276. Source rule groups 74/178, 1898/3859. Destination 97/197, 1666/3364. |
| Reverse Brier loss | pass | 1.52729578983823e-10 | 178 | Ordinary 0.2499022159, sphere 0.2499022158. Source rule groups 97/197, 1666/3364. Destination 74/178, 1898/3859. |
| Reverse log loss | pass | 3.05506731024252e-10 | 178 | Ordinary 0.6929516052, sphere 0.6929516049. Source rule groups 97/197, 1666/3364. Destination 74/178, 1898/3859. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21260

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.99437306067385e-07 | 178 | Ordinary 0.2495226157, sphere 0.2495231151. Source rule groups 71/178, 1760/3859. Destination 92/197, 1586/3364. |
| Forward log loss | fail | -1.02084114572687e-06 | 178 | Ordinary 0.6921975494, sphere 0.6921985702. Source rule groups 71/178, 1760/3859. Destination 92/197, 1586/3364. |
| Reverse Brier loss | pass | 1.59991664361314e-09 | 178 | Ordinary 0.24814588, sphere 0.2481458784. Source rule groups 92/197, 1586/3364. Destination 71/178, 1760/3859. |
| Reverse log loss | pass | 3.21199689068408e-09 | 178 | Ordinary 0.689435708, sphere 0.6894357048. Source rule groups 92/197, 1586/3364. Destination 71/178, 1760/3859. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21265

First-person visual reports. Outcome: an explicit seen report. Rule: at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.08846416602137e-08 | 179 | Ordinary 0.2499728491, sphere 0.2499728382. Source rule groups 92/206, 1880/3831. Destination 83/179, 1680/3382. |
| Forward log loss | pass | 2.18634412796348e-08 | 179 | Ordinary 0.6930927951, sphere 0.6930927732. Source rule groups 92/206, 1880/3831. Destination 83/179, 1680/3382. |
| Reverse Brier loss | pass | 3.36346077656202e-08 | 179 | Ordinary 0.2498537059, sphere 0.2498536723. Source rule groups 83/179, 1680/3382. Destination 92/206, 1880/3831. |
| Reverse log loss | pass | 6.73824948060897e-08 | 179 | Ordinary 0.6928545009, sphere 0.6928544335. Source rule groups 83/179, 1680/3382. Destination 92/206, 1880/3831. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21270

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: at least one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -9.86374365519183e-09 | 179 | Ordinary 0.2494865792, sphere 0.249486589. Source rule groups 91/206, 1740/3831. Destination 85/179, 1593/3382. |
| Forward log loss | fail | -1.9943416806889e-08 | 179 | Ordinary 0.6921236891, sphere 0.692123709. Source rule groups 91/206, 1740/3831. Destination 85/179, 1593/3382. |
| Reverse Brier loss | pass | 6.32587426885323e-10 | 179 | Ordinary 0.2481577947, sphere 0.2481577941. Source rule groups 85/179, 1593/3382. Destination 91/206, 1740/3831. |
| Reverse log loss | pass | 1.26885946194477e-09 | 179 | Ordinary 0.6894596203, sphere 0.6894596191. Source rule groups 85/179, 1593/3382. Destination 91/206, 1740/3831. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21275

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [a rightward spatial cue] and [the second target orientation code]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.52749530088781e-08 | 1767 | Ordinary 0.2498669027, sphere 0.249866948. Source rule groups 943/2033, 1029/2004. Destination 853/1767, 910/1794. |
| Forward log loss | fail | -9.07647887959939e-08 | 1767 | Ordinary 0.6928810078, sphere 0.6928810986. Source rule groups 943/2033, 1029/2004. Destination 853/1767, 910/1794. |
| Reverse Brier loss | pass | 2.23640400642822e-08 | 1767 | Ordinary 0.2496434086, sphere 0.2496433862. Source rule groups 853/1767, 910/1794. Destination 943/2033, 1029/2004. |
| Reverse log loss | pass | 4.47490428046038e-08 | 1767 | Ordinary 0.6924338959, sphere 0.6924338511. Source rule groups 853/1767, 910/1794. Destination 943/2033, 1029/2004. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21280

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [a rightward spatial cue] and [the second target orientation code]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -7.49228401542013e-10 | 1767 | Ordinary 0.2494664928, sphere 0.2494664935. Source rule groups 924/2033, 907/2004. Destination 864/1767, 814/1794. |
| Forward log loss | fail | -1.5112329165845e-09 | 1767 | Ordinary 0.6920831354, sphere 0.6920831369. Source rule groups 924/2033, 907/2004. Destination 864/1767, 814/1794. |
| Reverse Brier loss | pass | 1.374568259771e-07 | 1767 | Ordinary 0.2482204918, sphere 0.2482203543. Source rule groups 864/1767, 814/1794. Destination 924/2033, 907/2004. |
| Reverse log loss | pass | 2.75810365879536e-07 | 1767 | Ordinary 0.6895848159, sphere 0.6895845401. Source rule groups 864/1767, 814/1794. Destination 924/2033, 907/2004. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21285

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.1181345899457e-08 | 1674 | Ordinary 0.2500393146, sphere 0.2500393358. Source rule groups 944/1988, 1028/2049. Destination 930/1887, 833/1674. |
| Forward log loss | fail | -4.241715489961e-08 | 1674 | Ordinary 0.6932259249, sphere 0.6932259673. Source rule groups 944/1988, 1028/2049. Destination 930/1887, 833/1674. |
| Reverse Brier loss | pass | 2.21039991865624e-10 | 1674 | Ordinary 0.2498815991, sphere 0.2498815989. Source rule groups 930/1887, 833/1674. Destination 944/1988, 1028/2049. |
| Reverse log loss | pass | 4.4215586747498e-10 | 1674 | Ordinary 0.6929103675, sphere 0.692910367. Source rule groups 930/1887, 833/1674. Destination 944/1988, 1028/2049. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21290

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [a rightward spatial cue] and [signed target contrast above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.61649754482474e-10 | 1674 | Ordinary 0.2494784069, sphere 0.2494784075. Source rule groups 900/1988, 931/2049. Destination 877/1887, 801/1674. |
| Forward log loss | fail | -1.13302123239123e-09 | 1674 | Ordinary 0.6921071703, sphere 0.6921071714. Source rule groups 900/1988, 931/2049. Destination 877/1887, 801/1674. |
| Reverse Brier loss | pass | 2.39574527716169e-08 | 1674 | Ordinary 0.2481704411, sphere 0.2481704171. Source rule groups 877/1887, 801/1674. Destination 900/1988, 931/2049. |
| Reverse log loss | pass | 4.80680386605314e-08 | 1674 | Ordinary 0.6894849019, sphere 0.6894848539. Source rule groups 877/1887, 801/1674. Destination 900/1988, 931/2049. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21295

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.914799706628e-09 | 1763 | Ordinary 0.2500196119, sphere 0.2500196158. Source rule groups 992/2002, 980/2035. Destination 893/1798, 870/1763. |
| Forward log loss | fail | -7.83542974946982e-09 | 1763 | Ordinary 0.6931864497, sphere 0.6931864575. Source rule groups 992/2002, 980/2035. Destination 893/1798, 870/1763. |
| Reverse Brier loss | pass | 9.64089086341602e-11 | 1763 | Ordinary 0.2499003218, sphere 0.2499003217. Source rule groups 893/1798, 870/1763. Destination 992/2002, 980/2035. |
| Reverse log loss | pass | 1.92842852797526e-10 | 1763 | Ordinary 0.6929478168, sphere 0.6929478166. Source rule groups 893/1798, 870/1763. Destination 992/2002, 980/2035. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21300

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [a rightward spatial cue] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.29499634904384e-08 | 1763 | Ordinary 0.2494970951, sphere 0.2494971081. Source rule groups 916/2002, 915/2035. Destination 842/1798, 836/1763. |
| Forward log loss | fail | -2.61310518778757e-08 | 1763 | Ordinary 0.6921449215, sphere 0.6921449476. Source rule groups 916/2002, 915/2035. Destination 842/1798, 836/1763. |
| Reverse Brier loss | pass | 4.388432561786e-09 | 1763 | Ordinary 0.248169933, sphere 0.2481699286. Source rule groups 842/1798, 836/1763. Destination 916/2002, 915/2035. |
| Reverse log loss | pass | 8.80520234503024e-09 | 1763 | Ordinary 0.6894839624, sphere 0.6894839536. Source rule groups 842/1798, 836/1763. Destination 916/2002, 915/2035. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21305

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -7.51075124316714e-09 | 1766 | Ordinary 0.2501197527, sphere 0.2501197602. Source rule groups 999/2014, 973/2023. Destination 854/1766, 909/1795. |
| Forward log loss | fail | -1.50381563868152e-08 | 1766 | Ordinary 0.693386844, sphere 0.693386859. Source rule groups 999/2014, 973/2023. Destination 854/1766, 909/1795. |
| Reverse Brier loss | fail | -5.65419577824855e-09 | 1766 | Ordinary 0.2500289479, sphere 0.2500289536. Source rule groups 854/1766, 909/1795. Destination 999/2014, 973/2023. |
| Reverse log loss | fail | -1.13126803480412e-08 | 1766 | Ordinary 0.6932050894, sphere 0.6932051007. Source rule groups 854/1766, 909/1795. Destination 999/2014, 973/2023. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21310

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [a rightward spatial cue] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -9.28514906906042e-08 | 1766 | Ordinary 0.2496020764, sphere 0.2496021693. Source rule groups 934/2014, 897/2023. Destination 816/1766, 862/1795. |
| Forward log loss | fail | -1.87638448889693e-07 | 1766 | Ordinary 0.692357012, sphere 0.6923571996. Source rule groups 934/2014, 897/2023. Destination 816/1766, 862/1795. |
| Reverse Brier loss | pass | 3.60433484725142e-08 | 1766 | Ordinary 0.2482671786, sphere 0.2482671426. Source rule groups 816/1766, 862/1795. Destination 934/2014, 897/2023. |
| Reverse log loss | pass | 7.22740176595238e-08 | 1766 | Ordinary 0.6896789578, sphere 0.6896788856. Source rule groups 816/1766, 862/1795. Destination 934/2014, 897/2023. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21315

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.71468369847672e-09 | 1778 | Ordinary 0.2499845379, sphere 0.2499845436. Source rule groups 979/2042, 993/1995. Destination 872/1783, 891/1778. |
| Forward log loss | fail | -1.14371681014802e-08 | 1778 | Ordinary 0.6931162738, sphere 0.6931162853. Source rule groups 979/2042, 993/1995. Destination 872/1783, 891/1778. |
| Reverse Brier loss | pass | 1.84774823219769e-09 | 1778 | Ordinary 0.2498644607, sphere 0.2498644589. Source rule groups 872/1783, 891/1778. Destination 979/2042, 993/1995. |
| Reverse log loss | pass | 3.69641839359502e-09 | 1778 | Ordinary 0.6928760823, sphere 0.6928760786. Source rule groups 872/1783, 891/1778. Destination 979/2042, 993/1995. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21320

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [the second target orientation code] and [signed target contrast above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.67683156249154e-09 | 1778 | Ordinary 0.249509758, sphere 0.2495097597. Source rule groups 929/2042, 902/1995. Destination 807/1783, 871/1778. |
| Forward log loss | fail | -3.38382022402328e-09 | 1778 | Ordinary 0.6921704224, sphere 0.6921704258. Source rule groups 929/2042, 902/1995. Destination 807/1783, 871/1778. |
| Reverse Brier loss | pass | 1.41983283158398e-07 | 1778 | Ordinary 0.2482647322, sphere 0.2482645902. Source rule groups 807/1783, 871/1778. Destination 929/2042, 902/1995. |
| Reverse log loss | pass | 2.84800343752778e-07 | 1778 | Ordinary 0.689673536, sphere 0.6896732512. Source rule groups 807/1783, 871/1778. Destination 929/2042, 902/1995. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21325

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.12367898108934e-09 | 1736 | Ordinary 0.2499839322, sphere 0.2499839373. Source rule groups 1009/2030, 963/2007. Destination 871/1736, 892/1825. |
| Forward log loss | fail | -1.02539684521119e-08 | 1736 | Ordinary 0.693115059, sphere 0.6931150693. Source rule groups 1009/2030, 963/2007. Destination 871/1736, 892/1825. |
| Reverse Brier loss | pass | 1.98535246576093e-09 | 1736 | Ordinary 0.249867, sphere 0.249866998. Source rule groups 871/1736, 892/1825. Destination 1009/2030, 963/2007. |
| Reverse log loss | pass | 3.97171540100771e-09 | 1736 | Ordinary 0.6928811608, sphere 0.6928811568. Source rule groups 871/1736, 892/1825. Destination 1009/2030, 963/2007. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21330

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [the second target orientation code] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.64333613278589e-09 | 1736 | Ordinary 0.2494469775, sphere 0.2494469812. Source rule groups 925/2030, 906/2007. Destination 850/1736, 828/1825. |
| Forward log loss | fail | -7.34738803132018e-09 | 1736 | Ordinary 0.6920437772, sphere 0.6920437846. Source rule groups 925/2030, 906/2007. Destination 850/1736, 828/1825. |
| Reverse Brier loss | pass | 1.46282294360978e-07 | 1736 | Ordinary 0.2482074847, sphere 0.2482073384. Source rule groups 850/1736, 828/1825. Destination 925/2030, 906/2007. |
| Reverse log loss | pass | 2.93538270357274e-07 | 1736 | Ordinary 0.6895586818, sphere 0.6895583883. Source rule groups 850/1736, 828/1825. Destination 925/2030, 906/2007. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21335

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [the second target orientation code] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.96378457728974e-09 | 1768 | Ordinary 0.2498603736, sphere 0.2498603795. Source rule groups 948/2004, 1024/2033. Destination 850/1768, 913/1793. |
| Forward log loss | fail | -1.1928264931349e-08 | 1768 | Ordinary 0.6928678391, sphere 0.692867851. Source rule groups 948/2004, 1024/2033. Destination 850/1768, 913/1793. |
| Reverse Brier loss | pass | 1.85883056724734e-08 | 1768 | Ordinary 0.2497438201, sphere 0.2497438015. Source rule groups 850/1768, 913/1793. Destination 948/2004, 1024/2033. |
| Reverse log loss | pass | 3.71979027580238e-08 | 1768 | Ordinary 0.6926347375, sphere 0.6926347003. Source rule groups 850/1768, 913/1793. Destination 948/2004, 1024/2033. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21340

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [the second target orientation code] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.98069316173599e-08 | 1768 | Ordinary 0.2494954439, sphere 0.2494954737. Source rule groups 921/2004, 910/2033. Destination 832/1768, 846/1793. |
| Forward log loss | fail | -6.0151394198904e-08 | 1768 | Ordinary 0.6921416576, sphere 0.6921417178. Source rule groups 921/2004, 910/2033. Destination 832/1768, 846/1793. |
| Reverse Brier loss | pass | 1.98009580953951e-10 | 1768 | Ordinary 0.2481590029, sphere 0.2481590027. Source rule groups 832/1768, 846/1793. Destination 921/2004, 910/2033. |
| Reverse log loss | pass | 3.97324728673709e-10 | 1768 | Ordinary 0.6894620466, sphere 0.6894620462. Source rule groups 832/1768, 846/1793. Destination 921/2004, 910/2033. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21345

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.75143149930379e-09 | 1770 | Ordinary 0.2499388684, sphere 0.2499388711. Source rule groups 1026/2067, 946/1970. Destination 898/1770, 865/1791. |
| Forward log loss | fail | -5.50300849333496e-09 | 1770 | Ordinary 0.6930248778, sphere 0.6930248833. Source rule groups 1026/2067, 946/1970. Destination 898/1770, 865/1791. |
| Reverse Brier loss | pass | 6.47881009951945e-09 | 1770 | Ordinary 0.2498520643, sphere 0.2498520579. Source rule groups 898/1770, 865/1791. Destination 1026/2067, 946/1970. |
| Reverse log loss | pass | 1.29642867552349e-08 | 1770 | Ordinary 0.6928512695, sphere 0.6928512566. Source rule groups 898/1770, 865/1791. Destination 1026/2067, 946/1970. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21350

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [signed target contrast above the calibration median] and [a cue-side switch from the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.58470900133179e-10 | 1770 | Ordinary 0.2494837628, sphere 0.2494837633. Source rule groups 939/2067, 892/1970. Destination 833/1770, 845/1791. |
| Forward log loss | fail | -9.24931353729619e-10 | 1770 | Ordinary 0.6921179748, sphere 0.6921179757. Source rule groups 939/2067, 892/1970. Destination 833/1770, 845/1791. |
| Reverse Brier loss | pass | 1.77876324780613e-10 | 1770 | Ordinary 0.248155392, sphere 0.2481553919. Source rule groups 833/1770, 845/1791. Destination 939/2067, 892/1970. |
| Reverse log loss | pass | 3.56933704814821e-10 | 1770 | Ordinary 0.6894548009, sphere 0.6894548005. Source rule groups 833/1770, 845/1791. Destination 939/2067, 892/1970. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21355

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.33063013332924e-10 | 1716 | Ordinary 0.2498341743, sphere 0.2498341745. Source rule groups 989/1983, 983/2054. Destination 887/1716, 876/1845. |
| Forward log loss | fail | -4.52723525334875e-10 | 1716 | Ordinary 0.692815385, sphere 0.6928153855. Source rule groups 989/1983, 983/2054. Destination 887/1716, 876/1845. |
| Reverse Brier loss | pass | 9.9338371695179e-09 | 1716 | Ordinary 0.2498122019, sphere 0.2498121919. Source rule groups 887/1716, 876/1845. Destination 989/1983, 983/2054. |
| Reverse log loss | pass | 1.99011891410805e-08 | 1716 | Ordinary 0.6927714937, sphere 0.6927714738. Source rule groups 887/1716, 876/1845. Destination 989/1983, 983/2054. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21360

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [signed target contrast above the calibration median] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.3177266489659e-11 | 1716 | Ordinary 0.2494814518, sphere 0.2494814519. Source rule groups 899/1983, 932/2054. Destination 797/1716, 881/1845. |
| Forward log loss | fail | -6.69303501510399e-11 | 1716 | Ordinary 0.6921133109, sphere 0.692113311. Source rule groups 899/1983, 932/2054. Destination 797/1716, 881/1845. |
| Reverse Brier loss | pass | 2.11612163625308e-08 | 1716 | Ordinary 0.2481623801, sphere 0.248162359. Source rule groups 797/1716, 881/1845. Destination 899/1983, 932/2054. |
| Reverse log loss | pass | 4.24657266018258e-08 | 1716 | Ordinary 0.6894687382, sphere 0.6894686957. Source rule groups 797/1716, 881/1845. Destination 899/1983, 932/2054. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21365

First-person visual reports. Outcome: an explicit seen report. Rule: exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.86280207820278e-09 | 1776 | Ordinary 0.2499908383, sphere 0.2499908422. Source rule groups 1015/2047, 957/1990. Destination 894/1785, 869/1776. |
| Forward log loss | fail | -7.73028863143566e-09 | 1776 | Ordinary 0.6931288732, sphere 0.6931288809. Source rule groups 1015/2047, 957/1990. Destination 894/1785, 869/1776. |
| Reverse Brier loss | pass | 1.52338452963363e-09 | 1776 | Ordinary 0.2498766471, sphere 0.2498766456. Source rule groups 894/1785, 869/1776. Destination 1015/2047, 957/1990. |
| Reverse log loss | pass | 3.0474783807577e-09 | 1776 | Ordinary 0.6929004583, sphere 0.6929004552. Source rule groups 894/1785, 869/1776. Destination 1015/2047, 957/1990. |

**Who** supplied the observations? First-person visual reports. **What** was tested? an explicit seen report. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21370

First-person visual reports. Outcome: a changed seen/unseen report relative to the preceding trial. Rule: exactly one of [a cue-side switch from the previous trial] and [a target present on the previous trial]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.17942447317188e-08 | 1776 | Ordinary 0.2494288681, sphere 0.2494289099. Source rule groups 943/2047, 888/1990. Destination 858/1785, 820/1776. |
| Forward log loss | fail | -8.42944182233296e-08 | 1776 | Ordinary 0.692007399, sphere 0.6920074833. Source rule groups 943/2047, 888/1990. Destination 858/1785, 820/1776. |
| Reverse Brier loss | pass | 4.69816033854542e-08 | 1776 | Ordinary 0.2481111514, sphere 0.2481111045. Source rule groups 858/1785, 820/1776. Destination 943/2047, 888/1990. |
| Reverse log loss | pass | 9.43140610054627e-08 | 1776 | Ordinary 0.68936584, sphere 0.6893657456. Source rule groups 858/1785, 820/1776. Destination 943/2047, 888/1990. |

**Who** supplied the observations? First-person visual reports. **What** was tested? a changed seen/unseen report relative to the preceding trial. **Where** can the source be traced? `results/focal_view/public_inputs.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Development participants 01–24 only. Numbered trials ≤200 calibrate and ≥202 evaluate. Require explicit reports on both consecutive trials and finite current contrast. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).
