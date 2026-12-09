# Questions across all future actions · Spherical versus ordinary pooling

Every heading opens one four-test series. Score means ordinary loss minus spherical loss.

## Phase 22575

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [first action merging states] and [second action having a fixed point]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.53156665960719e-08 | 750 | Ordinary 0.2462487429, sphere 0.2462487276. Source rule groups 426/750, 496/906. Destination 429/771, 512/903. |
| Forward log loss | pass | 3.07599783422319e-08 | 750 | Ordinary 0.6856274729, sphere 0.6856274421. Source rule groups 426/750, 496/906. Destination 429/771, 512/903. |
| Reverse Brier loss | fail | -6.42656453053725e-09 | 750 | Ordinary 0.2468672982, sphere 0.2468673046. Source rule groups 429/771, 512/903. Destination 426/750, 496/906. |
| Reverse log loss | fail | -1.31132168457171e-08 | 750 | Ordinary 0.6868706362, sphere 0.6868706493. Source rule groups 429/771, 512/903. Destination 426/750, 496/906. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22580

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [first action merging states] and [second action having a fixed point]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.21336262504301e-06 | 750 | Ordinary 0.2003149756, sphere 0.2003117622. Source rule groups 246/750, 232/906. Destination 238/771, 228/903. |
| Forward log loss | pass | 8.11281971635491e-06 | 750 | Ordinary 0.5900195028, sphere 0.59001139. Source rule groups 246/750, 232/906. Destination 238/771, 228/903. |
| Reverse Brier loss | fail | -2.54629133564221e-06 | 750 | Ordinary 0.2046302645, sphere 0.2046328108. Source rule groups 238/771, 228/903. Destination 246/750, 232/906. |
| Reverse log loss | fail | -5.97922111511551e-06 | 750 | Ordinary 0.5992074777, sphere 0.599213457. Source rule groups 238/771, 228/903. Destination 246/750, 232/906. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22585

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [first action merging states] and [the two actions commuting]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -8.39882223296895e-07 | 226 | Ordinary 0.2464561063, sphere 0.2464569462. Source rule groups 787/1430, 135/226. Destination 818/1441, 123/233. |
| Forward log loss | fail | -1.72109532825537e-06 | 226 | Ordinary 0.686050088, sphere 0.6860518091. Source rule groups 787/1430, 135/226. Destination 818/1441, 123/233. |
| Reverse Brier loss | pass | 3.56495082565189e-07 | 226 | Ordinary 0.2470741547, sphere 0.2470737982. Source rule groups 818/1441, 123/233. Destination 787/1430, 135/226. |
| Reverse log loss | pass | 7.18346634842604e-07 | 226 | Ordinary 0.6872891669, sphere 0.6872884486. Source rule groups 818/1441, 123/233. Destination 787/1430, 135/226. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22590

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [first action merging states] and [the two actions commuting]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.80455374295319e-05 | 226 | Ordinary 0.1996224756, sphere 0.1995844301. Source rule groups 447/1430, 31/226. Destination 423/1441, 43/233. |
| Forward log loss | pass | 0.000113610348894233 | 226 | Ordinary 0.5880821035, sphere 0.5879684932. Source rule groups 447/1430, 31/226. Destination 423/1441, 43/233. |
| Reverse Brier loss | pass | 4.06167145201031e-05 | 226 | Ordinary 0.2035421034, sphere 0.2035014867. Source rule groups 423/1441, 43/233. Destination 447/1430, 31/226. |
| Reverse log loss | pass | 0.000114691861503702 | 226 | Ordinary 0.5962890586, sphere 0.5961743667. Source rule groups 423/1441, 43/233. Destination 447/1430, 31/226. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22595

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [first action merging states] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 8.49372523036018e-05 | 758 | Ordinary 0.2316853812, sphere 0.2316004439. Source rule groups 315/758, 607/898. Destination 312/769, 629/905. |
| Forward log loss | pass | 0.000178487426289786 | 758 | Ordinary 0.6560140439, sphere 0.6558355564. Source rule groups 315/758, 607/898. Destination 312/769, 629/905. |
| Reverse Brier loss | pass | 7.50369826341413e-05 | 758 | Ordinary 0.2333144879, sphere 0.2332394509. Source rule groups 312/769, 629/905. Destination 315/758, 607/898. |
| Reverse log loss | pass | 0.000159031627270823 | 758 | Ordinary 0.6592699769, sphere 0.6591109453. Source rule groups 312/769, 629/905. Destination 315/758, 607/898. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22600

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [first action merging states] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 8.73317819812536e-05 | 758 | Ordinary 0.1900136912, sphere 0.1899263595. Source rule groups 315/758, 163/898. Destination 317/769, 149/905. |
| Forward log loss | pass | 0.000287249623213581 | 758 | Ordinary 0.5647888548, sphere 0.5645016052. Source rule groups 315/758, 163/898. Destination 317/769, 149/905. |
| Reverse Brier loss | pass | 1.10075446501101e-05 | 758 | Ordinary 0.1948631994, sphere 0.1948521919. Source rule groups 317/769, 149/905. Destination 315/758, 163/898. |
| Reverse log loss | pass | 0.00010237145965919 | 758 | Ordinary 0.5750919031, sphere 0.5749895316. Source rule groups 317/769, 149/905. Destination 315/758, 163/898. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22605

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [first action merging states] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.0176645726434244 | 565 | Ordinary 0.1253253275, sphere 0.1076607548. Source rule groups 922/1084, 0/572. Destination 941/1109, 0/565. |
| Forward log loss | pass | 0.0492718980926508 | 565 | Ordinary 0.4300220956, sphere 0.3807501975. Source rule groups 922/1084, 0/572. Destination 941/1109, 0/565. |
| Reverse Brier loss | pass | 0.0181725153558799 | 565 | Ordinary 0.1244154178, sphere 0.1062429024. Source rule groups 941/1109, 0/565. Destination 922/1084, 0/572. |
| Reverse log loss | pass | 0.0504389123576252 | 565 | Ordinary 0.4281616515, sphere 0.3777227391. Source rule groups 941/1109, 0/565. Destination 922/1084, 0/572. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22610

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [first action merging states] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000449598539255469 | 565 | Ordinary 0.1615948153, sphere 0.1611452168. Source rule groups 134/1084, 344/572. Destination 126/1109, 340/565. |
| Forward log loss | pass | 0.00172245565213414 | 565 | Ordinary 0.4980979033, sphere 0.4963754476. Source rule groups 134/1084, 344/572. Destination 126/1109, 340/565. |
| Reverse Brier loss | pass | 0.000237751077871995 | 565 | Ordinary 0.1661607416, sphere 0.1659229905. Source rule groups 126/1109, 340/565. Destination 134/1084, 344/572. |
| Reverse log loss | pass | 0.00122417843502165 | 565 | Ordinary 0.5074487968, sphere 0.5062246184. Source rule groups 126/1109, 340/565. Destination 134/1084, 344/572. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22615

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [second action having a fixed point] and [the two actions commuting]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -6.89635465317417e-07 | 278 | Ordinary 0.2463949919, sphere 0.2463956815. Source rule groups 747/1364, 175/292. Destination 789/1396, 152/278. |
| Forward log loss | fail | -1.41488999405581e-06 | 278 | Ordinary 0.685925587, sphere 0.6859270019. Source rule groups 747/1364, 175/292. Destination 789/1396, 152/278. |
| Reverse Brier loss | pass | 9.67996911238611e-08 | 278 | Ordinary 0.2469567681, sphere 0.2469566713. Source rule groups 789/1396, 152/278. Destination 747/1364, 175/292. |
| Reverse log loss | pass | 1.95842711825378e-07 | 278 | Ordinary 0.6870519454, sphere 0.6870517495. Source rule groups 789/1396, 152/278. Destination 747/1364, 175/292. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22620

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [second action having a fixed point] and [the two actions commuting]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.92531886991943e-05 | 278 | Ordinary 0.1992887283, sphere 0.1992394751. Source rule groups 432/1364, 46/292. Destination 416/1396, 50/278. |
| Forward log loss | pass | 0.000142187246156666 | 278 | Ordinary 0.5872558158, sphere 0.5871136286. Source rule groups 432/1364, 46/292. Destination 416/1396, 50/278. |
| Reverse Brier loss | pass | 4.40323836688461e-05 | 278 | Ordinary 0.2032336438, sphere 0.2031896114. Source rule groups 416/1396, 50/278. Destination 432/1364, 46/292. |
| Reverse log loss | pass | 0.000125681499118735 | 278 | Ordinary 0.5954957452, sphere 0.5953700637. Source rule groups 416/1396, 50/278. Destination 432/1364, 46/292. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22625

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [second action having a fixed point] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 7.2342125506164e-05 | 806 | Ordinary 0.2332245173, sphere 0.2331521752. Source rule groups 380/850, 542/806. Destination 348/832, 593/842. |
| Forward log loss | pass | 0.000152857887183999 | 806 | Ordinary 0.6591052615, sphere 0.6589524036. Source rule groups 380/850, 542/806. Destination 348/832, 593/842. |
| Reverse Brier loss | pass | 5.9824806491332e-05 | 806 | Ordinary 0.2357977983, sphere 0.2357379735. Source rule groups 348/832, 593/842. Destination 380/850, 542/806. |
| Reverse log loss | pass | 0.000128180727925531 | 806 | Ordinary 0.6642815303, sphere 0.6641533496. Source rule groups 348/832, 593/842. Destination 380/850, 542/806. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22630

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [second action having a fixed point] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 8.35375738211797e-05 | 806 | Ordinary 0.192315312, sphere 0.1922317744. Source rule groups 325/850, 153/806. Destination 327/832, 139/842. |
| Forward log loss | pass | 0.000253754552297814 | 806 | Ordinary 0.5702665471, sphere 0.5700127925. Source rule groups 325/850, 153/806. Destination 327/832, 139/842. |
| Reverse Brier loss | pass | 1.96896410207814e-05 | 806 | Ordinary 0.1976844346, sphere 0.197664745. Source rule groups 327/832, 139/842. Destination 325/850, 153/806. |
| Reverse log loss | pass | 9.65695122812082e-05 | 806 | Ordinary 0.5819203983, sphere 0.5818238288. Source rule groups 327/832, 139/842. Destination 325/850, 153/806. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22635

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [second action having a fixed point] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.0153071026361816 | 513 | Ordinary 0.1413141498, sphere 0.1260070471. Source rule groups 922/1134, 0/522. Destination 941/1161, 0/513. |
| Forward log loss | pass | 0.0427869715718823 | 513 | Ordinary 0.464767506, sphere 0.4219805344. Source rule groups 922/1134, 0/522. Destination 941/1161, 0/513. |
| Reverse Brier loss | pass | 0.0158636682205617 | 513 | Ordinary 0.1400953426, sphere 0.1242316743. Source rule groups 941/1161, 0/513. Destination 922/1134, 0/522. |
| Reverse log loss | pass | 0.0441026200413679 | 513 | Ordinary 0.4622789346, sphere 0.4181763145. Source rule groups 941/1161, 0/513. Destination 922/1134, 0/522. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22640

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [second action having a fixed point] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000311468220108968 | 513 | Ordinary 0.1633057026, sphere 0.1629942344. Source rule groups 154/1134, 324/522. Destination 150/1161, 316/513. |
| Forward log loss | pass | 0.00121304408310907 | 513 | Ordinary 0.5031957808, sphere 0.5019827367. Source rule groups 154/1134, 324/522. Destination 150/1161, 316/513. |
| Reverse Brier loss | pass | 0.000107069375651109 | 513 | Ordinary 0.1672600781, sphere 0.1671530087. Source rule groups 150/1161, 316/513. Destination 154/1134, 324/522. |
| Reverse log loss | pass | 0.000732640390207151 | 513 | Ordinary 0.5111911054, sphere 0.5104584651. Source rule groups 150/1161, 316/513. Destination 154/1134, 324/522. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22645

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [the two actions commuting] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.62514444820672e-05 | 231 | Ordinary 0.2439887231, sphere 0.2439624717. Source rule groups 750/1415, 172/241. Destination 782/1443, 159/231. |
| Forward log loss | pass | 5.66813082634177e-05 | 231 | Ordinary 0.6809576689, sphere 0.6809009876. Source rule groups 750/1415, 172/241. Destination 782/1443, 159/231. |
| Reverse Brier loss | pass | 2.68907508116367e-05 | 231 | Ordinary 0.2441456318, sphere 0.2441187411. Source rule groups 782/1443, 159/231. Destination 750/1415, 172/241. |
| Reverse log loss | pass | 5.74319824169223e-05 | 231 | Ordinary 0.681256613, sphere 0.681199181. Source rule groups 782/1443, 159/231. Destination 750/1415, 172/241. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22650

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [the two actions commuting] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000156996121099456 | 231 | Ordinary 0.1976712381, sphere 0.197514242. Source rule groups 447/1415, 31/241. Destination 441/1443, 25/231. |
| Forward log loss | pass | 0.000479252662393348 | 231 | Ordinary 0.5828958362, sphere 0.5824165835. Source rule groups 447/1415, 31/241. Destination 441/1443, 25/231. |
| Reverse Brier loss | pass | 0.000129709622362778 | 231 | Ordinary 0.2020778195, sphere 0.2019481099. Source rule groups 441/1443, 25/231. Destination 447/1415, 31/241. |
| Reverse log loss | pass | 0.000423602646339338 | 231 | Ordinary 0.5921782226, sphere 0.59175462. Source rule groups 441/1443, 25/231. Destination 447/1415, 31/241. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22655

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [the two actions commuting] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00385579662670749 | 139 | Ordinary 0.2228909774, sphere 0.2190351808. Source rule groups 922/1517, 0/139. Destination 941/1522, 0/152. |
| Forward log loss | pass | 0.0107288128249816 | 139 | Ordinary 0.6368309979, sphere 0.6261021851. Source rule groups 922/1517, 0/139. Destination 941/1522, 0/152. |
| Reverse Brier loss | pass | 0.00364671331714839 | 139 | Ordinary 0.2253667643, sphere 0.221720051. Source rule groups 941/1522, 0/152. Destination 922/1517, 0/139. |
| Reverse log loss | pass | 0.0100953168743648 | 139 | Ordinary 0.6419945941, sphere 0.6318992773. Source rule groups 941/1522, 0/152. Destination 922/1517, 0/139. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22660

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [the two actions commuting] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -9.71100298036154e-07 | 139 | Ordinary 0.2000938587, sphere 0.2000948298. Source rule groups 415/1517, 63/139. Destination 409/1522, 57/152. |
| Forward log loss | fail | -1.85318960699288e-06 | 139 | Ordinary 0.5895711152, sphere 0.5895729684. Source rule groups 415/1517, 63/139. Destination 409/1522, 57/152. |
| Reverse Brier loss | fail | -1.99304806826339e-05 | 139 | Ordinary 0.2041820484, sphere 0.2042019789. Source rule groups 409/1522, 57/152. Destination 415/1517, 63/139. |
| Reverse log loss | fail | -4.53031797145176e-05 | 139 | Ordinary 0.5982130095, sphere 0.5982583127. Source rule groups 409/1522, 57/152. Destination 415/1517, 63/139. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22665

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: both [at least one state permitting either reply] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00990725969835268 | 359 | Ordinary 0.1814547944, sphere 0.1715475347. Source rule groups 922/1286, 0/370. Destination 941/1315, 0/359. |
| Forward log loss | pass | 0.0278487655518714 | 359 | Ordinary 0.5501399261, sphere 0.5222911605. Source rule groups 922/1286, 0/370. Destination 941/1315, 0/359. |
| Reverse Brier loss | pass | 0.0104428383264756 | 359 | Ordinary 0.1800742622, sphere 0.1696314239. Source rule groups 941/1315, 0/359. Destination 922/1286, 0/370. |
| Reverse log loss | pass | 0.0291602439111399 | 359 | Ordinary 0.5473047526, sphere 0.5181445087. Source rule groups 941/1315, 0/359. Destination 922/1286, 0/370. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22670

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: both [at least one state permitting either reply] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.55344499145183e-05 | 359 | Ordinary 0.1800883872, sphere 0.1801439217. Source rule groups 251/1286, 227/370. Destination 253/1315, 213/359. |
| Forward log loss | fail | -2.74654315932654e-05 | 359 | Ordinary 0.5438507452, sphere 0.5438782107. Source rule groups 251/1286, 227/370. Destination 253/1315, 213/359. |
| Reverse Brier loss | fail | -0.000196520572800785 | 359 | Ordinary 0.1832899827, sphere 0.1834865033. Source rule groups 253/1315, 213/359. Destination 251/1286, 227/370. |
| Reverse log loss | fail | -0.000336930333105889 | 359 | Ordinary 0.5503013577, sphere 0.550638288. Source rule groups 253/1315, 213/359. Destination 251/1286, 227/370. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22675

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [first action merging states] and [second action having a fixed point]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.43406798950252e-08 | 108 | Ordinary 0.2462272348, sphere 0.2462271705. Source rule groups 58/108, 864/1548. Destination 68/114, 873/1560. |
| Forward log loss | pass | 1.29816721150533e-07 | 108 | Ordinary 0.6855837032, sphere 0.6855835733. Source rule groups 58/108, 864/1548. Destination 68/114, 873/1560. |
| Reverse Brier loss | fail | -2.49917819161727e-07 | 108 | Ordinary 0.2468716997, sphere 0.2468719496. Source rule groups 68/114, 873/1560. Destination 58/108, 864/1548. |
| Reverse log loss | fail | -5.12577077338428e-07 | 108 | Ordinary 0.686880308, sphere 0.6868808206. Source rule groups 68/114, 873/1560. Destination 58/108, 864/1548. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22680

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [first action merging states] and [second action having a fixed point]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 8.29497213639119e-07 | 108 | Ordinary 0.2007754065, sphere 0.200774577. Source rule groups 42/108, 436/1548. Destination 38/114, 428/1560. |
| Forward log loss | pass | 1.87998671530298e-06 | 108 | Ordinary 0.5911615004, sphere 0.5911596204. Source rule groups 42/108, 436/1548. Destination 38/114, 428/1560. |
| Reverse Brier loss | fail | -3.90536507127726e-06 | 108 | Ordinary 0.2050949152, sphere 0.2050988206. Source rule groups 38/114, 428/1560. Destination 42/108, 436/1548. |
| Reverse log loss | fail | -9.19036277247098e-06 | 108 | Ordinary 0.6003731915, sphere 0.6003823818. Source rule groups 38/114, 428/1560. Destination 42/108, 436/1548. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22685

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [first action merging states] and [the two actions commuting]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.80081754072881e-08 | 248 | Ordinary 0.2462074445, sphere 0.2462073965. Source rule groups 134/248, 788/1408. Destination 166/292, 775/1382. |
| Forward log loss | pass | 9.69353730617684e-08 | 248 | Ordinary 0.6855436969, sphere 0.6855436. Source rule groups 134/248, 788/1408. Destination 166/292, 775/1382. |
| Reverse Brier loss | fail | -9.56383416905737e-09 | 248 | Ordinary 0.2468254308, sphere 0.2468254403. Source rule groups 166/292, 775/1382. Destination 134/248, 788/1408. |
| Reverse log loss | fail | -1.94576186274276e-08 | 248 | Ordinary 0.6867856016, sphere 0.6867856211. Source rule groups 166/292, 775/1382. Destination 134/248, 788/1408. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22690

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [first action merging states] and [the two actions commuting]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.26203122549351e-05 | 248 | Ordinary 0.1991325796, sphere 0.1991451999. Source rule groups 102/248, 376/1408. Destination 112/292, 354/1382. |
| Forward log loss | fail | -2.7075408136179e-05 | 248 | Ordinary 0.5872932833, sphere 0.5873203587. Source rule groups 102/248, 376/1408. Destination 112/292, 354/1382. |
| Reverse Brier loss | fail | -2.5807142952472e-05 | 248 | Ordinary 0.2036406739, sphere 0.2036664811. Source rule groups 112/292, 354/1382. Destination 102/248, 376/1408. |
| Reverse log loss | fail | -5.82862864388911e-05 | 248 | Ordinary 0.5969214275, sphere 0.5969797138. Source rule groups 112/292, 354/1382. Destination 102/248, 376/1408. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22695

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [first action merging states] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.40490816879447e-05 | 115 | Ordinary 0.2417885721, sphere 0.241724523. Source rule groups 32/115, 890/1541. Destination 34/119, 907/1555. |
| Forward log loss | pass | 0.000131742088474107 | 115 | Ordinary 0.6766425652, sphere 0.6765108231. Source rule groups 32/115, 890/1541. Destination 34/119, 907/1555. |
| Reverse Brier loss | pass | 6.23075445327081e-05 | 115 | Ordinary 0.2425029694, sphere 0.2424406618. Source rule groups 34/119, 907/1555. Destination 32/115, 890/1541. |
| Reverse log loss | pass | 0.000127621282606127 | 115 | Ordinary 0.678082426, sphere 0.6779548047. Source rule groups 34/119, 907/1555. Destination 32/115, 890/1541. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22700

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [first action merging states] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.79634333831824e-05 | 115 | Ordinary 0.1970230044, sphere 0.1970509678. Source rule groups 70/115, 408/1541. Destination 62/119, 404/1555. |
| Forward log loss | fail | -5.53769747539956e-05 | 115 | Ordinary 0.5827813105, sphere 0.5828366875. Source rule groups 70/115, 408/1541. Destination 62/119, 404/1555. |
| Reverse Brier loss | fail | -9.39917659666389e-05 | 115 | Ordinary 0.200738696, sphere 0.2008326878. Source rule groups 62/119, 404/1555. Destination 70/115, 408/1541. |
| Reverse log loss | fail | -0.000195948558117887 | 115 | Ordinary 0.5905233604, sphere 0.590719309. Source rule groups 62/119, 404/1555. Destination 70/115, 408/1541. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22705

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [first action merging states] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00399599479163862 | 204 | Ordinary 0.2232724446, sphere 0.2192764499. Source rule groups 204/204, 718/1452. Destination 231/231, 710/1443. |
| Forward log loss | pass | 0.0133586309290779 | 204 | Ordinary 0.6341264995, sphere 0.6207678686. Source rule groups 204/204, 718/1452. Destination 231/231, 710/1443. |
| Reverse Brier loss | pass | 0.00351458887164793 | 204 | Ordinary 0.2260706438, sphere 0.2225560549. Source rule groups 231/231, 710/1443. Destination 204/204, 718/1452. |
| Reverse log loss | pass | 0.0118962492544984 | 204 | Ordinary 0.6401819173, sphere 0.6282856681. Source rule groups 231/231, 710/1443. Destination 204/204, 718/1452. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22710

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [first action merging states] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00175035120293246 | 204 | Ordinary 0.1915691308, sphere 0.1898187796. Source rule groups 0/204, 478/1452. Destination 0/231, 466/1443. |
| Forward log loss | pass | 0.00836966881097567 | 204 | Ordinary 0.5643595581, sphere 0.5559898893. Source rule groups 0/204, 478/1452. Destination 0/231, 466/1443. |
| Reverse Brier loss | pass | 0.00146008676417853 | 204 | Ordinary 0.196758297, sphere 0.1952982102. Source rule groups 0/231, 466/1443. Destination 0/204, 478/1452. |
| Reverse log loss | pass | 0.00725097696534416 | 204 | Ordinary 0.5758398429, sphere 0.5685888659. Source rule groups 0/231, 466/1443. Destination 0/204, 478/1452. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22715

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [second action having a fixed point] and [the two actions commuting]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.08131375970078e-08 | 424 | Ordinary 0.2462588742, sphere 0.2462589051. Source rule groups 250/440, 672/1216. Destination 230/424, 711/1250. |
| Forward log loss | fail | -6.26751034404904e-08 | 424 | Ordinary 0.6856481864, sphere 0.6856482491. Source rule groups 250/440, 672/1216. Destination 230/424, 711/1250. |
| Reverse Brier loss | pass | 5.95329933128497e-08 | 424 | Ordinary 0.2469184749, sphere 0.2469184154. Source rule groups 230/424, 711/1250. Destination 250/440, 672/1216. |
| Reverse log loss | pass | 1.20025857808237e-07 | 424 | Ordinary 0.6869743514, sphere 0.6869742314. Source rule groups 230/424, 711/1250. Destination 250/440, 672/1216. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22720

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [second action having a fixed point] and [the two actions commuting]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -8.34775759517292e-07 | 424 | Ordinary 0.2005686612, sphere 0.2005694959. Source rule groups 137/440, 341/1216. Destination 143/424, 323/1250. |
| Forward log loss | fail | -1.96048201273058e-06 | 424 | Ordinary 0.5906551158, sphere 0.5906570763. Source rule groups 137/440, 341/1216. Destination 143/424, 323/1250. |
| Reverse Brier loss | fail | -1.75338957675297e-06 | 424 | Ordinary 0.2052497911, sphere 0.2052515445. Source rule groups 143/424, 323/1250. Destination 137/440, 341/1216. |
| Reverse log loss | fail | -4.31774355047487e-06 | 424 | Ordinary 0.6007536602, sphere 0.600757978. Source rule groups 143/424, 323/1250. Destination 137/440, 341/1216. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22725

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [second action having a fixed point] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 9.77089931946951e-05 | 143 | Ordinary 0.2395415225, sphere 0.2394438135. Source rule groups 43/149, 879/1507. Destination 33/143, 908/1531. |
| Forward log loss | pass | 0.000200296620234575 | 143 | Ordinary 0.6721176621, sphere 0.6719173655. Source rule groups 43/149, 879/1507. Destination 33/143, 908/1531. |
| Reverse Brier loss | pass | 0.000121994077996984 | 143 | Ordinary 0.2407617959, sphere 0.2406398018. Source rule groups 33/143, 908/1531. Destination 43/149, 879/1507. |
| Reverse log loss | pass | 0.000255412303678093 | 143 | Ordinary 0.6745418539, sphere 0.6742864416. Source rule groups 33/143, 908/1531. Destination 43/149, 879/1507. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22730

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [second action having a fixed point] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.64479227074532e-05 | 143 | Ordinary 0.1965378174, sphere 0.1965942654. Source rule groups 80/149, 398/1507. Destination 76/143, 390/1531. |
| Forward log loss | fail | -0.000115116787071212 | 143 | Ordinary 0.581585981, sphere 0.5817010978. Source rule groups 80/149, 398/1507. Destination 76/143, 390/1531. |
| Reverse Brier loss | fail | -7.96679459184046e-05 | 143 | Ordinary 0.2008107146, sphere 0.2008903825. Source rule groups 76/143, 390/1531. Destination 80/149, 398/1507. |
| Reverse log loss | fail | -0.000165354563267273 | 143 | Ordinary 0.5906793864, sphere 0.590844741. Source rule groups 76/143, 390/1531. Destination 80/149, 398/1507. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22735

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00469307838727548 | 266 | Ordinary 0.218661581, sphere 0.2139685026. Source rule groups 280/280, 642/1376. Destination 266/266, 675/1408. |
| Forward log loss | pass | 0.0157839897069866 | 266 | Ordinary 0.6240385512, sphere 0.6082545615. Source rule groups 280/280, 642/1376. Destination 266/266, 675/1408. |
| Reverse Brier loss | pass | 0.0048642277513804 | 266 | Ordinary 0.2174158585, sphere 0.2125516308. Source rule groups 266/266, 675/1408. Destination 280/280, 642/1376. |
| Reverse log loss | pass | 0.016510596767505 | 266 | Ordinary 0.6209589553, sphere 0.6044483585. Source rule groups 266/266, 675/1408. Destination 280/280, 642/1376. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22740

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [second action having a fixed point] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00205753745413589 | 266 | Ordinary 0.1897346156, sphere 0.1876770781. Source rule groups 0/280, 478/1376. Destination 0/266, 466/1408. |
| Forward log loss | pass | 0.00993286914139668 | 266 | Ordinary 0.559241586, sphere 0.5493087169. Source rule groups 0/280, 478/1376. Destination 0/266, 466/1408. |
| Reverse Brier loss | pass | 0.0020172216835368 | 266 | Ordinary 0.1932059687, sphere 0.1911887471. Source rule groups 0/266, 466/1408. Destination 0/280, 478/1376. |
| Reverse log loss | pass | 0.010074605833557 | 266 | Ordinary 0.5656266787, sphere 0.5555520729. Source rule groups 0/266, 466/1408. Destination 0/280, 478/1376. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22745

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [the two actions commuting] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000361166564429471 | 380 | Ordinary 0.2237017076, sphere 0.223340541. Source rule groups 110/404, 812/1252. Destination 86/380, 855/1294. |
| Forward log loss | pass | 0.000745987377290147 | 380 | Ordinary 0.6400090356, sphere 0.6392630482. Source rule groups 110/404, 812/1252. Destination 86/380, 855/1294. |
| Reverse Brier loss | pass | 0.000429052473785829 | 380 | Ordinary 0.2253571947, sphere 0.2249281422. Source rule groups 86/380, 855/1294. Destination 110/404, 812/1252. |
| Reverse log loss | pass | 0.000900970595537065 | 380 | Ordinary 0.6432572951, sphere 0.6423563245. Source rule groups 86/380, 855/1294. Destination 110/404, 812/1252. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22750

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [the two actions commuting] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000122098894221323 | 380 | Ordinary 0.1828106174, sphere 0.1829327163. Source rule groups 219/404, 259/1252. Destination 221/380, 245/1294. |
| Forward log loss | fail | -0.000187887728316127 | 380 | Ordinary 0.5496317351, sphere 0.5498196228. Source rule groups 219/404, 259/1252. Destination 221/380, 245/1294. |
| Reverse Brier loss | fail | -0.000137103944076206 | 380 | Ordinary 0.1882311047, sphere 0.1883682086. Source rule groups 221/380, 245/1294. Destination 219/404, 259/1252. |
| Reverse log loss | fail | -0.000235278472138778 | 380 | Ordinary 0.5614303368, sphere 0.5616656152. Source rule groups 221/380, 245/1294. Destination 219/404, 259/1252. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22755

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [the two actions commuting] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.0153491013257133 | 717 | Ordinary 0.1300823008, sphere 0.1147331995. Source rule groups 717/717, 205/939. Destination 753/753, 188/921. |
| Forward log loss | pass | 0.0503714914963473 | 717 | Ordinary 0.4341007633, sphere 0.3837292718. Source rule groups 717/717, 205/939. Destination 753/753, 188/921. |
| Reverse Brier loss | pass | 0.0146892042191681 | 717 | Ordinary 0.133014582, sphere 0.1183253778. Source rule groups 753/753, 188/921. Destination 717/717, 205/939. |
| Reverse log loss | pass | 0.0484365833715937 | 717 | Ordinary 0.4401257763, sphere 0.3916891929. Source rule groups 753/753, 188/921. Destination 717/717, 205/939. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22760

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [the two actions commuting] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00581180942653964 | 717 | Ordinary 0.1532546371, sphere 0.1474428277. Source rule groups 0/717, 478/939. Destination 0/753, 466/921. |
| Forward log loss | pass | 0.0294269411920373 | 717 | Ordinary 0.4645107194, sphere 0.4350837782. Source rule groups 0/717, 478/939. Destination 0/753, 466/921. |
| Reverse Brier loss | pass | 0.0050979376178214 | 717 | Ordinary 0.1578844531, sphere 0.1527865155. Source rule groups 0/753, 466/921. Destination 0/717, 478/939. |
| Reverse log loss | pass | 0.0270778280693075 | 717 | Ordinary 0.4738610434, sphere 0.4467832153. Source rule groups 0/753, 466/921. Destination 0/717, 478/939. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22765

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00193892695575765 | 115 | Ordinary 0.2354578834, sphere 0.2335189564. Source rule groups 143/143, 779/1513. Destination 115/115, 826/1559. |
| Forward log loss | pass | 0.00642744405926987 | 115 | Ordinary 0.6613044919, sphere 0.6548770479. Source rule groups 143/143, 779/1513. Destination 115/115, 826/1559. |
| Reverse Brier loss | pass | 0.00233738582104956 | 115 | Ordinary 0.2333139583, sphere 0.2309765724. Source rule groups 115/115, 826/1559. Destination 143/143, 779/1513. |
| Reverse log loss | pass | 0.00777813687696438 | 115 | Ordinary 0.6562404288, sphere 0.6484622919. Source rule groups 115/115, 826/1559. Destination 143/143, 779/1513. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22770

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: at least one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00084878091664814 | 115 | Ordinary 0.196644425, sphere 0.1957956441. Source rule groups 0/143, 478/1513. Destination 0/115, 466/1559. |
| Forward log loss | pass | 0.00400400272068635 | 115 | Ordinary 0.5789154567, sphere 0.574911454. Source rule groups 0/143, 478/1513. Destination 0/115, 466/1559. |
| Reverse Brier loss | pass | 0.000968548961915811 | 115 | Ordinary 0.1998558863, sphere 0.1988873374. Source rule groups 0/115, 466/1559. Destination 0/143, 478/1513. |
| Reverse log loss | pass | 0.00467875815846985 | 115 | Ordinary 0.5846758273, sphere 0.5799970691. Source rule groups 0/115, 466/1559. Destination 0/143, 478/1513. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22775

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [first action merging states] and [second action having a fixed point]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.26725030866493e-08 | 642 | Ordinary 0.2463448105, sphere 0.2463448531. Source rule groups 554/1014, 368/642. Destination 580/1017, 361/657. |
| Forward log loss | fail | -8.76367841629033e-08 | 642 | Ordinary 0.6858222735, sphere 0.6858223612. Source rule groups 554/1014, 368/642. Destination 580/1017, 361/657. |
| Reverse Brier loss | pass | 7.40672020937971e-09 | 642 | Ordinary 0.2469653225, sphere 0.2469653151. Source rule groups 580/1017, 361/657. Destination 554/1014, 368/642. |
| Reverse log loss | pass | 1.44319964867634e-08 | 642 | Ordinary 0.6870696909, sphere 0.6870696765. Source rule groups 580/1017, 361/657. Destination 554/1014, 368/642. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22780

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [first action merging states] and [second action having a fixed point]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 9.24792162404486e-07 | 642 | Ordinary 0.200642864, sphere 0.2006419392. Source rule groups 274/1014, 204/642. Destination 266/1017, 200/657. |
| Forward log loss | pass | 2.30533015366241e-06 | 642 | Ordinary 0.5908277246, sphere 0.5908254193. Source rule groups 274/1014, 204/642. Destination 266/1017, 200/657. |
| Reverse Brier loss | fail | -1.76420294739632e-06 | 642 | Ordinary 0.2050586126, sphere 0.2050603768. Source rule groups 266/1017, 200/657. Destination 274/1014, 204/642. |
| Reverse log loss | fail | -4.27105134004346e-06 | 642 | Ordinary 0.6002688817, sphere 0.6002731528. Source rule groups 266/1017, 200/657. Destination 274/1014, 204/642. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22785

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [first action merging states] and [the two actions commuting]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.67848647480984e-08 | 474 | Ordinary 0.2462341445, sphere 0.2462341612. Source rule groups 269/474, 653/1182. Destination 289/525, 652/1149. |
| Forward log loss | fail | -3.41601965603289e-08 | 474 | Ordinary 0.6855980287, sphere 0.6855980629. Source rule groups 269/474, 653/1182. Destination 289/525, 652/1149. |
| Reverse Brier loss | pass | 8.96917090598137e-09 | 474 | Ordinary 0.2468757595, sphere 0.2468757506. Source rule groups 289/525, 652/1149. Destination 269/474, 653/1182. |
| Reverse log loss | pass | 1.80305563812766e-08 | 474 | Ordinary 0.6868877685, sphere 0.6868877504. Source rule groups 289/525, 652/1149. Destination 269/474, 653/1182. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22790

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [first action merging states] and [the two actions commuting]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.39316743696938e-08 | 474 | Ordinary 0.2010535038, sphere 0.2010535177. Source rule groups 133/474, 345/1182. Destination 155/525, 311/1149. |
| Forward log loss | fail | -3.52218728627562e-08 | 474 | Ordinary 0.5918305956, sphere 0.5918306308. Source rule groups 133/474, 345/1182. Destination 155/525, 311/1149. |
| Reverse Brier loss | fail | -6.14661516962212e-08 | 474 | Ordinary 0.2055269389, sphere 0.2055270003. Source rule groups 155/525, 311/1149. Destination 133/474, 345/1182. |
| Reverse log loss | fail | -1.63623756654907e-07 | 474 | Ordinary 0.601424645, sphere 0.6014248086. Source rule groups 155/525, 311/1149. Destination 133/474, 345/1182. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22795

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [first action merging states] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.80706075689763e-05 | 643 | Ordinary 0.238381732, sphere 0.2383636614. Source rule groups 639/1013, 283/643. Destination 663/1024, 278/650. |
| Forward log loss | pass | 3.74185191878151e-05 | 643 | Ordinary 0.6696994687, sphere 0.6696620502. Source rule groups 639/1013, 283/643. Destination 663/1024, 278/650. |
| Reverse Brier loss | pass | 1.46428532020737e-05 | 643 | Ordinary 0.2397259788, sphere 0.239711336. Source rule groups 663/1024, 278/650. Destination 639/1013, 283/643. |
| Reverse log loss | pass | 3.04535464062949e-05 | 643 | Ordinary 0.6723989589, sphere 0.6723685053. Source rule groups 663/1024, 278/650. Destination 639/1013, 283/643. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22800

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [first action merging states] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward log loss. Failed — Forward Brier loss, Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -7.52072618320776e-07 | 643 | Ordinary 0.195667251, sphere 0.195668003. Source rule groups 233/1013, 245/643. Destination 211/1024, 255/650. |
| Forward log loss | pass | 1.0836129027747e-05 | 643 | Ordinary 0.5788041806, sphere 0.5787933444. Source rule groups 233/1013, 245/643. Destination 211/1024, 255/650. |
| Reverse Brier loss | fail | -3.0023388199657e-05 | 643 | Ordinary 0.2008125814, sphere 0.2008426048. Source rule groups 211/1024, 255/650. Destination 233/1013, 245/643. |
| Reverse log loss | fail | -6.0920686869026e-05 | 643 | Ordinary 0.5899600307, sphere 0.5900209514. Source rule groups 211/1024, 255/650. Destination 233/1013, 245/643. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 22805

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [first action merging states] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00145338510197085 | 776 | Ordinary 0.1937952503, sphere 0.1923418652. Source rule groups 204/776, 718/880. Destination 231/796, 710/878. |
| Forward log loss | pass | 0.00326854607734095 | 776 | Ordinary 0.5771649973, sphere 0.5738964512. Source rule groups 204/776, 718/880. Destination 231/796, 710/878. |
| Reverse Brier loss | pass | 0.00138932543104336 | 776 | Ordinary 0.1922102214, sphere 0.190820896. Source rule groups 231/796, 710/878. Destination 204/776, 718/880. |
| Reverse log loss | pass | 0.00311187231873333 | 776 | Ordinary 0.5739322567, sphere 0.5708203844. Source rule groups 231/796, 710/878. Destination 204/776, 718/880. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22810

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [first action merging states] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000203194937304418 | 776 | Ordinary 0.1857194488, sphere 0.1855162538. Source rule groups 344/776, 134/880. Destination 340/796, 126/878. |
| Forward log loss | pass | 0.000674184206436612 | 776 | Ordinary 0.5540229602, sphere 0.553348776. Source rule groups 344/776, 134/880. Destination 340/796, 126/878. |
| Reverse Brier loss | pass | 9.02153662284133e-05 | 776 | Ordinary 0.1899175565, sphere 0.1898273412. Source rule groups 340/796, 126/878. Destination 344/776, 134/880. |
| Reverse log loss | pass | 0.000401921402157113 | 776 | Ordinary 0.5626145271, sphere 0.5622126057. Source rule groups 340/796, 126/878. Destination 344/776, 134/880. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22815

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [second action having a fixed point] and [the two actions commuting]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.30114392510317e-07 | 702 | Ordinary 0.2466072111, sphere 0.2466073413. Source rule groups 425/732, 497/924. Destination 382/702, 559/972. |
| Forward log loss | fail | -2.70819736414296e-07 | 702 | Ordinary 0.6863539425, sphere 0.6863542133. Source rule groups 425/732, 497/924. Destination 382/702, 559/972. |
| Reverse Brier loss | pass | 1.12059938828235e-08 | 702 | Ordinary 0.2471873995, sphere 0.2471873883. Source rule groups 382/702, 559/972. Destination 425/732, 497/924. |
| Reverse log loss | pass | 1.9561972486315e-08 | 702 | Ordinary 0.6875206979, sphere 0.6875206783. Source rule groups 382/702, 559/972. Destination 425/732, 497/924. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22820

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [second action having a fixed point] and [the two actions commuting]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.94280976353878e-06 | 702 | Ordinary 0.2011998993, sphere 0.2011979565. Source rule groups 183/732, 295/924. Destination 193/702, 273/972. |
| Forward log loss | pass | 4.4142650813539e-06 | 702 | Ordinary 0.592174344, sphere 0.5921699297. Source rule groups 183/732, 295/924. Destination 193/702, 273/972. |
| Reverse Brier loss | fail | -4.95930302379932e-09 | 702 | Ordinary 0.2053351975, sphere 0.2053352025. Source rule groups 193/702, 273/972. Destination 183/732, 295/924. |
| Reverse log loss | fail | -1.17413581079973e-08 | 702 | Ordinary 0.6009470469, sphere 0.6009470586. Source rule groups 193/702, 273/972. Destination 183/732, 295/924. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22825

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 5.35521789010729e-06 | 689 | Ordinary 0.2415239982, sphere 0.241518643. Source rule groups 585/955, 337/701. Destination 626/985, 315/689. |
| Forward log loss | pass | 1.11815470025256e-05 | 689 | Ordinary 0.6760569078, sphere 0.6760457262. Source rule groups 585/955, 337/701. Destination 626/985, 315/689. |
| Reverse Brier loss | pass | 3.06292528101659e-06 | 689 | Ordinary 0.2430001486, sphere 0.2429970857. Source rule groups 626/985, 315/689. Destination 585/955, 337/701. |
| Reverse log loss | pass | 6.4811406237375e-06 | 689 | Ordinary 0.6790313538, sphere 0.6790248727. Source rule groups 626/985, 315/689. Destination 585/955, 337/701. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22830

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [second action having a fixed point] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.36110355342212e-06 | 689 | Ordinary 0.1979229558, sphere 0.1979205947. Source rule groups 233/955, 245/701. Destination 215/985, 251/689. |
| Forward log loss | pass | 9.75495611810206e-06 | 689 | Ordinary 0.5842197831, sphere 0.5842100281. Source rule groups 233/955, 245/701. Destination 215/985, 251/689. |
| Reverse Brier loss | fail | -1.53299305296617e-05 | 689 | Ordinary 0.2029556905, sphere 0.2029710204. Source rule groups 215/985, 251/689. Destination 233/955, 245/701. |
| Reverse log loss | fail | -3.40103901378397e-05 | 689 | Ordinary 0.5951438383, sphere 0.5951778487. Source rule groups 215/985, 251/689. Destination 233/955, 245/701. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22835

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000461451624893222 | 779 | Ordinary 0.2149070146, sphere 0.214445563. Source rule groups 280/802, 642/854. Destination 266/779, 675/895. |
| Forward log loss | pass | 0.00100066199055682 | 779 | Ordinary 0.6214030487, sphere 0.6204023867. Source rule groups 280/802, 642/854. Destination 266/779, 675/895. |
| Reverse Brier loss | pass | 0.000439251829871978 | 779 | Ordinary 0.2159367748, sphere 0.215497523. Source rule groups 266/779, 675/895. Destination 280/802, 642/854. |
| Reverse log loss | pass | 0.00095304461182355 | 779 | Ordinary 0.6234581881, sphere 0.6225051435. Source rule groups 266/779, 675/895. Destination 280/802, 642/854. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22840

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [second action having a fixed point] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 9.16123696585447e-05 | 779 | Ordinary 0.1908247808, sphere 0.1907331684. Source rule groups 324/802, 154/854. Destination 316/779, 150/895. |
| Forward log loss | pass | 0.000292829651259763 | 779 | Ordinary 0.5666699752, sphere 0.5663771456. Source rule groups 324/802, 154/854. Destination 316/779, 150/895. |
| Reverse Brier loss | pass | 1.96151627420704e-05 | 779 | Ordinary 0.1956384999, sphere 0.1956188847. Source rule groups 316/779, 150/895. Destination 324/802, 154/854. |
| Reverse log loss | pass | 0.000115456103997769 | 779 | Ordinary 0.5769511349, sphere 0.5768356788. Source rule groups 316/779, 150/895. Destination 324/802, 154/854. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22845

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [the two actions commuting] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.32790807369598e-05 | 611 | Ordinary 0.2368616667, sphere 0.2368383876. Source rule groups 282/645, 640/1011. Destination 245/611, 696/1063. |
| Forward log loss | pass | 4.81876846013529e-05 | 611 | Ordinary 0.6666242165, sphere 0.6665760288. Source rule groups 282/645, 640/1011. Destination 245/611, 696/1063. |
| Reverse Brier loss | pass | 2.30151658480449e-05 | 611 | Ordinary 0.2387993749, sphere 0.2387763598. Source rule groups 245/611, 696/1063. Destination 282/645, 640/1011. |
| Reverse log loss | pass | 4.75014589520484e-05 | 611 | Ordinary 0.6705257307, sphere 0.6704782292. Source rule groups 245/611, 696/1063. Destination 282/645, 640/1011. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22850

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [the two actions commuting] and [at least one state permitting either reply]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward log loss. Failed — Forward Brier loss, Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.0428259986105e-06 | 611 | Ordinary 0.195128929, sphere 0.1951309718. Source rule groups 250/645, 228/1011. Destination 246/611, 220/1063. |
| Forward log loss | pass | 1.08609798004089e-05 | 611 | Ordinary 0.577514048, sphere 0.5775031871. Source rule groups 250/645, 228/1011. Destination 246/611, 220/1063. |
| Reverse Brier loss | fail | -3.31374104262094e-05 | 611 | Ordinary 0.2001261148, sphere 0.2001592522. Source rule groups 246/611, 220/1063. Destination 250/645, 228/1011. |
| Reverse log loss | fail | -6.47157629872774e-05 | 611 | Ordinary 0.5883228521, sphere 0.5883875678. Source rule groups 246/611, 220/1063. Destination 250/645, 228/1011. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 22855

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00210790245021364 | 769 | Ordinary 0.1823438668, sphere 0.1802359644. Source rule groups 717/856, 205/800. Destination 753/905, 188/769. |
| Forward log loss | pass | 0.00482093739809575 | 769 | Ordinary 0.5530103034, sphere 0.548189366. Source rule groups 717/856, 205/800. Destination 753/905, 188/769. |
| Reverse Brier loss | pass | 0.00206771731925945 | 769 | Ordinary 0.1830826895, sphere 0.1810149722. Source rule groups 753/905, 188/769. Destination 717/856, 205/800. |
| Reverse log loss | pass | 0.00470214317181161 | 769 | Ordinary 0.5545295936, sphere 0.5498274504. Source rule groups 753/905, 188/769. Destination 717/856, 205/800. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22860

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [the two actions commuting] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00136343188047783 | 769 | Ordinary 0.1614086177, sphere 0.1600451859. Source rule groups 63/856, 415/800. Destination 57/905, 409/769. |
| Forward log loss | pass | 0.00519105625661276 | 769 | Ordinary 0.4923316472, sphere 0.4871405909. Source rule groups 63/856, 415/800. Destination 57/905, 409/769. |
| Reverse Brier loss | pass | 0.00106675484258317 | 769 | Ordinary 0.1669821577, sphere 0.1659154028. Source rule groups 57/905, 409/769. Destination 63/856, 415/800. |
| Reverse log loss | pass | 0.00449018366791987 | 769 | Ordinary 0.5041695499, sphere 0.4996793662. Source rule groups 57/905, 409/769. Destination 63/856, 415/800. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22865

