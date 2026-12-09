# Reports after awakening · Spherical versus ordinary pooling

Every heading opens one four-test series. Score means ordinary loss minus spherical loss.

## Phase 21375

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 2 | Source rule groups 197/216, 17/19. Destination 121/131, 1/2. |
| Forward log loss | insufficient | — | 2 | Source rule groups 197/216, 17/19. Destination 121/131, 1/2. |
| Reverse Brier loss | insufficient | — | 2 | Source rule groups 121/131, 1/2. Destination 197/216, 17/19. |
| Reverse log loss | insufficient | — | 2 | Source rule groups 121/131, 1/2. Destination 197/216, 17/19. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21380

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 2 | Source rule groups 12/216, 2/19. Destination 7/131, 1/2. |
| Forward log loss | insufficient | — | 2 | Source rule groups 12/216, 2/19. Destination 7/131, 1/2. |
| Reverse Brier loss | insufficient | — | 2 | Source rule groups 7/131, 1/2. Destination 12/216, 2/19. |
| Reverse log loss | insufficient | — | 2 | Source rule groups 7/131, 1/2. Destination 12/216, 2/19. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21385

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.56438990989677e-05 | 61 | Ordinary 0.07692454314, sphere 0.07689889924. Source rule groups 159/173, 55/62. Destination 63/72, 59/61. |
| Forward log loss | pass | 0.000135060542197585 | 61 | Ordinary 0.2914243329, sphere 0.2912892723. Source rule groups 159/173, 55/62. Destination 63/72, 59/61. |
| Reverse Brier loss | fail | -1.36922207439882e-05 | 61 | Ordinary 0.08237152851, sphere 0.08238522073. Source rule groups 63/72, 59/61. Destination 159/173, 55/62. |
| Reverse log loss | fail | -0.000251075129662603 | 61 | Ordinary 0.307477599, sphere 0.3077286741. Source rule groups 63/72, 59/61. Destination 159/173, 55/62. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21390

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.98008136557981e-05 | 61 | Ordinary 0.05745281367, sphere 0.05740301286. Source rule groups 8/173, 6/62. Destination 6/72, 2/61. |
| Forward log loss | pass | 0.000316605562112743 | 61 | Ordinary 0.2345319945, sphere 0.2342153889. Source rule groups 8/173, 6/62. Destination 6/72, 2/61. |
| Reverse Brier loss | pass | 7.06733963875411e-06 | 61 | Ordinary 0.05672351237, sphere 0.05671644503. Source rule groups 6/72, 2/61. Destination 8/173, 6/62. |
| Reverse log loss | pass | 4.71655093434165e-06 | 61 | Ordinary 0.2315410088, sphere 0.2315362922. Source rule groups 6/72, 2/61. Destination 8/173, 6/62. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21395

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.48078894851045e-05 | 62 | Ordinary 0.0768709246, sphere 0.07682611671. Source rule groups 155/167, 59/68. Destination 64/71, 58/62. |
| Forward log loss | pass | 0.000216676854898901 | 62 | Ordinary 0.2909011579, sphere 0.290684481. Source rule groups 155/167, 59/68. Destination 64/71, 58/62. |
| Reverse Brier loss | pass | 1.80634154901826e-06 | 62 | Ordinary 0.08183935083, sphere 0.08183754449. Source rule groups 64/71, 58/62. Destination 155/167, 59/68. |
| Reverse log loss | pass | 5.40800609877268e-06 | 62 | Ordinary 0.3039890128, sphere 0.3039836048. Source rule groups 64/71, 58/62. Destination 155/167, 59/68. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21400

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 8.17299325696907e-05 | 62 | Ordinary 0.05753222036, sphere 0.05745049043. Source rule groups 6/167, 8/68. Destination 5/71, 3/62. |
| Forward log loss | pass | 0.000431268661745809 | 62 | Ordinary 0.2347689262, sphere 0.2343376575. Source rule groups 6/167, 8/68. Destination 5/71, 3/62. |
| Reverse Brier loss | pass | 4.64652497298573e-06 | 62 | Ordinary 0.05645136104, sphere 0.05644671451. Source rule groups 5/71, 3/62. Destination 6/167, 8/68. |
| Reverse log loss | pass | 3.32028148955776e-05 | 62 | Ordinary 0.2293060259, sphere 0.2292728231. Source rule groups 5/71, 3/62. Destination 6/167, 8/68. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21405

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.56994025105689e-05 | 42 | Ordinary 0.07664507889, sphere 0.07657937949. Source rule groups 178/193, 36/42. Destination 56/61, 66/72. |
| Forward log loss | pass | 0.000310810142446827 | 42 | Ordinary 0.2893876685, sphere 0.2890768583. Source rule groups 178/193, 36/42. Destination 56/61, 66/72. |
| Reverse Brier loss | fail | -4.80818529852156e-08 | 42 | Ordinary 0.08137729536, sphere 0.08137734344. Source rule groups 56/61, 66/72. Destination 178/193, 36/42. |
| Reverse log loss | fail | -3.00416784893009e-07 | 42 | Ordinary 0.3010653119, sphere 0.3010656123. Source rule groups 56/61, 66/72. Destination 178/193, 36/42. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21410

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000288032887901767 | 42 | Ordinary 0.05878546994, sphere 0.05849743706. Source rule groups 8/193, 6/42. Destination 5/61, 3/72. |
| Forward log loss | pass | 0.00149937643100814 | 42 | Ordinary 0.2423250575, sphere 0.2408256811. Source rule groups 8/193, 6/42. Destination 5/61, 3/72. |
| Reverse Brier loss | pass | 1.94627266233011e-05 | 42 | Ordinary 0.05685831585, sphere 0.05683885313. Source rule groups 5/61, 3/72. Destination 8/193, 6/42. |
| Reverse log loss | pass | 0.000119844021671534 | 42 | Ordinary 0.2324960137, sphere 0.2323761697. Source rule groups 5/61, 3/72. Destination 8/193, 6/42. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21415

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 0 | Source rule groups 159/179, 55/56. Destination 122/133, 0/0. |
| Forward log loss | insufficient | — | 0 | Source rule groups 159/179, 55/56. Destination 122/133, 0/0. |
| Reverse Brier loss | insufficient | — | 0 | Source rule groups 122/133, 0/0. Destination 159/179, 55/56. |
| Reverse log loss | insufficient | — | 0 | Source rule groups 122/133, 0/0. Destination 159/179, 55/56. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21420

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 0 | Source rule groups 14/179, 0/56. Destination 8/133, 0/0. |
| Forward log loss | insufficient | — | 0 | Source rule groups 14/179, 0/56. Destination 8/133, 0/0. |
| Reverse Brier loss | insufficient | — | 0 | Source rule groups 8/133, 0/0. Destination 14/179, 0/56. |
| Reverse log loss | insufficient | — | 0 | Source rule groups 8/133, 0/0. Destination 14/179, 0/56. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21425

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 0 | Source rule groups 172/190, 42/45. Destination 122/133, 0/0. |
| Forward log loss | insufficient | — | 0 | Source rule groups 172/190, 42/45. Destination 122/133, 0/0. |
| Reverse Brier loss | insufficient | — | 0 | Source rule groups 122/133, 0/0. Destination 172/190, 42/45. |
| Reverse log loss | insufficient | — | 0 | Source rule groups 122/133, 0/0. Destination 172/190, 42/45. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21430

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 0 | Source rule groups 13/190, 1/45. Destination 8/133, 0/0. |
| Forward log loss | insufficient | — | 0 | Source rule groups 13/190, 1/45. Destination 8/133, 0/0. |
| Reverse Brier loss | insufficient | — | 0 | Source rule groups 8/133, 0/0. Destination 13/190, 1/45. |
| Reverse log loss | insufficient | — | 0 | Source rule groups 8/133, 0/0. Destination 13/190, 1/45. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21435

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 2 | Source rule groups 153/170, 61/65. Destination 121/131, 1/2. |
| Forward log loss | insufficient | — | 2 | Source rule groups 153/170, 61/65. Destination 121/131, 1/2. |
| Reverse Brier loss | insufficient | — | 2 | Source rule groups 121/131, 1/2. Destination 153/170, 61/65. |
| Reverse log loss | insufficient | — | 2 | Source rule groups 121/131, 1/2. Destination 153/170, 61/65. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21440

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 2 | Source rule groups 13/170, 1/65. Destination 7/131, 1/2. |
| Forward log loss | insufficient | — | 2 | Source rule groups 13/170, 1/65. Destination 7/131, 1/2. |
| Reverse Brier loss | insufficient | — | 2 | Source rule groups 7/131, 1/2. Destination 13/170, 1/65. |
| Reverse log loss | insufficient | — | 2 | Source rule groups 7/131, 1/2. Destination 13/170, 1/65. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21445

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 7.29640023039435e-07 | 30 | Ordinary 0.07604241627, sphere 0.07604168663. Source rule groups 163/179, 51/56. Destination 92/103, 30/30. |
| Forward log loss | pass | 4.29177212835086e-06 | 30 | Ordinary 0.2863975961, sphere 0.2863933043. Source rule groups 163/179, 51/56. Destination 92/103, 30/30. |
| Reverse Brier loss | fail | -0.000125544901953087 | 30 | Ordinary 0.08178510599, sphere 0.08191065089. Source rule groups 92/103, 30/30. Destination 163/179, 51/56. |
| Reverse log loss | fail | -0.00141134146788408 | 30 | Ordinary 0.3043850367, sphere 0.3057963781. Source rule groups 92/103, 30/30. Destination 163/179, 51/56. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21450

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 7.74847812528429e-06 | 30 | Ordinary 0.05683480181, sphere 0.05682705334. Source rule groups 10/179, 4/56. Destination 8/103, 0/30. |
| Forward log loss | pass | 5.91451896872208e-05 | 30 | Ordinary 0.2298683496, sphere 0.2298092044. Source rule groups 10/179, 4/56. Destination 8/103, 0/30. |
| Reverse Brier loss | fail | -5.3200020306364e-05 | 30 | Ordinary 0.05643289737, sphere 0.05648609739. Source rule groups 8/103, 0/30. Destination 10/179, 4/56. |
| Reverse log loss | fail | -0.000773052538141028 | 30 | Ordinary 0.2296724482, sphere 0.2304455007. Source rule groups 8/103, 0/30. Destination 10/179, 4/56. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21455

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.21899803061476e-06 | 25 | Ordinary 0.07571585242, sphere 0.07571363342. Source rule groups 163/180, 51/55. Destination 97/108, 25/25. |
| Forward log loss | pass | 1.42825191519758e-05 | 25 | Ordinary 0.2844082851, sphere 0.2843940025. Source rule groups 163/180, 51/55. Destination 97/108, 25/25. |
| Reverse Brier loss | fail | -6.06071783628148e-05 | 25 | Ordinary 0.08138828902, sphere 0.08144889619. Source rule groups 97/108, 25/25. Destination 163/180, 51/55. |
| Reverse log loss | fail | -0.000645593968940206 | 25 | Ordinary 0.3013847244, sphere 0.3020303184. Source rule groups 97/108, 25/25. Destination 163/180, 51/55. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21460

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.25054968530947e-08 | 25 | Ordinary 0.05652565677, sphere 0.05652570928. Source rule groups 11/180, 3/55. Destination 8/108, 0/25. |
| Forward log loss | fail | -4.46504096252021e-07 | 25 | Ordinary 0.2273244697, sphere 0.2273249162. Source rule groups 11/180, 3/55. Destination 8/108, 0/25. |
| Reverse Brier loss | fail | -1.87086318390456e-05 | 25 | Ordinary 0.05612902078, sphere 0.05614772941. Source rule groups 8/108, 0/25. Destination 11/180, 3/55. |
| Reverse log loss | fail | -0.000259107701670452 | 25 | Ordinary 0.2267557388, sphere 0.2270148465. Source rule groups 8/108, 0/25. Destination 11/180, 3/55. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21465

