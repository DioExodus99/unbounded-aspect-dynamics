# Conflicting circular answers · Spherical versus ordinary pooling

Every heading opens one four-test series. Score means ordinary loss minus spherical loss.

## Phase 22275

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [four or more marked directions] and [a neighboring pair 30° apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000851678342238503 | 13 | Ordinary 0.04903605668, sphere 0.04988773502. Source rule groups 4/13, 1/149. Destination 7/27, 4/162. |
| Forward log loss | fail | -0.00337456789426713 | 13 | Ordinary 0.1840882323, sphere 0.1874628002. Source rule groups 4/13, 1/149. Destination 7/27, 4/162. |
| Reverse Brier loss | fail | -0.000266165539214904 | 13 | Ordinary 0.02616135529, sphere 0.02642752083. Source rule groups 7/27, 4/162. Destination 4/13, 1/149. |
| Reverse log loss | fail | -0.000159967731882399 | 13 | Ordinary 0.1150190852, sphere 0.115179053. Source rule groups 7/27, 4/162. Destination 4/13, 1/149. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22280

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [four or more marked directions] and [a neighboring pair 30° apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000243705455448606 | 13 | Ordinary 0.1500769851, sphere 0.1503206906. Source rule groups 5/13, 29/149. Destination 14/27, 23/162. |
| Forward log loss | fail | -0.000576174139607422 | 13 | Ordinary 0.474681299, sphere 0.4752574731. Source rule groups 5/13, 29/149. Destination 14/27, 23/162. |
| Reverse Brier loss | fail | -8.13696097469729e-05 | 13 | Ordinary 0.1637465292, sphere 0.1638278988. Source rule groups 14/27, 23/162. Destination 5/13, 29/149. |
| Reverse log loss | fail | -0.000228042691587826 | 13 | Ordinary 0.5086953733, sphere 0.508923416. Source rule groups 14/27, 23/162. Destination 5/13, 29/149. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22285

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [four or more marked directions] and [an antipodal pair]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000895210321169987 | 29 | Ordinary 0.04827653984, sphere 0.04917175017. Source rule groups 5/29, 0/133. Destination 11/39, 0/150. |
| Forward log loss | fail | -0.00245863909490238 | 29 | Ordinary 0.1612772195, sphere 0.1637358586. Source rule groups 5/29, 0/133. Destination 11/39, 0/150. |
| Reverse Brier loss | pass | 0.000349927648214784 | 29 | Ordinary 0.02637967165, sphere 0.02602974401. Source rule groups 11/39, 0/150. Destination 5/29, 0/133. |
| Reverse log loss | pass | 0.00716202904331124 | 29 | Ordinary 0.1089245854, sphere 0.1017625563. Source rule groups 11/39, 0/150. Destination 5/29, 0/133. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22290

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [four or more marked directions] and [an antipodal pair]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000410698080231975 | 29 | Ordinary 0.1372826041, sphere 0.1376933022. Source rule groups 15/29, 19/133. Destination 21/39, 16/150. |
| Forward log loss | fail | -0.000719710165417775 | 29 | Ordinary 0.4406808078, sphere 0.4414005179. Source rule groups 15/29, 19/133. Destination 21/39, 16/150. |
| Reverse Brier loss | fail | -0.000469760759298582 | 29 | Ordinary 0.1493362757, sphere 0.1498060364. Source rule groups 21/39, 16/150. Destination 15/29, 19/133. |
| Reverse log loss | fail | -0.000947709824072385 | 29 | Ordinary 0.4693357559, sphere 0.4702834657. Source rule groups 21/39, 16/150. Destination 15/29, 19/133. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22295

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [four or more marked directions] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward log loss, Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.99890297105221e-06 | 65 | Ordinary 0.05431583784, sphere 0.05432183674. Source rule groups 5/97, 0/65. Destination 11/109, 0/80. |
| Forward log loss | pass | 0.000474657607417162 | 65 | Ordinary 0.2132484785, sphere 0.2127738209. Source rule groups 5/97, 0/65. Destination 11/109, 0/80. |
| Reverse Brier loss | pass | 0.00021328218991961 | 65 | Ordinary 0.03029453393, sphere 0.03008125174. Source rule groups 11/109, 0/80. Destination 5/97, 0/65. |
| Reverse log loss | pass | 0.00314947803880386 | 65 | Ordinary 0.1395206813, sphere 0.1363712033. Source rule groups 11/109, 0/80. Destination 5/97, 0/65. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 13 and UAD sphere coordinates (0.197530864197531, 0.790123456790123, -0.580246913580247).

## Phase 22300

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [four or more marked directions] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000329121211259664 | 65 | Ordinary 0.1455334249, sphere 0.1452043037. Source rule groups 27/97, 7/65. Destination 37/109, 0/80. |
| Forward log loss | pass | 0.00130623683165371 | 65 | Ordinary 0.457212404, sphere 0.4559061671. Source rule groups 27/97, 7/65. Destination 37/109, 0/80. |
| Reverse Brier loss | fail | -0.000569463470892428 | 65 | Ordinary 0.1588962983, sphere 0.1594657617. Source rule groups 37/109, 0/80. Destination 27/97, 7/65. |
| Reverse log loss | fail | -0.00362507139826496 | 65 | Ordinary 0.4913940932, sphere 0.4950191646. Source rule groups 37/109, 0/80. Destination 27/97, 7/65. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22305

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [four or more marked directions] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse log loss. Failed — Forward Brier loss, Forward log loss, Reverse Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000858590749677882 | 16 | Ordinary 0.04969703964, sphere 0.05055563039. Source rule groups 4/16, 1/146. Destination 7/26, 4/163. |
| Forward log loss | fail | -0.00383159107292005 | 16 | Ordinary 0.1861962328, sphere 0.1900278238. Source rule groups 4/16, 1/146. Destination 7/26, 4/163. |
| Reverse Brier loss | fail | -0.000183056725872682 | 16 | Ordinary 0.02653734761, sphere 0.02672040434. Source rule groups 7/26, 4/163. Destination 4/16, 1/146. |
| Reverse log loss | pass | 0.000169593201516174 | 16 | Ordinary 0.1171449379, sphere 0.1169753447. Source rule groups 7/26, 4/163. Destination 4/16, 1/146. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 1 and UAD sphere coordinates (0, 0.246153846153846, -0.969230769230769).

## Phase 22310

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [four or more marked directions] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.00015770170018814 | 16 | Ordinary 0.1518039081, sphere 0.1519616098. Source rule groups 5/16, 29/146. Destination 15/26, 22/163. |
| Forward log loss | fail | -0.0004015784820946 | 16 | Ordinary 0.4788038474, sphere 0.4792054258. Source rule groups 5/16, 29/146. Destination 15/26, 22/163. |
| Reverse Brier loss | pass | 6.90043817533903e-05 | 16 | Ordinary 0.1660894121, sphere 0.1660204078. Source rule groups 15/26, 22/163. Destination 5/16, 29/146. |
| Reverse log loss | pass | 5.34777625118554e-05 | 16 | Ordinary 0.5147887705, sphere 0.5147352928. Source rule groups 15/26, 22/163. Destination 5/16, 29/146. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22315

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [a neighboring pair 30° apart] and [an antipodal pair]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.00069559957608991 | 34 | Ordinary 0.04934446465, sphere 0.05004006423. Source rule groups 5/34, 0/128. Destination 11/41, 0/148. |
| Forward log loss | fail | -0.00193697176079707 | 34 | Ordinary 0.1675189737, sphere 0.1694559455. Source rule groups 5/34, 0/128. Destination 11/41, 0/148. |
| Reverse Brier loss | pass | 0.000457835679561817 | 34 | Ordinary 0.02721632012, sphere 0.02675848444. Source rule groups 11/41, 0/148. Destination 5/34, 0/128. |
| Reverse log loss | pass | 0.00731533758707792 | 34 | Ordinary 0.1136032395, sphere 0.1062879019. Source rule groups 11/41, 0/148. Destination 5/34, 0/128. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22320

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [a neighboring pair 30° apart] and [an antipodal pair]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000286125172922397 | 34 | Ordinary 0.1415320178, sphere 0.1418181429. Source rule groups 16/34, 18/128. Destination 20/41, 17/148. |
| Forward log loss | fail | -0.000487354071308677 | 34 | Ordinary 0.4510602691, sphere 0.4515476232. Source rule groups 16/34, 18/128. Destination 20/41, 17/148. |
| Reverse Brier loss | fail | -0.000392680967504805 | 34 | Ordinary 0.1514271803, sphere 0.1518198613. Source rule groups 20/41, 17/148. Destination 16/34, 18/128. |
| Reverse log loss | fail | -0.000795177757686949 | 34 | Ordinary 0.4741190513, sphere 0.4749142291. Source rule groups 20/41, 17/148. Destination 16/34, 18/128. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22325

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [a neighboring pair 30° apart] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward log loss, Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.96994097511083e-06 | 64 | Ordinary 0.05435176212, sphere 0.05435673206. Source rule groups 5/98, 0/64. Destination 11/111, 0/78. |
| Forward log loss | pass | 0.00046138455872527 | 64 | Ordinary 0.2137499291, sphere 0.2132885445. Source rule groups 5/98, 0/64. Destination 11/111, 0/78. |
| Reverse Brier loss | pass | 0.000205803585038036 | 64 | Ordinary 0.03029671545, sphere 0.03009091186. Source rule groups 11/111, 0/78. Destination 5/98, 0/64. |
| Reverse log loss | pass | 0.00305191233087213 | 64 | Ordinary 0.1396422574, sphere 0.136590345. Source rule groups 11/111, 0/78. Destination 5/98, 0/64. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 13 and UAD sphere coordinates (0.197530864197531, 0.790123456790123, -0.580246913580247).

## Phase 22330

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [a neighboring pair 30° apart] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00044236389318586 | 64 | Ordinary 0.1446340476, sphere 0.1441916838. Source rule groups 28/98, 6/64. Destination 37/111, 0/78. |
| Forward log loss | pass | 0.00181354007648327 | 64 | Ordinary 0.4539999581, sphere 0.452186418. Source rule groups 28/98, 6/64. Destination 37/111, 0/78. |
| Reverse Brier loss | fail | -0.000249965079344661 | 64 | Ordinary 0.1572803695, sphere 0.1575303346. Source rule groups 37/111, 0/78. Destination 28/98, 6/64. |
| Reverse log loss | fail | -0.00144336696432795 | 64 | Ordinary 0.485563731, sphere 0.4870070979. Source rule groups 37/111, 0/78. Destination 28/98, 6/64. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22335

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000222110959281117 | 17 | Ordinary 0.05368504562, sphere 0.05390715658. Source rule groups 2/17, 3/145. Destination 5/30, 6/159. |
| Forward log loss | fail | -0.00150815005111027 | 17 | Ordinary 0.2130050039, sphere 0.2145131539. Source rule groups 2/17, 3/145. Destination 5/30, 6/159. |
| Reverse Brier loss | pass | 2.20030307956885e-05 | 17 | Ordinary 0.0298282525, sphere 0.02980624947. Source rule groups 5/30, 6/159. Destination 2/17, 3/145. |
| Reverse log loss | pass | 0.000245791041800864 | 17 | Ordinary 0.1387672637, sphere 0.1385214727. Source rule groups 5/30, 6/159. Destination 2/17, 3/145. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22340

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss. Failed — Forward Brier loss, Forward log loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000134883069165453 | 17 | Ordinary 0.1520792245, sphere 0.1522141076. Source rule groups 5/17, 29/145. Destination 17/30, 20/159. |
| Forward log loss | fail | -0.000351157586526485 | 17 | Ordinary 0.4794152302, sphere 0.4797663878. Source rule groups 5/17, 29/145. Destination 17/30, 20/159. |
| Reverse Brier loss | pass | 6.37532047629008e-05 | 17 | Ordinary 0.1670296212, sphere 0.166965868. Source rule groups 17/30, 20/159. Destination 5/17, 29/145. |
| Reverse log loss | fail | -2.30896391083535e-05 | 17 | Ordinary 0.5175085576, sphere 0.5175316472. Source rule groups 17/30, 20/159. Destination 5/17, 29/145. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 22345

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [an antipodal pair] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.18666421192482e-06 | 56 | Ordinary 0.05448207867, sphere 0.054477892. Source rule groups 5/106, 0/56. Destination 11/109, 0/80. |
| Forward log loss | pass | 0.000489760239505616 | 56 | Ordinary 0.2153677226, sphere 0.2148779624. Source rule groups 5/106, 0/56. Destination 11/109, 0/80. |
| Reverse Brier loss | pass | 0.000202987691368322 | 56 | Ordinary 0.03061119938, sphere 0.03040821168. Source rule groups 11/109, 0/80. Destination 5/106, 0/56. |
| Reverse log loss | pass | 0.00284137705867149 | 56 | Ordinary 0.1424219844, sphere 0.1395806074. Source rule groups 11/109, 0/80. Destination 5/106, 0/56. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22350

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [an antipodal pair] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000711834206454848 | 56 | Ordinary 0.1430367818, sphere 0.1423249476. Source rule groups 30/106, 4/56. Destination 37/109, 0/80. |
| Forward log loss | pass | 0.00305989471932305 | 56 | Ordinary 0.4479008353, sphere 0.4448409406. Source rule groups 30/106, 4/56. Destination 37/109, 0/80. |
| Reverse Brier loss | pass | 0.000255399794341526 | 56 | Ordinary 0.1561462793, sphere 0.1558908795. Source rule groups 37/109, 0/80. Destination 30/106, 4/56. |
| Reverse log loss | pass | 0.00176161595591756 | 56 | Ordinary 0.4810218368, sphere 0.4792602209. Source rule groups 37/109, 0/80. Destination 30/106, 4/56. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22355

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: both [an antipodal pair] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000570788575900059 | 37 | Ordinary 0.05002063028, sphere 0.05059141886. Source rule groups 5/37, 0/125. Destination 11/46, 0/143. |
| Forward log loss | fail | -0.00151823962760506 | 37 | Ordinary 0.1723514607, sphere 0.1738697003. Source rule groups 5/37, 0/125. Destination 11/46, 0/143. |
| Reverse Brier loss | pass | 0.000430500992245977 | 37 | Ordinary 0.02755314138, sphere 0.02712264039. Source rule groups 11/46, 0/143. Destination 5/37, 0/125. |
| Reverse log loss | pass | 0.0070370575330277 | 37 | Ordinary 0.1158249159, sphere 0.1087878584. Source rule groups 11/46, 0/143. Destination 5/37, 0/125. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22360

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: both [an antipodal pair] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000364567365072038 | 37 | Ordinary 0.1387846106, sphere 0.139149178. Source rule groups 16/37, 18/125. Destination 24/46, 13/143. |
| Forward log loss | fail | -0.0006666188422218 | 37 | Ordinary 0.4430304452, sphere 0.4436970641. Source rule groups 16/37, 18/125. Destination 24/46, 13/143. |
| Reverse Brier loss | fail | -0.000317214420192558 | 37 | Ordinary 0.1523898286, sphere 0.152707043. Source rule groups 24/46, 13/143. Destination 16/37, 18/125. |
| Reverse log loss | fail | -0.000698060958385316 | 37 | Ordinary 0.4768360208, sphere 0.4775340818. Source rule groups 24/46, 13/143. Destination 16/37, 18/125. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22365

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [four or more marked directions] and [a neighboring pair 30° apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000337281981478962 | 5 | Ordinary 0.05237318643, sphere 0.05271046842. Source rule groups 2/5, 3/157. Destination 3/11, 8/178. |
| Forward log loss | fail | -0.00119392028367521 | 5 | Ordinary 0.2113845522, sphere 0.2125784725. Source rule groups 2/5, 3/157. Destination 3/11, 8/178. |
| Reverse Brier loss | fail | -0.000239383298892431 | 5 | Ordinary 0.02829965162, sphere 0.02853903491. Source rule groups 3/11, 8/178. Destination 2/5, 3/157. |
| Reverse log loss | fail | -0.000782149246316033 | 5 | Ordinary 0.1318548465, sphere 0.1326369958. Source rule groups 3/11, 8/178. Destination 2/5, 3/157. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22370

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [four or more marked directions] and [a neighboring pair 30° apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000322659629225036 | 5 | Ordinary 0.1480225857, sphere 0.1483452454. Source rule groups 3/5, 31/157. Destination 8/11, 29/178. |
| Forward log loss | fail | -0.000673492295379774 | 5 | Ordinary 0.4712401006, sphere 0.4719135929. Source rule groups 3/5, 31/157. Destination 8/11, 29/178. |
| Reverse Brier loss | fail | -8.20615165225413e-05 | 5 | Ordinary 0.1619092341, sphere 0.1619912956. Source rule groups 8/11, 29/178. Destination 3/5, 31/157. |
| Reverse log loss | fail | -0.000178227890429317 | 5 | Ordinary 0.5044859211, sphere 0.504664149. Source rule groups 8/11, 29/178. Destination 3/5, 31/157. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22375

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [four or more marked directions] and [an antipodal pair]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.00200577740666186 | 7 | Ordinary 0.04175121178, sphere 0.04375698919. Source rule groups 4/7, 1/155. Destination 7/13, 4/176. |
| Forward log loss | fail | -0.00524548352100618 | 7 | Ordinary 0.1570962966, sphere 0.1623417801. Source rule groups 4/7, 1/155. Destination 7/13, 4/176. |
| Reverse Brier loss | fail | -0.000845937762447999 | 7 | Ordinary 0.02121901043, sphere 0.02206494819. Source rule groups 7/13, 4/176. Destination 4/7, 1/155. |
| Reverse log loss | fail | -0.000895362534426181 | 7 | Ordinary 0.09762172862, sphere 0.09851709115. Source rule groups 7/13, 4/176. Destination 4/7, 1/155. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22380

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [four or more marked directions] and [an antipodal pair]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000102243700866422 | 7 | Ordinary 0.1543903299, sphere 0.1544925736. Source rule groups 3/7, 31/155. Destination 6/13, 31/176. |
| Forward log loss | fail | -0.000233303403239626 | 7 | Ordinary 0.4864954555, sphere 0.4867287589. Source rule groups 3/7, 31/155. Destination 6/13, 31/176. |
| Reverse Brier loss | fail | -6.65715488847307e-05 | 7 | Ordinary 0.1642267801, sphere 0.1642933517. Source rule groups 6/13, 31/176. Destination 3/7, 31/155. |
| Reverse log loss | fail | -0.000153533685617324 | 7 | Ordinary 0.5096528884, sphere 0.5098064221. Source rule groups 6/13, 31/176. Destination 3/7, 31/155. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22385

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [four or more marked directions] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.00122887988710099 | 7 | Ordinary 0.04409000164, sphere 0.04531888152. Source rule groups 4/7, 1/155. Destination 7/18, 4/171. |
| Forward log loss | fail | -0.00332165674031731 | 7 | Ordinary 0.1658814076, sphere 0.1692030643. Source rule groups 4/7, 1/155. Destination 7/18, 4/171. |
| Reverse Brier loss | fail | -0.000728864421069366 | 7 | Ordinary 0.02312455252, sphere 0.02385341694. Source rule groups 7/18, 4/171. Destination 4/7, 1/155. |
| Reverse log loss | fail | -0.00108023600004825 | 7 | Ordinary 0.1028247434, sphere 0.1039049794. Source rule groups 7/18, 4/171. Destination 4/7, 1/155. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22390

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [four or more marked directions] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000294560481027661 | 7 | Ordinary 0.1498139303, sphere 0.1501084908. Source rule groups 3/7, 31/155. Destination 11/18, 26/171. |
| Forward log loss | fail | -0.000673177593889185 | 7 | Ordinary 0.4745688964, sphere 0.475242074. Source rule groups 3/7, 31/155. Destination 11/18, 26/171. |
| Reverse Brier loss | fail | -5.24385508743896e-05 | 7 | Ordinary 0.1642646171, sphere 0.1643170557. Source rule groups 11/18, 26/171. Destination 3/7, 31/155. |
| Reverse log loss | fail | -0.000143433771270685 | 7 | Ordinary 0.510236265, sphere 0.5103796988. Source rule groups 11/18, 26/171. Destination 3/7, 31/155. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22395

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000771215067055311 | 5 | Ordinary 0.05028580671, sphere 0.05105702178. Source rule groups 2/5, 3/157. Destination 4/11, 7/178. |
| Forward log loss | fail | -0.0024829027496592 | 5 | Ordinary 0.1991437798, sphere 0.2016266826. Source rule groups 2/5, 3/157. Destination 4/11, 7/178. |
| Reverse Brier loss | fail | -0.000282836319622951 | 5 | Ordinary 0.02759597046, sphere 0.02787880678. Source rule groups 4/11, 7/178. Destination 2/5, 3/157. |
| Reverse log loss | fail | -0.000688310076798565 | 5 | Ordinary 0.128374613, sphere 0.1290629231. Source rule groups 4/11, 7/178. Destination 2/5, 3/157. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22400

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [four or more marked directions] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000234444402400114 | 5 | Ordinary 0.1500541532, sphere 0.1502885976. Source rule groups 3/5, 31/157. Destination 7/11, 30/178. |
| Forward log loss | fail | -0.000488988672271429 | 5 | Ordinary 0.4761939673, sphere 0.476682956. Source rule groups 3/5, 31/157. Destination 7/11, 30/178. |
| Reverse Brier loss | fail | -0.000123322886367544 | 5 | Ordinary 0.1622602423, sphere 0.1623835652. Source rule groups 7/11, 30/178. Destination 3/5, 31/157. |
| Reverse log loss | fail | -0.000262061571160155 | 5 | Ordinary 0.505095598, sphere 0.5053576596. Source rule groups 7/11, 30/178. Destination 3/5, 31/157. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22405

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 4 | Source rule groups 2/4, 3/158. Destination 3/13, 8/176. |
| Forward log loss | insufficient | — | 4 | Source rule groups 2/4, 3/158. Destination 3/13, 8/176. |
| Reverse Brier loss | insufficient | — | 4 | Source rule groups 3/13, 8/176. Destination 2/4, 3/158. |
| Reverse log loss | insufficient | — | 4 | Source rule groups 3/13, 8/176. Destination 2/4, 3/158. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 22410

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [a neighboring pair 30° apart] and [an antipodal pair]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 4 | Source rule groups 2/4, 32/158. Destination 7/13, 30/176. |
| Forward log loss | insufficient | — | 4 | Source rule groups 2/4, 32/158. Destination 7/13, 30/176. |
| Reverse Brier loss | insufficient | — | 4 | Source rule groups 7/13, 30/176. Destination 2/4, 32/158. |
| Reverse log loss | insufficient | — | 4 | Source rule groups 7/13, 30/176. Destination 2/4, 32/158. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 22415

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000120948754762193 | 8 | Ordinary 0.05390038219, sphere 0.05402133095. Source rule groups 2/8, 3/154. Destination 3/18, 8/171. |
| Forward log loss | fail | -0.0006311962954757 | 8 | Ordinary 0.218691483, sphere 0.2193226793. Source rule groups 2/8, 3/154. Destination 3/18, 8/171. |
| Reverse Brier loss | fail | -8.56982932450345e-05 | 8 | Ordinary 0.02941893451, sphere 0.02950463281. Source rule groups 3/18, 8/171. Destination 2/8, 3/154. |
| Reverse log loss | fail | -0.000366453314208953 | 8 | Ordinary 0.1371919731, sphere 0.1375584264. Source rule groups 3/18, 8/171. Destination 2/8, 3/154. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22420

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [a neighboring pair 30° apart] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.29894564312572e-05 | 8 | Ordinary 0.1551776432, sphere 0.1552306326. Source rule groups 2/8, 32/154. Destination 11/18, 26/171. |
| Forward log loss | fail | -0.000143469806369312 | 8 | Ordinary 0.4880709945, sphere 0.4882144643. Source rule groups 2/8, 32/154. Destination 11/18, 26/171. |
| Reverse Brier loss | pass | 0.000111238745415465 | 8 | Ordinary 0.1678533242, sphere 0.1677420855. Source rule groups 11/18, 26/171. Destination 2/8, 32/154. |
| Reverse log loss | pass | 0.00018818069772808 | 8 | Ordinary 0.519282044, sphere 0.5190938633. Source rule groups 11/18, 26/171. Destination 2/8, 32/154. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22425

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000157497762625289 | 6 | Ordinary 0.05396291038, sphere 0.05412040814. Source rule groups 2/6, 3/156. Destination 2/9, 9/180. |
| Forward log loss | fail | -0.000726136736923427 | 6 | Ordinary 0.2212746922, sphere 0.2220008289. Source rule groups 2/6, 3/156. Destination 2/9, 9/180. |
| Reverse Brier loss | fail | -0.000179449838250134 | 6 | Ordinary 0.02890525284, sphere 0.02908470268. Source rule groups 2/9, 9/180. Destination 2/6, 3/156. |
| Reverse log loss | fail | -0.000683996390372421 | 6 | Ordinary 0.1353069617, sphere 0.1359909581. Source rule groups 2/9, 9/180. Destination 2/6, 3/156. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22430

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000135735151410382 | 6 | Ordinary 0.1536360612, sphere 0.1537717963. Source rule groups 3/6, 31/156. Destination 5/9, 32/180. |
| Forward log loss | fail | -0.000296173032440561 | 6 | Ordinary 0.4847927118, sphere 0.4850888848. Source rule groups 3/6, 31/156. Destination 5/9, 32/180. |
| Reverse Brier loss | fail | -9.32365358675691e-05 | 6 | Ordinary 0.1632832256, sphere 0.1633764622. Source rule groups 5/9, 32/180. Destination 3/6, 31/156. |
| Reverse log loss | fail | -0.000202043965991772 | 6 | Ordinary 0.5073725635, sphere 0.5075746075. Source rule groups 5/9, 32/180. Destination 3/6, 31/156. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22435

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [an antipodal pair] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse log loss. Failed — Forward Brier loss, Forward log loss, Reverse Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.00156394261114902 | 18 | Ordinary 0.04437144757, sphere 0.04593539018. Source rule groups 5/18, 0/144. Destination 11/34, 0/155. |
| Forward log loss | fail | -0.00342486926347052 | 18 | Ordinary 0.142920654, sphere 0.1463455233. Source rule groups 5/18, 0/144. Destination 11/34, 0/155. |
| Reverse Brier loss | fail | -1.29534615196415e-05 | 18 | Ordinary 0.02396308095, sphere 0.02397603442. Source rule groups 11/34, 0/155. Destination 5/18, 0/144. |
| Reverse log loss | pass | 0.00653162345800255 | 18 | Ordinary 0.09667475865, sphere 0.09014313519. Source rule groups 11/34, 0/155. Destination 5/18, 0/144. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 1 and UAD sphere coordinates (0, 0.246153846153846, -0.969230769230769).

## Phase 22440

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [an antipodal pair] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000227531786599622 | 18 | Ordinary 0.1447477234, sphere 0.1449752552. Source rule groups 10/18, 24/144. Destination 16/34, 21/155. |
| Forward log loss | fail | -0.000437701964746684 | 18 | Ordinary 0.4613090363, sphere 0.4617467382. Source rule groups 10/18, 24/144. Destination 16/34, 21/155. |
| Reverse Brier loss | fail | -0.000376824563078526 | 18 | Ordinary 0.1563268914, sphere 0.156703716. Source rule groups 16/34, 21/155. Destination 10/18, 24/144. |
| Reverse log loss | fail | -0.000850406990280661 | 18 | Ordinary 0.4882221666, sphere 0.4890725736. Source rule groups 16/34, 21/155. Destination 10/18, 24/144. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22445

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 4 | Source rule groups 2/4, 3/158. Destination 4/7, 7/182. |
| Forward log loss | insufficient | — | 4 | Source rule groups 2/4, 3/158. Destination 4/7, 7/182. |
| Reverse Brier loss | insufficient | — | 4 | Source rule groups 4/7, 7/182. Destination 2/4, 3/158. |
| Reverse log loss | insufficient | — | 4 | Source rule groups 4/7, 7/182. Destination 2/4, 3/158. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 22450

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [an antipodal pair] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 4 | Source rule groups 2/4, 32/158. Destination 3/7, 34/182. |
| Forward log loss | insufficient | — | 4 | Source rule groups 2/4, 32/158. Destination 3/7, 34/182. |
| Reverse Brier loss | insufficient | — | 4 | Source rule groups 3/7, 34/182. Destination 2/4, 32/158. |
| Reverse log loss | insufficient | — | 4 | Source rule groups 3/7, 34/182. Destination 2/4, 32/158. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 22455

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.00036746434782766 | 11 | Ordinary 0.05302616237, sphere 0.05339362672. Source rule groups 2/11, 3/151. Destination 4/17, 7/172. |
| Forward log loss | fail | -0.00191508434288035 | 11 | Ordinary 0.2106263343, sphere 0.2125414187. Source rule groups 2/11, 3/151. Destination 4/17, 7/172. |
| Reverse Brier loss | fail | -4.07540970739119e-05 | 11 | Ordinary 0.02925825653, sphere 0.02929901062. Source rule groups 4/17, 7/172. Destination 2/11, 3/151. |
| Reverse log loss | fail | -3.66279766386979e-05 | 11 | Ordinary 0.1358687155, sphere 0.1359053435. Source rule groups 4/17, 7/172. Destination 2/11, 3/151. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22460

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: at least one of [an equally spaced triple] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -7.76933674062619e-08 | 11 | Ordinary 0.1579451989, sphere 0.1579452766. Source rule groups 2/11, 32/151. Destination 11/17, 26/172. |
| Forward log loss | fail | -2.37353739274138e-07 | 11 | Ordinary 0.4959997916, sphere 0.496000029. Source rule groups 2/11, 32/151. Destination 11/17, 26/172. |
| Reverse Brier loss | pass | 0.00026887234605022 | 11 | Ordinary 0.1708146053, sphere 0.1705457329. Source rule groups 11/17, 26/172. Destination 2/11, 32/151. |
| Reverse log loss | pass | 0.000501295246481237 | 11 | Ordinary 0.5263841429, sphere 0.5258828477. Source rule groups 11/17, 26/172. Destination 2/11, 32/151. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22465

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000458816349883297 | 8 | Ordinary 0.05230179287, sphere 0.05276060921. Source rule groups 3/154, 2/8. Destination 7/173, 4/16. |
| Forward log loss | fail | -0.00196686426159623 | 8 | Ordinary 0.2074077791, sphere 0.2093746434. Source rule groups 3/154, 2/8. Destination 7/173, 4/16. |
| Reverse Brier loss | fail | -0.000118197161934775 | 8 | Ordinary 0.02878799201, sphere 0.02890618917. Source rule groups 7/173, 4/16. Destination 3/154, 2/8. |
| Reverse log loss | fail | -0.000315334411531781 | 8 | Ordinary 0.1334063565, sphere 0.1337216909. Source rule groups 7/173, 4/16. Destination 3/154, 2/8. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22470

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [four or more marked directions] and [a neighboring pair 30° apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.67594693343265e-05 | 8 | Ordinary 0.1568151563, sphere 0.1568319157. Source rule groups 32/154, 2/8. Destination 31/173, 6/16. |
| Forward log loss | fail | -4.53704347446737e-05 | 8 | Ordinary 0.4927345431, sphere 0.4927799135. Source rule groups 32/154, 2/8. Destination 31/173, 6/16. |
| Reverse Brier loss | pass | 1.45029254430551e-05 | 8 | Ordinary 0.1661517607, sphere 0.1661372578. Source rule groups 31/173, 6/16. Destination 32/154, 2/8. |
| Reverse log loss | pass | 3.34289810383082e-05 | 8 | Ordinary 0.5147925843, sphere 0.5147591554. Source rule groups 31/173, 6/16. Destination 32/154, 2/8. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22475

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [four or more marked directions] and [an antipodal pair]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.53314901349877e-05 | 22 | Ordinary 0.054941181, sphere 0.05497651249. Source rule groups 4/140, 1/22. Destination 7/163, 4/26. |
| Forward log loss | fail | -0.00038062003397929 | 22 | Ordinary 0.2236167412, sphere 0.2239973613. Source rule groups 4/140, 1/22. Destination 7/163, 4/26. |
| Reverse Brier loss | pass | 0.000112829223938009 | 22 | Ordinary 0.03102989734, sphere 0.03091706811. Source rule groups 7/163, 4/26. Destination 4/140, 1/22. |
| Reverse log loss | pass | 0.00062333478606863 | 22 | Ordinary 0.1473582987, sphere 0.1467349639. Source rule groups 7/163, 4/26. Destination 4/140, 1/22. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22480

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [four or more marked directions] and [an antipodal pair]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000382793535428277 | 22 | Ordinary 0.1419483545, sphere 0.142331148. Source rule groups 22/140, 12/22. Destination 22/163, 15/26. |
| Forward log loss | fail | -0.00074551406888812 | 22 | Ordinary 0.4541038166, sphere 0.4548493307. Source rule groups 22/140, 12/22. Destination 22/163, 15/26. |
| Reverse Brier loss | fail | -0.000418377306821954 | 22 | Ordinary 0.1516859151, sphere 0.1521042924. Source rule groups 22/163, 15/26. Destination 22/140, 12/22. |
| Reverse log loss | fail | -0.00086045888366032 | 22 | Ordinary 0.4768116492, sphere 0.4776721081. Source rule groups 22/163, 15/26. Destination 22/140, 12/22. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22485

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [four or more marked directions] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.872025533707e-05 | 72 | Ordinary 0.05508834479, sphere 0.05512706504. Source rule groups 4/72, 1/90. Destination 7/98, 4/91. |
| Forward log loss | fail | -0.00056308041429412 | 72 | Ordinary 0.2259152298, sphere 0.2264783102. Source rule groups 4/72, 1/90. Destination 7/98, 4/91. |
| Reverse Brier loss | pass | 9.2379290382652e-06 | 72 | Ordinary 0.03055077999, sphere 0.03054154206. Source rule groups 7/98, 4/91. Destination 4/72, 1/90. |
| Reverse log loss | pass | 8.54695887871904e-05 | 72 | Ordinary 0.1448001894, sphere 0.1447147198. Source rule groups 7/98, 4/91. Destination 4/72, 1/90. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22490

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [four or more marked directions] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss, Reverse log loss. Failed — Reverse Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.02972062519191e-05 | 72 | Ordinary 0.1531412289, sphere 0.1530809317. Source rule groups 10/72, 24/90. Destination 11/98, 26/91. |
| Forward log loss | pass | 0.000224804923889932 | 72 | Ordinary 0.481276044, sphere 0.481051239. Source rule groups 10/72, 24/90. Destination 11/98, 26/91. |
| Reverse Brier loss | fail | -7.35839549093065e-06 | 72 | Ordinary 0.1622579604, sphere 0.1622653188. Source rule groups 11/98, 26/91. Destination 10/72, 24/90. |
| Reverse log loss | pass | 1.50812720191018e-05 | 72 | Ordinary 0.5026643349, sphere 0.5026492536. Source rule groups 11/98, 26/91. Destination 10/72, 24/90. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 37 and UAD sphere coordinates (0.790123456790123, 0.197530864197531, -0.580246913580247).

## Phase 22495

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000235352338267387 | 11 | Ordinary 0.05386012027, sphere 0.05409547261. Source rule groups 3/151, 2/11. Destination 8/174, 3/15. |
| Forward log loss | fail | -0.00128647709275101 | 11 | Ordinary 0.2177694438, sphere 0.2190559208. Source rule groups 3/151, 2/11. Destination 8/174, 3/15. |
| Reverse Brier loss | fail | -5.73863936798036e-05 | 11 | Ordinary 0.02949354074, sphere 0.02955092713. Source rule groups 8/174, 3/15. Destination 3/151, 2/11. |
| Reverse log loss | fail | -0.000193081977590687 | 11 | Ordinary 0.1377702003, sphere 0.1379632822. Source rule groups 8/174, 3/15. Destination 3/151, 2/11. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22500

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [four or more marked directions] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.90476766476411e-08 | 11 | Ordinary 0.1578704383, sphere 0.1578704773. Source rule groups 32/151, 2/11. Destination 29/174, 8/15. |
| Forward log loss | fail | -1.20102512379816e-07 | 11 | Ordinary 0.4957755383, sphere 0.4957756584. Source rule groups 32/151, 2/11. Destination 29/174, 8/15. |
| Reverse Brier loss | pass | 0.000207833797961798 | 11 | Ordinary 0.168813569, sphere 0.1686057352. Source rule groups 29/174, 8/15. Destination 32/151, 2/11. |
| Reverse log loss | pass | 0.00043712884532765 | 11 | Ordinary 0.521569189, sphere 0.5211320602. Source rule groups 29/174, 8/15. Destination 32/151, 2/11. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22505

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000336059545895634 | 28 | Ordinary 0.05254421865, sphere 0.05288027819. Source rule groups 2/132, 3/30. Destination 3/161, 8/28. |
| Forward log loss | fail | -0.00248080630342587 | 28 | Ordinary 0.1986782583, sphere 0.2011590646. Source rule groups 2/132, 3/30. Destination 3/161, 8/28. |
| Reverse Brier loss | pass | 0.000540043944900471 | 28 | Ordinary 0.03046516167, sphere 0.02992511772. Source rule groups 3/161, 8/28. Destination 2/132, 3/30. |
| Reverse log loss | pass | 0.00282931467550826 | 28 | Ordinary 0.1375794402, sphere 0.1347501255. Source rule groups 3/161, 8/28. Destination 2/132, 3/30. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22510

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [a neighboring pair 30° apart] and [an antipodal pair]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.00018661350796087 | 28 | Ordinary 0.1481771927, sphere 0.1483638062. Source rule groups 20/132, 14/30. Destination 24/161, 13/28. |
| Forward log loss | fail | -0.000361917272061363 | 28 | Ordinary 0.4693465929, sphere 0.4697085102. Source rule groups 20/132, 14/30. Destination 24/161, 13/28. |
| Reverse Brier loss | fail | -0.000357160163765108 | 28 | Ordinary 0.1546510179, sphere 0.1550081781. Source rule groups 24/161, 13/28. Destination 20/132, 14/30. |
| Reverse log loss | fail | -0.000783744302643663 | 28 | Ordinary 0.4832874862, sphere 0.4840712305. Source rule groups 24/161, 13/28. Destination 20/132, 14/30. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22515

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.82463525937038e-06 | 72 | Ordinary 0.0552939346, sphere 0.05529575923. Source rule groups 2/72, 3/90. Destination 3/96, 8/93. |
| Forward log loss | fail | -2.62290157902745e-05 | 72 | Ordinary 0.2278192688, sphere 0.2278454978. Source rule groups 2/72, 3/90. Destination 3/96, 8/93. |
| Reverse Brier loss | pass | 4.52930340224603e-05 | 72 | Ordinary 0.03107790669, sphere 0.03103261366. Source rule groups 3/96, 8/93. Destination 2/72, 3/90. |
| Reverse log loss | pass | 0.000376211253378667 | 72 | Ordinary 0.1487988951, sphere 0.1484226838. Source rule groups 3/96, 8/93. Destination 2/72, 3/90. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22520

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [a neighboring pair 30° apart] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000109426544771141 | 72 | Ordinary 0.1522713091, sphere 0.1521618825. Source rule groups 8/72, 26/90. Destination 11/96, 26/93. |
| Forward log loss | pass | 0.000431842106118574 | 72 | Ordinary 0.4783707557, sphere 0.4779389136. Source rule groups 8/72, 26/90. Destination 11/96, 26/93. |
| Reverse Brier loss | pass | 1.13714924789565e-05 | 72 | Ordinary 0.1603476561, sphere 0.1603362846. Source rule groups 11/96, 26/93. Destination 8/72, 26/90. |
| Reverse log loss | pass | 0.000116662246945065 | 72 | Ordinary 0.4965704497, sphere 0.4964537874. Source rule groups 11/96, 26/93. Destination 8/72, 26/90. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22525

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.57618111879077e-06 | 11 | Ordinary 0.05528879988, sphere 0.05529137607. Source rule groups 5/151, 0/11. Destination 8/168, 3/21. |
| Forward log loss | fail | -3.57833431083865e-05 | 11 | Ordinary 0.2277653456, sphere 0.2278011289. Source rule groups 5/151, 0/11. Destination 8/168, 3/21. |
| Reverse Brier loss | pass | 7.97221109574489e-05 | 11 | Ordinary 0.03112441387, sphere 0.03104469176. Source rule groups 8/168, 3/21. Destination 5/151, 0/11. |
| Reverse log loss | pass | 0.000436423024878285 | 11 | Ordinary 0.1485628497, sphere 0.1481264266. Source rule groups 8/168, 3/21. Destination 5/151, 0/11. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22530

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [a neighboring pair 30° apart] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -8.02027961543939e-08 | 11 | Ordinary 0.1579496817, sphere 0.1579497619. Source rule groups 32/151, 2/11. Destination 25/168, 12/21. |
| Forward log loss | fail | -2.44961899709129e-07 | 11 | Ordinary 0.496013239, sphere 0.496013484. Source rule groups 32/151, 2/11. Destination 25/168, 12/21. |
| Reverse Brier loss | pass | 0.000214554770986641 | 11 | Ordinary 0.1698444252, sphere 0.1696298704. Source rule groups 25/168, 12/21. Destination 32/151, 2/11. |
| Reverse log loss | pass | 0.000397082700793527 | 11 | Ordinary 0.5244735926, sphere 0.5240765099. Source rule groups 25/168, 12/21. Destination 32/151, 2/11. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22535

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [an antipodal pair] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward log loss, Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.2843615201581e-05 | 74 | Ordinary 0.05385171411, sphere 0.05390455772. Source rule groups 5/74, 0/88. Destination 11/114, 0/75. |
| Forward log loss | pass | 0.000222977291622684 | 74 | Ordinary 0.2082500736, sphere 0.2080270963. Source rule groups 5/74, 0/88. Destination 11/114, 0/75. |
| Reverse Brier loss | pass | 0.000229717359239875 | 74 | Ordinary 0.02946393762, sphere 0.02923422026. Source rule groups 11/114, 0/75. Destination 5/74, 0/88. |
| Reverse log loss | pass | 0.00378805961926104 | 74 | Ordinary 0.1320283706, sphere 0.128240311. Source rule groups 11/114, 0/75. Destination 5/74, 0/88. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 13 and UAD sphere coordinates (0.197530864197531, 0.790123456790123, -0.580246913580247).

## Phase 22540

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [an antipodal pair] and [an equally spaced triple]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss, Reverse Brier loss. Failed — Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.48187127885324e-06 | 74 | Ordinary 0.1564854166, sphere 0.1564829347. Source rule groups 14/74, 20/88. Destination 16/114, 21/75. |
| Forward log loss | pass | 8.32151661434022e-06 | 74 | Ordinary 0.4916112991, sphere 0.4916029776. Source rule groups 14/74, 20/88. Destination 16/114, 21/75. |
| Reverse Brier loss | pass | 2.50200292079006e-06 | 74 | Ordinary 0.1657191805, sphere 0.1657166785. Source rule groups 16/114, 21/75. Destination 14/74, 20/88. |
| Reverse log loss | fail | -5.07191277954178e-06 | 74 | Ordinary 0.513504974, sphere 0.513510046. Source rule groups 16/114, 21/75. Destination 14/74, 20/88. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22545

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000205269583234899 | 33 | Ordinary 0.05353813155, sphere 0.05374340113. Source rule groups 2/129, 3/33. Destination 4/150, 7/39. |
| Forward log loss | fail | -0.00166616653292806 | 33 | Ordinary 0.2089499454, sphere 0.210616112. Source rule groups 2/129, 3/33. Destination 4/150, 7/39. |
| Reverse Brier loss | pass | 0.000149998593452348 | 33 | Ordinary 0.02991303627, sphere 0.02976303768. Source rule groups 4/150, 7/39. Destination 2/129, 3/33. |
| Reverse log loss | pass | 0.00112587537274964 | 33 | Ordinary 0.1376451515, sphere 0.1365192762. Source rule groups 4/150, 7/39. Destination 2/129, 3/33. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22550

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [an antipodal pair] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000367824681001494 | 33 | Ordinary 0.1416704001, sphere 0.1420382248. Source rule groups 20/129, 14/33. Destination 16/150, 21/39. |
| Forward log loss | fail | -0.000754147809768735 | 33 | Ordinary 0.4512797357, sphere 0.4520338835. Source rule groups 20/129, 14/33. Destination 16/150, 21/39. |
| Reverse Brier loss | fail | -0.000243564659718504 | 33 | Ordinary 0.1547327696, sphere 0.1549763343. Source rule groups 16/150, 21/39. Destination 20/129, 14/33. |
| Reverse log loss | fail | -0.000549073379279119 | 33 | Ordinary 0.4837290296, sphere 0.4842781029. Source rule groups 16/150, 21/39. Destination 20/129, 14/33. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22555

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.24811098239325e-06 | 75 | Ordinary 0.05529795273, sphere 0.05530020084. Source rule groups 2/75, 3/87. Destination 4/95, 7/94. |
| Forward log loss | fail | -3.17880031276419e-05 | 75 | Ordinary 0.2278955502, sphere 0.2279273382. Source rule groups 2/75, 3/87. Destination 4/95, 7/94. |
| Reverse Brier loss | pass | 1.57838238389711e-05 | 75 | Ordinary 0.03090221683, sphere 0.03088643301. Source rule groups 4/95, 7/94. Destination 2/75, 3/87. |
| Reverse log loss | pass | 0.000132819300951353 | 75 | Ordinary 0.1477731124, sphere 0.1476402931. Source rule groups 4/95, 7/94. Destination 2/75, 3/87. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 22560

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: exactly one of [an equally spaced triple] and [a pair one quarter-turn apart]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00011599097456122 | 75 | Ordinary 0.1522425846, sphere 0.1521265936. Source rule groups 8/75, 26/87. Destination 11/95, 26/94. |
| Forward log loss | pass | 0.000460398932419503 | 75 | Ordinary 0.4782602342, sphere 0.4777998353. Source rule groups 8/75, 26/87. Destination 11/95, 26/94. |
| Reverse Brier loss | pass | 1.26171651331497e-05 | 75 | Ordinary 0.159871296, sphere 0.1598586788. Source rule groups 11/95, 26/94. Destination 8/75, 26/87. |
| Reverse log loss | pass | 0.000127825714313357 | 75 | Ordinary 0.4950543848, sphere 0.4949265591. Source rule groups 11/95, 26/94. Destination 8/75, 26/87. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22565

Conflicting circular answers. Outcome: a single direction acceptable to every record. Rule: [four or more marked directions] with [a neighboring pair 30° apart] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.4028768236668e-05 | 5 | Ordinary 0.05549332191, sphere 0.05547929314. Source rule groups 5/157, 0/5. Destination 11/180, 0/9. |
| Forward log loss | pass | 0.00012938131128562 | 5 | Ordinary 0.2303889527, sphere 0.2302595714. Source rule groups 5/157, 0/5. Destination 11/180, 0/9. |
| Reverse Brier loss | pass | 9.01638075225669e-07 | 5 | Ordinary 0.03085847419, sphere 0.03085757256. Source rule groups 11/180, 0/9. Destination 5/157, 0/5. |
| Reverse log loss | pass | 8.14872771584541e-06 | 5 | Ordinary 0.1476462492, sphere 0.1476381005. Source rule groups 11/180, 0/9. Destination 5/157, 0/5. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a single direction acceptable to every record. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22570

Conflicting circular answers. Outcome: a conflict repairable by deleting one direction. Rule: [four or more marked directions] with [a neighboring pair 30° apart] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.7289718541601e-06 | 5 | Ordinary 0.1574982347, sphere 0.1575009637. Source rule groups 33/157, 1/5. Destination 34/180, 3/9. |
| Forward log loss | fail | -7.68826004510226e-06 | 5 | Ordinary 0.4946784978, sphere 0.494686186. Source rule groups 33/157, 1/5. Destination 34/180, 3/9. |
| Reverse Brier loss | pass | 1.48323757978575e-05 | 5 | Ordinary 0.1662472805, sphere 0.1662324482. Source rule groups 34/180, 3/9. Destination 33/157, 1/5. |
| Reverse log loss | pass | 3.72174383638235e-05 | 5 | Ordinary 0.51503044, sphere 0.5149932225. Source rule groups 34/180, 3/9. Destination 33/157, 1/5. |

**Who** supplied the observations? Conflicting circular answers. **What** was tested? a conflict repairable by deleting one direction. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Enumerate nonempty 12-direction sets, one per rotational orbit. Hash whole orbits into calibration and evaluation. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).