Questions across all future actions. Outcome: one code serving all three states over every future action word. Rule: exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000438442563523378 | 474 | Ordinary 0.2179617043, sphere 0.2175232618. Source rule groups 143/513, 779/1143. Destination 115/474, 826/1200. |
| Forward log loss | pass | 0.000908437332689194 | 474 | Ordinary 0.6282453336, sphere 0.6273368962. Source rule groups 143/513, 779/1143. Destination 115/474, 826/1200. |
| Reverse Brier loss | pass | 0.000504827183768791 | 474 | Ordinary 0.2190381178, sphere 0.2185332906. Source rule groups 115/474, 826/1200. Destination 143/513, 779/1143. |
| Reverse log loss | pass | 0.00105613318913889 | 474 | Ordinary 0.6303379718, sphere 0.6292818386. Source rule groups 115/474, 826/1200. Destination 143/513, 779/1143. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? one code serving all three states over every future action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22870

Questions across all future actions. Outcome: a pair agreeing now but incompatible after some action word. Rule: exactly one of [at least one state permitting either reply] and [two states already forcing opposite replies]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.59281849760529e-05 | 474 | Ordinary 0.1926707991, sphere 0.1927067273. Source rule groups 227/513, 251/1143. Destination 213/474, 253/1200. |
| Forward log loss | fail | -5.44777349995584e-05 | 474 | Ordinary 0.571913598, sphere 0.5719680757. Source rule groups 227/513, 251/1143. Destination 213/474, 253/1200. |
| Reverse Brier loss | fail | -8.16923641339951e-05 | 474 | Ordinary 0.1970541564, sphere 0.1971358488. Source rule groups 213/474, 253/1200. Destination 227/513, 251/1143. |
| Reverse log loss | fail | -0.000161933824190497 | 474 | Ordinary 0.5812336396, sphere 0.5813955735. Source rule groups 213/474, 253/1200. Destination 227/513, 251/1143. |

**Who** supplied the observations? Questions across all future actions. **What** was tested? a pair agreeing now but incompatible after some action word. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate all labeled deterministic action tables and nonempty binary answer intervals. Retain one representative under state renaming, keeping action names fixed. Split by whole representative. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).