Reports after awakening. Outcome: a report with recalled dream content. Rule: both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.15532845500816e-05 | 31 | Ordinary 0.07646512007, sphere 0.07643356679. Source rule groups 187/204, 27/31. Destination 91/100, 31/33. |
| Forward log loss | pass | 0.000154611231467872 | 31 | Ordinary 0.2886003774, sphere 0.2884457662. Source rule groups 187/204, 27/31. Destination 91/100, 31/33. |
| Reverse Brier loss | fail | -9.27248076224019e-07 | 31 | Ordinary 0.08149629253, sphere 0.08149721978. Source rule groups 91/100, 31/33. Destination 187/204, 27/31. |
| Reverse log loss | fail | -6.67334977139111e-06 | 31 | Ordinary 0.3018346566, sphere 0.3018413299. Source rule groups 91/100, 31/33. Destination 187/204, 27/31. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21470

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: both [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.15424913909612e-05 | 31 | Ordinary 0.05708658688, sphere 0.05704504439. Source rule groups 11/204, 3/31. Destination 7/100, 1/33. |
| Forward log loss | pass | 0.000266882525944839 | 31 | Ordinary 0.2314952438, sphere 0.2312283612. Source rule groups 11/204, 3/31. Destination 7/100, 1/33. |
| Reverse Brier loss | fail | -2.15406585932915e-06 | 31 | Ordinary 0.05625229686, sphere 0.05625445093. Source rule groups 7/100, 1/33. Destination 11/204, 3/31. |
| Reverse log loss | fail | -2.64861498867064e-05 | 31 | Ordinary 0.2277362132, sphere 0.2277626993. Source rule groups 7/100, 1/33. Destination 11/204, 3/31. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21475

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 3 | Source rule groups 20/20, 194/215. Destination 3/3, 119/130. |
| Forward log loss | insufficient | — | 3 | Source rule groups 20/20, 194/215. Destination 3/3, 119/130. |
| Reverse Brier loss | insufficient | — | 3 | Source rule groups 3/3, 119/130. Destination 20/20, 194/215. |
| Reverse log loss | insufficient | — | 3 | Source rule groups 3/3, 119/130. Destination 20/20, 194/215. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21480

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 3 | Source rule groups 0/20, 14/215. Destination 0/3, 8/130. |
| Forward log loss | insufficient | — | 3 | Source rule groups 0/20, 14/215. Destination 0/3, 8/130. |
| Reverse Brier loss | insufficient | — | 3 | Source rule groups 0/3, 8/130. Destination 0/20, 14/215. |
| Reverse log loss | insufficient | — | 3 | Source rule groups 0/3, 8/130. Destination 0/20, 14/215. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21485

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 3 | Source rule groups 60/63, 154/172. Destination 3/3, 119/130. |
| Forward log loss | insufficient | — | 3 | Source rule groups 60/63, 154/172. Destination 3/3, 119/130. |
| Reverse Brier loss | insufficient | — | 3 | Source rule groups 3/3, 119/130. Destination 60/63, 154/172. |
| Reverse log loss | insufficient | — | 3 | Source rule groups 3/3, 119/130. Destination 60/63, 154/172. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21490

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 3 | Source rule groups 0/63, 14/172. Destination 0/3, 8/130. |
| Forward log loss | insufficient | — | 3 | Source rule groups 0/63, 14/172. Destination 0/3, 8/130. |
| Reverse Brier loss | insufficient | — | 3 | Source rule groups 0/3, 8/130. Destination 0/63, 14/172. |
| Reverse log loss | insufficient | — | 3 | Source rule groups 0/3, 8/130. Destination 0/63, 14/172. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21495

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 2 | Source rule groups 68/70, 146/165. Destination 2/2, 120/131. |
| Forward log loss | insufficient | — | 2 | Source rule groups 68/70, 146/165. Destination 2/2, 120/131. |
| Reverse Brier loss | insufficient | — | 2 | Source rule groups 2/2, 120/131. Destination 68/70, 146/165. |
| Reverse log loss | insufficient | — | 2 | Source rule groups 2/2, 120/131. Destination 68/70, 146/165. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21500

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 2 | Source rule groups 0/70, 14/165. Destination 0/2, 8/131. |
| Forward log loss | insufficient | — | 2 | Source rule groups 0/70, 14/165. Destination 0/2, 8/131. |
| Reverse Brier loss | insufficient | — | 2 | Source rule groups 0/2, 8/131. Destination 0/70, 14/165. |
| Reverse log loss | insufficient | — | 2 | Source rule groups 0/2, 8/131. Destination 0/70, 14/165. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21505

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 2 | Source rule groups 48/49, 166/186. Destination 2/2, 120/131. |
| Forward log loss | insufficient | — | 2 | Source rule groups 48/49, 166/186. Destination 2/2, 120/131. |
| Reverse Brier loss | insufficient | — | 2 | Source rule groups 2/2, 120/131. Destination 48/49, 166/186. |
| Reverse log loss | insufficient | — | 2 | Source rule groups 2/2, 120/131. Destination 48/49, 166/186. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21510

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 2 | Source rule groups 0/49, 14/186. Destination 0/2, 8/131. |
| Forward log loss | insufficient | — | 2 | Source rule groups 0/49, 14/186. Destination 0/2, 8/131. |
| Reverse Brier loss | insufficient | — | 2 | Source rule groups 0/2, 8/131. Destination 0/49, 14/186. |
| Reverse log loss | insufficient | — | 2 | Source rule groups 0/2, 8/131. Destination 0/49, 14/186. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 21515

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.14000967597894e-05 | 57 | Ordinary 0.07537089938, sphere 0.07535949928. Source rule groups 49/57, 165/178. Destination 62/70, 60/63. |
| Forward log loss | pass | 6.46696286484838e-05 | 57 | Ordinary 0.2823836621, sphere 0.2823189925. Source rule groups 49/57, 165/178. Destination 62/70, 60/63. |
| Reverse Brier loss | fail | -1.53591218938209e-05 | 57 | Ordinary 0.08089205968, sphere 0.08090741881. Source rule groups 62/70, 60/63. Destination 49/57, 165/178. |
| Reverse log loss | fail | -9.23183594521149e-05 | 57 | Ordinary 0.2981205977, sphere 0.2982129161. Source rule groups 62/70, 60/63. Destination 49/57, 165/178. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21520

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.74303805987836e-05 | 57 | Ordinary 0.05653679536, sphere 0.05650936498. Source rule groups 6/57, 8/178. Destination 5/70, 3/63. |
| Forward log loss | pass | 0.000179182476073264 | 57 | Ordinary 0.227165369, sphere 0.2269861866. Source rule groups 6/57, 8/178. Destination 5/70, 3/63. |
| Reverse Brier loss | fail | -1.1200746976095e-06 | 57 | Ordinary 0.05580181694, sphere 0.05580293701. Source rule groups 5/70, 3/63. Destination 6/57, 8/178. |
| Reverse log loss | fail | -6.35874645235623e-06 | 57 | Ordinary 0.2239381249, sphere 0.2239444836. Source rule groups 5/70, 3/63. Destination 6/57, 8/178. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21525

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.72931401945326e-05 | 47 | Ordinary 0.07650042685, sphere 0.07643313371. Source rule groups 40/47, 174/188. Destination 62/68, 60/65. |
| Forward log loss | pass | 0.000314248651955784 | 47 | Ordinary 0.2885280853, sphere 0.2882138366. Source rule groups 40/47, 174/188. Destination 62/68, 60/65. |
| Reverse Brier loss | fail | -9.69977297676783e-07 | 47 | Ordinary 0.08126507698, sphere 0.08126604696. Source rule groups 62/68, 60/65. Destination 40/47, 174/188. |
| Reverse log loss | fail | -5.89865836947423e-06 | 47 | Ordinary 0.3003623753, sphere 0.300368274. Source rule groups 62/68, 60/65. Destination 40/47, 174/188. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21530

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 5.30003986552036e-05 | 47 | Ordinary 0.05698185848, sphere 0.05692885808. Source rule groups 5/47, 9/188. Destination 4/68, 4/65. |
| Forward log loss | pass | 0.000330942519398497 | 47 | Ordinary 0.2305515618, sphere 0.2302206193. Source rule groups 5/47, 9/188. Destination 4/68, 4/65. |
| Reverse Brier loss | pass | 5.22754004680936e-07 | 47 | Ordinary 0.05608869547, sphere 0.05608817272. Source rule groups 4/68, 4/65. Destination 5/47, 9/188. |
| Reverse log loss | pass | 4.24384019279134e-06 | 47 | Ordinary 0.2263221108, sphere 0.226317867. Source rule groups 4/68, 4/65. Destination 5/47, 9/188. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21535

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.87306992121611e-05 | 60 | Ordinary 0.07639306834, sphere 0.07635433764. Source rule groups 62/72, 152/163. Destination 55/60, 67/73. |
| Forward log loss | pass | 0.000186556332377852 | 60 | Ordinary 0.2881245958, sphere 0.2879380395. Source rule groups 62/72, 152/163. Destination 55/60, 67/73. |
| Reverse Brier loss | fail | -3.06523676121828e-07 | 60 | Ordinary 0.08134591389, sphere 0.08134622041. Source rule groups 55/60, 67/73. Destination 62/72, 152/163. |
| Reverse log loss | fail | -1.90458846094366e-06 | 60 | Ordinary 0.3008686665, sphere 0.3008705711. Source rule groups 55/60, 67/73. Destination 62/72, 152/163. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21540

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.69978375130775e-06 | 60 | Ordinary 0.05617689431, sphere 0.05617519453. Source rule groups 7/72, 7/163. Destination 5/60, 3/73. |
| Forward log loss | pass | 2.32052709701336e-05 | 60 | Ordinary 0.2244017998, sphere 0.2243785945. Source rule groups 7/72, 7/163. Destination 5/60, 3/73. |
| Reverse Brier loss | fail | -2.07611333186836e-06 | 60 | Ordinary 0.05563408283, sphere 0.05563615894. Source rule groups 5/60, 3/73. Destination 7/72, 7/163. |
| Reverse log loss | fail | -2.79943082887035e-06 | 60 | Ordinary 0.222561253, sphere 0.2225640525. Source rule groups 5/60, 3/73. Destination 7/72, 7/163. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21545

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.55210228672665e-06 | 39 | Ordinary 0.07547066052, sphere 0.07547621262. Source rule groups 51/58, 163/177. Destination 34/39, 88/94. |
| Forward log loss | fail | -2.63396448735298e-05 | 39 | Ordinary 0.2830561832, sphere 0.2830825229. Source rule groups 51/58, 163/177. Destination 34/39, 88/94. |
| Reverse Brier loss | fail | -7.06134606370812e-06 | 39 | Ordinary 0.08107764589, sphere 0.08108470723. Source rule groups 34/39, 88/94. Destination 51/58, 163/177. |
| Reverse log loss | fail | -3.718087463217e-05 | 39 | Ordinary 0.2993180522, sphere 0.2993552331. Source rule groups 34/39, 88/94. Destination 51/58, 163/177. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21550

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -8.2955751779662e-07 | 39 | Ordinary 0.05646953399, sphere 0.05647036354. Source rule groups 4/58, 10/177. Destination 3/39, 5/94. |
| Forward log loss | fail | -6.41785714408649e-06 | 39 | Ordinary 0.2268566743, sphere 0.2268630922. Source rule groups 4/58, 10/177. Destination 3/39, 5/94. |
| Reverse Brier loss | pass | 1.56000379574611e-06 | 39 | Ordinary 0.05601995827, sphere 0.05601839827. Source rule groups 3/39, 5/94. Destination 4/58, 10/177. |
| Reverse log loss | pass | 1.15036355912423e-05 | 39 | Ordinary 0.2257390407, sphere 0.2257275371. Source rule groups 3/39, 5/94. Destination 4/58, 10/177. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21555

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.01442850682187e-06 | 24 | Ordinary 0.07559670437, sphere 0.0755987188. Source rule groups 54/62, 160/173. Destination 21/24, 101/109. |
| Forward log loss | fail | -6.85094015101528e-06 | 24 | Ordinary 0.2837711746, sphere 0.2837780256. Source rule groups 54/62, 160/173. Destination 21/24, 101/109. |
| Reverse Brier loss | fail | -1.23364763951889e-05 | 24 | Ordinary 0.08091093232, sphere 0.08092326879. Source rule groups 21/24, 101/109. Destination 54/62, 160/173. |
| Reverse log loss | fail | -6.11393116854986e-05 | 24 | Ordinary 0.298360833, sphere 0.2984219723. Source rule groups 21/24, 101/109. Destination 54/62, 160/173. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21560

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -8.63065359708176e-06 | 24 | Ordinary 0.05618981617, sphere 0.05619844682. Source rule groups 5/62, 9/173. Destination 3/24, 5/109. |
| Forward log loss | fail | -6.11332392972674e-05 | 24 | Ordinary 0.224586533, sphere 0.2246476663. Source rule groups 5/62, 9/173. Destination 3/24, 5/109. |
| Reverse Brier loss | pass | 3.53847988954561e-05 | 24 | Ordinary 0.05599959423, sphere 0.05596420943. Source rule groups 3/24, 5/109. Destination 5/62, 9/173. |
| Reverse log loss | pass | 0.00020126595503786 | 24 | Ordinary 0.2252983004, sphere 0.2250970344. Source rule groups 3/24, 5/109. Destination 5/62, 9/173. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21565

Reports after awakening. Outcome: a report with recalled dream content. Rule: at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.97769557449213e-06 | 30 | Ordinary 0.07589914257, sphere 0.07589216487. Source rule groups 34/39, 180/196. Destination 27/30, 95/103. |
| Forward log loss | pass | 3.52872906515533e-05 | 30 | Ordinary 0.2854953867, sphere 0.2854600994. Source rule groups 34/39, 180/196. Destination 27/30, 95/103. |
| Reverse Brier loss | fail | -3.93793645052376e-06 | 30 | Ordinary 0.08121786025, sphere 0.08122179819. Source rule groups 27/30, 95/103. Destination 34/39, 180/196. |
| Reverse log loss | fail | -2.20060714333226e-05 | 30 | Ordinary 0.3001098794, sphere 0.3001318855. Source rule groups 27/30, 95/103. Destination 34/39, 180/196. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21570

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: at least one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.98834057265879e-06 | 30 | Ordinary 0.05631681974, sphere 0.05632280808. Source rule groups 3/39, 11/196. Destination 3/30, 5/103. |
| Forward log loss | fail | -4.33257642623031e-05 | 30 | Ordinary 0.2256428323, sphere 0.2256861581. Source rule groups 3/39, 11/196. Destination 3/30, 5/103. |
| Reverse Brier loss | pass | 5.92665308307705e-06 | 30 | Ordinary 0.05598990655, sphere 0.0559839799. Source rule groups 3/30, 5/103. Destination 3/39, 11/196. |
| Reverse log loss | pass | 3.82228428200682e-05 | 30 | Ordinary 0.2254621912, sphere 0.2254239684. Source rule groups 3/30, 5/103. Destination 3/39, 11/196. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21575

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.53208625275647e-06 | 5 | Ordinary 0.07617501626, sphere 0.07617954835. Source rule groups 37/39, 177/196. Destination 4/5, 118/128. |
| Forward log loss | fail | -3.35824949389552e-05 | 5 | Ordinary 0.2872545232, sphere 0.2872881057. Source rule groups 37/39, 177/196. Destination 4/5, 118/128. |
| Reverse Brier loss | pass | 0.000323482715696558 | 5 | Ordinary 0.08349325418, sphere 0.08316977147. Source rule groups 4/5, 118/128. Destination 37/39, 177/196. |
| Reverse log loss | pass | 0.00118126925301593 | 5 | Ordinary 0.3105300859, sphere 0.3093488166. Source rule groups 4/5, 118/128. Destination 37/39, 177/196. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21580

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early occipital slow fraction above the calibration median] and [early central alpha fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.54470405059082e-08 | 5 | Ordinary 0.05654250948, sphere 0.05654246404. Source rule groups 2/39, 12/196. Destination 1/5, 7/128. |
| Forward log loss | pass | 3.87467749884962e-07 | 5 | Ordinary 0.2274688829, sphere 0.2274684955. Source rule groups 2/39, 12/196. Destination 1/5, 7/128. |
| Reverse Brier loss | pass | 0.000420907582150451 | 5 | Ordinary 0.0578566787, sphere 0.05743577112. Source rule groups 1/5, 7/128. Destination 2/39, 12/196. |
| Reverse log loss | pass | 0.00164729056962479 | 5 | Ordinary 0.2347110684, sphere 0.2330637778. Source rule groups 1/5, 7/128. Destination 2/39, 12/196. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21585

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -9.7340831393955e-07 | 64 | Ordinary 0.07548551629, sphere 0.07548648969. Source rule groups 115/125, 99/110. Destination 62/64, 60/69. |
| Forward log loss | fail | -4.29845453187028e-06 | 64 | Ordinary 0.2830587489, sphere 0.2830630474. Source rule groups 115/125, 99/110. Destination 62/64, 60/69. |
| Reverse Brier loss | fail | -3.24106535411067e-05 | 64 | Ordinary 0.08150051288, sphere 0.08153292354. Source rule groups 62/64, 60/69. Destination 115/125, 99/110. |
| Reverse log loss | fail | -0.000325819435585517 | 64 | Ordinary 0.3020731295, sphere 0.3023989489. Source rule groups 62/64, 60/69. Destination 115/125, 99/110. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21590

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early occipital slow fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.1541529373188e-06 | 64 | Ordinary 0.05623185605, sphere 0.0562330102. Source rule groups 6/125, 8/110. Destination 2/64, 6/69. |
| Forward log loss | fail | -5.08512736338562e-06 | 64 | Ordinary 0.2248066205, sphere 0.2248117056. Source rule groups 6/125, 8/110. Destination 2/64, 6/69. |
| Reverse Brier loss | pass | 5.07313289554306e-06 | 64 | Ordinary 0.05589147336, sphere 0.05588640022. Source rule groups 2/64, 6/69. Destination 6/125, 8/110. |
| Reverse log loss | pass | 4.22911429028561e-05 | 64 | Ordinary 0.2245846167, sphere 0.2245423255. Source rule groups 2/64, 6/69. Destination 6/125, 8/110. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21595

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 7.1013400272657e-07 | 64 | Ordinary 0.07577734746, sphere 0.07577663732. Source rule groups 127/138, 87/97. Destination 60/64, 62/69. |
| Forward log loss | pass | 4.72664722539484e-06 | 64 | Ordinary 0.2848019141, sphere 0.2847971874. Source rule groups 127/138, 87/97. Destination 60/64, 62/69. |
| Reverse Brier loss | fail | -2.01674909584837e-06 | 64 | Ordinary 0.08126450339, sphere 0.08126652014. Source rule groups 60/64, 62/69. Destination 127/138, 87/97. |
| Reverse log loss | fail | -1.22700222333072e-05 | 64 | Ordinary 0.3003740785, sphere 0.3003863485. Source rule groups 60/64, 62/69. Destination 127/138, 87/97. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21600

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early occipital slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.92942579468891e-07 | 64 | Ordinary 0.05650710854, sphere 0.05650730149. Source rule groups 8/138, 6/97. Destination 3/64, 5/69. |
| Forward log loss | fail | -1.61305793244804e-06 | 64 | Ordinary 0.2271664042, sphere 0.2271680172. Source rule groups 8/138, 6/97. Destination 3/64, 5/69. |
| Reverse Brier loss | pass | 1.46401991163447e-06 | 64 | Ordinary 0.05605648653, sphere 0.05605502251. Source rule groups 3/64, 5/69. Destination 8/138, 6/97. |
| Reverse log loss | pass | 1.1210329793121e-05 | 64 | Ordinary 0.2260377637, sphere 0.2260265534. Source rule groups 3/64, 5/69. Destination 8/138, 6/97. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 21605

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 7.9191549713642e-07 | 59 | Ordinary 0.07593005675, sphere 0.07592926484. Source rule groups 84/91, 130/144. Destination 68/74, 54/59. |
| Forward log loss | pass | 4.77628036882338e-06 | 59 | Ordinary 0.2857178559, sphere 0.2857130796. Source rule groups 84/91, 130/144. Destination 68/74, 54/59. |
| Reverse Brier loss | fail | -2.22687432174795e-07 | 59 | Ordinary 0.08135610346, sphere 0.08135632615. Source rule groups 68/74, 54/59. Destination 84/91, 130/144. |
| Reverse log loss | fail | -1.37645818537591e-06 | 59 | Ordinary 0.30093278, sphere 0.3009341565. Source rule groups 68/74, 54/59. Destination 84/91, 130/144. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21610

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early occipital slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.94748650803045e-06 | 59 | Ordinary 0.05668292896, sphere 0.05668098147. Source rule groups 6/91, 8/144. Destination 3/74, 5/59. |
| Forward log loss | pass | 1.56664603457035e-05 | 59 | Ordinary 0.2286545173, sphere 0.2286388508. Source rule groups 6/91, 8/144. Destination 3/74, 5/59. |
| Reverse Brier loss | pass | 1.32061074256951e-05 | 59 | Ordinary 0.05634208938, sphere 0.05632888327. Source rule groups 3/74, 5/59. Destination 6/91, 8/144. |
| Reverse log loss | pass | 8.5848677814554e-05 | 59 | Ordinary 0.2282677318, sphere 0.2281818831. Source rule groups 3/74, 5/59. Destination 6/91, 8/144. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21615

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.84832290761605e-06 | 63 | Ordinary 0.07626944972, sphere 0.07626760139. Source rule groups 104/113, 110/122. Destination 62/70, 60/63. |
| Forward log loss | pass | 1.00157151588509e-05 | 63 | Ordinary 0.2877545737, sphere 0.287744558. Source rule groups 104/113, 110/122. Destination 62/70, 60/63. |
| Reverse Brier loss | fail | -1.02386991456538e-05 | 63 | Ordinary 0.08195598211, sphere 0.08196622081. Source rule groups 62/70, 60/63. Destination 104/113, 110/122. |
| Reverse log loss | fail | -0.000109698556029214 | 63 | Ordinary 0.304833576, sphere 0.3049432746. Source rule groups 62/70, 60/63. Destination 104/113, 110/122. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21620

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early central alpha fraction above the calibration median] and [early eye-channel slow fraction above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.25987686520002e-07 | 63 | Ordinary 0.05661693983, sphere 0.05661631384. Source rule groups 6/113, 8/122. Destination 5/70, 3/63. |
| Forward log loss | pass | 4.93876628501755e-06 | 63 | Ordinary 0.2281045681, sphere 0.2280996293. Source rule groups 6/113, 8/122. Destination 5/70, 3/63. |
| Reverse Brier loss | pass | 2.17185744467996e-06 | 63 | Ordinary 0.05615329003, sphere 0.05615111817. Source rule groups 5/70, 3/63. Destination 6/113, 8/122. |
| Reverse log loss | pass | 1.58977806616056e-05 | 63 | Ordinary 0.2268399547, sphere 0.2268240569. Source rule groups 5/70, 3/63. Destination 6/113, 8/122. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21625

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.30964028369507e-06 | 65 | Ordinary 0.07596708378, sphere 0.07596277414. Source rule groups 82/92, 132/143. Destination 62/68, 60/65. |
| Forward log loss | pass | 2.4203117215682e-05 | 65 | Ordinary 0.2859077723, sphere 0.2858835692. Source rule groups 82/92, 132/143. Destination 62/68, 60/65. |
| Reverse Brier loss | fail | -6.05558123492611e-07 | 65 | Ordinary 0.08130801189, sphere 0.08130861745. Source rule groups 62/68, 60/65. Destination 82/92, 132/143. |
| Reverse log loss | fail | -3.68368612113645e-06 | 65 | Ordinary 0.3006315622, sphere 0.3006352459. Source rule groups 62/68, 60/65. Destination 82/92, 132/143. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21630

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early central alpha fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.3352680594716e-07 | 65 | Ordinary 0.05655523953, sphere 0.05655480601. Source rule groups 6/92, 8/143. Destination 4/68, 4/65. |
| Forward log loss | pass | 3.52963434033238e-06 | 65 | Ordinary 0.2275738587, sphere 0.2275703291. Source rule groups 6/92, 8/143. Destination 4/68, 4/65. |
| Reverse Brier loss | pass | 2.36828084580754e-07 | 65 | Ordinary 0.05606437481, sphere 0.05606413798. Source rule groups 4/68, 4/65. Destination 6/92, 8/143. |
| Reverse log loss | pass | 1.92608216412204e-06 | 65 | Ordinary 0.2261222167, sphere 0.2261202906. Source rule groups 4/68, 4/65. Destination 6/92, 8/143. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21635

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.34798848285089e-06 | 62 | Ordinary 0.07578467023, sphere 0.07578232224. Source rule groups 123/137, 91/98. Destination 56/62, 66/71. |
| Forward log loss | pass | 1.52501935262173e-05 | 62 | Ordinary 0.2848205282, sphere 0.284805278. Source rule groups 123/137, 91/98. Destination 56/62, 66/71. |
| Reverse Brier loss | fail | -1.11907058457372e-06 | 62 | Ordinary 0.08121968021, sphere 0.08122079928. Source rule groups 56/62, 66/71. Destination 123/137, 91/98. |
| Reverse log loss | fail | -6.11029132208118e-06 | 62 | Ordinary 0.3000822658, sphere 0.3000883761. Source rule groups 56/62, 66/71. Destination 123/137, 91/98. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21640

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early central alpha fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.14796146651553e-07 | 62 | Ordinary 0.05660869991, sphere 0.05660808511. Source rule groups 8/137, 6/98. Destination 6/62, 2/71. |
| Forward log loss | pass | 5.1658971758628e-06 | 62 | Ordinary 0.2280329577, sphere 0.2280277918. Source rule groups 8/137, 6/98. Destination 6/62, 2/71. |
| Reverse Brier loss | pass | 2.03365481652798e-05 | 62 | Ordinary 0.05644666444, sphere 0.05642632789. Source rule groups 6/62, 2/71. Destination 8/137, 6/98. |
| Reverse log loss | pass | 8.83909470106581e-05 | 62 | Ordinary 0.2290136736, sphere 0.2289252826. Source rule groups 6/62, 2/71. Destination 8/137, 6/98. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21645

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.8393930325703e-06 | 64 | Ordinary 0.07618503096, sphere 0.07618119157. Source rule groups 102/114, 112/121. Destination 64/69, 58/64. |
| Forward log loss | pass | 2.0410569903373e-05 | 64 | Ordinary 0.2872219748, sphere 0.2872015642. Source rule groups 102/114, 112/121. Destination 64/69, 58/64. |
| Reverse Brier loss | pass | 1.49723002360047e-06 | 64 | Ordinary 0.08157287826, sphere 0.08157138103. Source rule groups 64/69, 58/64. Destination 102/114, 112/121. |
| Reverse log loss | pass | 8.32295823804952e-06 | 64 | Ordinary 0.302294104, sphere 0.3022857811. Source rule groups 64/69, 58/64. Destination 102/114, 112/121. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21650

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early eye-channel slow fraction above the calibration median] and [occipital alpha fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.97721536636386e-06 | 64 | Ordinary 0.05674392029, sphere 0.05674194307. Source rule groups 8/114, 6/121. Destination 3/69, 5/64. |
| Forward log loss | pass | 1.38774858306767e-05 | 64 | Ordinary 0.2291824312, sphere 0.2291685537. Source rule groups 8/114, 6/121. Destination 3/69, 5/64. |
| Reverse Brier loss | pass | 6.29102377496665e-06 | 64 | Ordinary 0.05631483218, sphere 0.05630854115. Source rule groups 3/69, 5/64. Destination 8/114, 6/121. |
| Reverse log loss | pass | 4.09334927236049e-05 | 64 | Ordinary 0.2281327451, sphere 0.2280918116. Source rule groups 3/69, 5/64. Destination 8/114, 6/121. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21655

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.36996664484956e-06 | 49 | Ordinary 0.07616983131, sphere 0.07616746134. Source rule groups 105/117, 109/118. Destination 46/49, 76/84. |
| Forward log loss | pass | 1.25489976832149e-05 | 49 | Ordinary 0.2871458531, sphere 0.2871333041. Source rule groups 105/117, 109/118. Destination 46/49, 76/84. |
| Reverse Brier loss | fail | -2.51808221399252e-06 | 49 | Ordinary 0.08164499182, sphere 0.08164750991. Source rule groups 46/49, 76/84. Destination 105/117, 109/118. |
| Reverse log loss | fail | -1.96320457488408e-05 | 49 | Ordinary 0.3027970633, sphere 0.3028166953. Source rule groups 46/49, 76/84. Destination 105/117, 109/118. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21660

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [early eye-channel slow fraction above the calibration median] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.03442208131333e-07 | 49 | Ordinary 0.05654423884, sphere 0.0565439354. Source rule groups 8/117, 6/118. Destination 3/49, 5/84. |
| Forward log loss | pass | 2.33701234730876e-06 | 49 | Ordinary 0.2274801984, sphere 0.2274778614. Source rule groups 8/117, 6/118. Destination 3/49, 5/84. |
| Reverse Brier loss | fail | -4.31824512675538e-08 | 49 | Ordinary 0.05603769183, sphere 0.05603773502. Source rule groups 3/49, 5/84. Destination 8/117, 6/118. |
| Reverse log loss | fail | -3.40866811110452e-07 | 49 | Ordinary 0.2259028039, sphere 0.2259031448. Source rule groups 3/49, 5/84. Destination 8/117, 6/118. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21665

Reports after awakening. Outcome: a report with recalled dream content. Rule: exactly one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.71862580043802e-05 | 63 | Ordinary 0.07637820189, sphere 0.07635101564. Source rule groups 61/70, 153/165. Destination 58/63, 64/70. |
| Forward log loss | pass | 0.000135950624321091 | 63 | Ordinary 0.288147282, sphere 0.2880113313. Source rule groups 61/70, 153/165. Destination 58/63, 64/70. |
| Reverse Brier loss | pass | 4.67391813849249e-07 | 63 | Ordinary 0.08144566523, sphere 0.08144519784. Source rule groups 58/63, 64/70. Destination 61/70, 153/165. |
| Reverse log loss | pass | 2.89182437268609e-06 | 63 | Ordinary 0.3014946623, sphere 0.3014917705. Source rule groups 58/63, 64/70. Destination 61/70, 153/165. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a report with recalled dream content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 21670

Reports after awakening. Outcome: a reported impression of dreaming without content. Rule: exactly one of [occipital alpha fraction rising from early to late] and [central slow fraction rising from early to late]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 8.13413065091362e-06 | 63 | Ordinary 0.05660270065, sphere 0.05659456652. Source rule groups 6/70, 8/165. Destination 4/63, 4/70. |
| Forward log loss | pass | 5.75749373417089e-05 | 63 | Ordinary 0.2278947497, sphere 0.2278371747. Source rule groups 6/70, 8/165. Destination 4/63, 4/70. |
| Reverse Brier loss | fail | -4.61723363438804e-07 | 63 | Ordinary 0.05599755078, sphere 0.05599801251. Source rule groups 4/63, 4/70. Destination 6/70, 8/165. |
| Reverse log loss | fail | -3.70069868327327e-06 | 63 | Ordinary 0.2255719329, sphere 0.2255756336. Source rule groups 4/63, 4/70. Destination 6/70, 8/165. |

**Who** supplied the observations? Reports after awakening. **What** was tested? a reported impression of dreaming without content. **Where** can the source be traced? `results/dream_probe/features.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? One 8-second window setting per labeled episode. French Oudiette episodes calibrate and Finnish Turku episodes evaluate. The cohorts differ in sleep stage and protocol. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).
