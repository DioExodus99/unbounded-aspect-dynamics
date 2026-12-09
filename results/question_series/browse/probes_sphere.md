# Fault-tolerant follow-up questions · Spherical versus ordinary pooling

Every heading opens one four-test series. Score means ordinary loss minus spherical loss.

## Phase 22875

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [an even-count probe] and [a four-or-more threshold]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000256707430680972 | 995 | Ordinary 0.1209418735, sphere 0.1211985809. Source rule groups 268/3071, 380/1053. Destination 271/3072, 362/995. |
| Forward log loss | fail | -0.000448477194493202 | 995 | Ordinary 0.3967460816, sphere 0.3971945588. Source rule groups 268/3071, 380/1053. Destination 271/3072, 362/995. |
| Reverse Brier loss | fail | -0.000282102875982737 | 995 | Ordinary 0.1217122974, sphere 0.1219944003. Source rule groups 271/3072, 362/995. Destination 268/3071, 380/1053. |
| Reverse log loss | fail | -0.000526536466557537 | 995 | Ordinary 0.398436794, sphere 0.3989633305. Source rule groups 271/3072, 362/995. Destination 268/3071, 380/1053. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22880

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [an even-count probe] and [a four-or-more threshold]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000103393767354992 | 995 | Ordinary 0.1935761234, sphere 0.1936795172. Source rule groups 645/3071, 494/1053. Destination 677/3072, 470/995. |
| Forward log loss | fail | -0.000206413366777625 | 995 | Ordinary 0.5737076963, sphere 0.5739141097. Source rule groups 645/3071, 494/1053. Destination 677/3072, 470/995. |
| Reverse Brier loss | fail | -7.77241063831813e-05 | 995 | Ordinary 0.1905663568, sphere 0.1906440809. Source rule groups 677/3072, 470/995. Destination 645/3071, 494/1053. |
| Reverse log loss | fail | -0.000145302277183568 | 995 | Ordinary 0.5672287726, sphere 0.5673740749. Source rule groups 677/3072, 470/995. Destination 645/3071, 494/1053. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22885

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [an even-count probe] and [a central-band probe for counts two through five]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000180785988899215 | 1008 | Ordinary 0.1238913615, sphere 0.1240721475. Source rule groups 319/3116, 329/1008. Destination 291/3027, 342/1040. |
| Forward log loss | fail | -0.000392939469568698 | 1008 | Ordinary 0.4065118799, sphere 0.4069048194. Source rule groups 319/3116, 329/1008. Destination 291/3027, 342/1040. |
| Reverse Brier loss | fail | -0.000181563126643997 | 1008 | Ordinary 0.1253189044, sphere 0.1255004675. Source rule groups 291/3027, 342/1040. Destination 319/3116, 329/1008. |
| Reverse log loss | fail | -0.000402423696375609 | 1008 | Ordinary 0.4103386026, sphere 0.4107410263. Source rule groups 291/3027, 342/1040. Destination 319/3116, 329/1008. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22890

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [an even-count probe] and [a central-band probe for counts two through five]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000102990527318381 | 1008 | Ordinary 0.1934451097, sphere 0.1935481003. Source rule groups 666/3116, 473/1008. Destination 660/3027, 487/1040. |
| Forward log loss | fail | -0.000205460136393332 | 1008 | Ordinary 0.5734041597, sphere 0.5736096199. Source rule groups 666/3116, 473/1008. Destination 660/3027, 487/1040. |
| Reverse Brier loss | fail | -7.35227886238532e-05 | 1008 | Ordinary 0.191013048, sphere 0.1910865708. Source rule groups 660/3027, 487/1040. Destination 666/3116, 473/1008. |
| Reverse log loss | fail | -0.00013714716418789 | 1008 | Ordinary 0.5682502409, sphere 0.5683873881. Source rule groups 660/3027, 487/1040. Destination 666/3116, 473/1008. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22895

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [an even-count probe] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000399383522167465 | 1018 | Ordinary 0.1132220526, sphere 0.1136214361. Source rule groups 200/3094, 448/1030. Destination 204/3049, 429/1018. |
| Forward log loss | fail | -0.000206936992227236 | 1018 | Ordinary 0.3717948854, sphere 0.3720018224. Source rule groups 200/3094, 448/1030. Destination 204/3049, 429/1018. |
| Reverse Brier loss | fail | -0.000479955122352979 | 1018 | Ordinary 0.1137325929, sphere 0.114212548. Source rule groups 204/3049, 429/1018. Destination 200/3094, 448/1030. |
| Reverse log loss | fail | -0.00045545071781844 | 1018 | Ordinary 0.3723629886, sphere 0.3728184393. Source rule groups 204/3049, 429/1018. Destination 200/3094, 448/1030. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22900

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [an even-count probe] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.17319275257932e-05 | 1018 | Ordinary 0.1669315219, sphere 0.1669197899. Source rule groups 466/3094, 673/1030. Destination 476/3049, 671/1018. |
| Forward log loss | pass | 0.000307987719462055 | 1018 | Ordinary 0.5124086438, sphere 0.512100656. Source rule groups 466/3094, 673/1030. Destination 476/3049, 671/1018. |
| Reverse Brier loss | pass | 0.000118845576000476 | 1018 | Ordinary 0.1644170847, sphere 0.1642982391. Source rule groups 476/3049, 671/1018. Destination 466/3094, 673/1030. |
| Reverse log loss | pass | 0.00055076397110787 | 1018 | Ordinary 0.5072425073, sphere 0.5066917433. Source rule groups 476/3049, 671/1018. Destination 466/3094, 673/1030. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22905

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [an even-count probe] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.00018696403675092 | 988 | Ordinary 0.1235922577, sphere 0.1237792218. Source rule groups 294/3064, 354/1060. Destination 301/3079, 332/988. |
| Forward log loss | fail | -0.000383940897074553 | 988 | Ordinary 0.4054961174, sphere 0.4058800583. Source rule groups 294/3064, 354/1060. Destination 301/3079, 332/988. |
| Reverse Brier loss | fail | -0.000210089166787067 | 988 | Ordinary 0.1243193104, sphere 0.1245293995. Source rule groups 301/3079, 332/988. Destination 294/3064, 354/1060. |
| Reverse log loss | fail | -0.000454463847625652 | 988 | Ordinary 0.407024915, sphere 0.4074793789. Source rule groups 301/3079, 332/988. Destination 294/3064, 354/1060. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22910

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [an even-count probe] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.98538581759433e-05 | 988 | Ordinary 0.1639942295, sphere 0.1639643757. Source rule groups 445/3064, 694/1060. Destination 465/3079, 682/988. |
| Forward log loss | pass | 0.000402319785238303 | 988 | Ordinary 0.5055351455, sphere 0.5051328257. Source rule groups 445/3064, 694/1060. Destination 465/3079, 682/988. |
| Reverse Brier loss | pass | 0.000266229197373374 | 988 | Ordinary 0.161432596, sphere 0.1611663668. Source rule groups 465/3079, 682/988. Destination 445/3064, 694/1060. |
| Reverse log loss | pass | 0.000900610923465439 | 988 | Ordinary 0.5005659815, sphere 0.4996653706. Source rule groups 465/3079, 682/988. Destination 445/3064, 694/1060. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22915

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a four-or-more threshold] and [a central-band probe for counts two through five]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.80508350741226e-05 | 1010 | Ordinary 0.1296981665, sphere 0.1297262174. Source rule groups 407/3086, 241/1038. Destination 387/3057, 246/1010. |
| Forward log loss | fail | -8.44311621020499e-05 | 1010 | Ordinary 0.4261917324, sphere 0.4262761635. Source rule groups 407/3086, 241/1038. Destination 387/3057, 246/1010. |
| Reverse Brier loss | fail | -2.67744949081494e-05 | 1010 | Ordinary 0.130874551, sphere 0.1309013254. Source rule groups 387/3057, 246/1010. Destination 407/3086, 241/1038. |
| Reverse log loss | fail | -7.98003413091108e-05 | 1010 | Ordinary 0.4292682665, sphere 0.4293480669. Source rule groups 387/3057, 246/1010. Destination 407/3086, 241/1038. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22920

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a four-or-more threshold] and [a central-band probe for counts two through five]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.12083454245626e-06 | 1010 | Ordinary 0.2022916823, sphere 0.2022928031. Source rule groups 825/3086, 314/1038. Destination 829/3057, 318/1010. |
| Forward log loss | fail | -2.7239739310847e-06 | 1010 | Ordinary 0.59437377, sphere 0.594376494. Source rule groups 825/3086, 314/1038. Destination 829/3057, 318/1010. |
| Reverse Brier loss | fail | -3.60490474693442e-08 | 1010 | Ordinary 0.1997443933, sphere 0.1997444294. Source rule groups 829/3057, 318/1010. Destination 825/3086, 314/1038. |
| Reverse log loss | fail | -6.08380866795599e-08 | 1010 | Ordinary 0.5889147936, sphere 0.5889148544. Source rule groups 829/3057, 318/1010. Destination 825/3086, 314/1038. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22925

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a four-or-more threshold] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000118239576236745 | 1010 | Ordinary 0.1257708763, sphere 0.1258891159. Source rule groups 313/3086, 335/1038. Destination 330/3057, 303/1010. |
| Forward log loss | fail | -0.0002580248379353 | 1010 | Ordinary 0.41285982, sphere 0.4131178448. Source rule groups 313/3086, 335/1038. Destination 330/3057, 303/1010. |
| Reverse Brier loss | fail | -0.000162447300973034 | 1010 | Ordinary 0.1261704171, sphere 0.1263328645. Source rule groups 330/3057, 303/1010. Destination 313/3086, 335/1038. |
| Reverse log loss | fail | -0.000401653427155535 | 1010 | Ordinary 0.4130673572, sphere 0.4134690106. Source rule groups 330/3057, 303/1010. Destination 313/3086, 335/1038. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22930

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a four-or-more threshold] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000101572836717495 | 1010 | Ordinary 0.1933286101, sphere 0.1934301829. Source rule groups 641/3086, 498/1038. Destination 673/3057, 474/1010. |
| Forward log loss | fail | -0.000200295686879737 | 1010 | Ordinary 0.5731604805, sphere 0.5733607762. Source rule groups 641/3086, 498/1038. Destination 673/3057, 474/1010. |
| Reverse Brier loss | fail | -8.59204752307607e-05 | 1010 | Ordinary 0.1901060405, sphere 0.1901919609. Source rule groups 673/3057, 474/1010. Destination 641/3086, 498/1038. |
| Reverse log loss | fail | -0.000161794338208843 | 1010 | Ordinary 0.5661354353, sphere 0.5662972296. Source rule groups 673/3057, 474/1010. Destination 641/3086, 498/1038. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22935

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.4001886244861e-05 | 970 | Ordinary 0.12942787, sphere 0.1294618719. Source rule groups 386/3046, 262/1078. Destination 391/3097, 242/970. |
| Forward log loss | fail | -9.86395476068602e-05 | 970 | Ordinary 0.4252523834, sphere 0.4253510229. Source rule groups 386/3046, 262/1078. Destination 391/3097, 242/970. |
| Reverse Brier loss | fail | -3.80178822506072e-05 | 970 | Ordinary 0.130403518, sphere 0.1304415359. Source rule groups 391/3097, 242/970. Destination 386/3046, 262/1078. |
| Reverse log loss | fail | -0.000111188806192541 | 970 | Ordinary 0.4276109535, sphere 0.4277221423. Source rule groups 391/3097, 242/970. Destination 386/3046, 262/1078. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22940

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000114888703328764 | 970 | Ordinary 0.1928772195, sphere 0.1929921082. Source rule groups 634/3046, 505/1078. Destination 674/3097, 473/970. |
| Forward log loss | fail | -0.00022853525984412 | 970 | Ordinary 0.5720421566, sphere 0.5722706919. Source rule groups 634/3046, 505/1078. Destination 674/3097, 473/970. |
| Reverse Brier loss | fail | -7.58362232110288e-05 | 970 | Ordinary 0.1899396888, sphere 0.190015525. Source rule groups 674/3097, 473/970. Destination 634/3046, 505/1078. |
| Reverse log loss | fail | -0.000136778629887924 | 970 | Ordinary 0.5658021016, sphere 0.5659388803. Source rule groups 674/3097, 473/970. Destination 634/3046, 505/1078. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22945

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000120421442263263 | 1024 | Ordinary 0.1262116911, sphere 0.1263321125. Source rule groups 354/3100, 294/1024. Destination 318/3043, 315/1024. |
| Forward log loss | fail | -0.000305013095027507 | 1024 | Ordinary 0.4141979502, sphere 0.4145029633. Source rule groups 354/3100, 294/1024. Destination 318/3043, 315/1024. |
| Reverse Brier loss | fail | -0.000104502395129491 | 1024 | Ordinary 0.1278113333, sphere 0.1279158357. Source rule groups 318/3043, 315/1024. Destination 354/3100, 294/1024. |
| Reverse log loss | fail | -0.000255380391541771 | 1024 | Ordinary 0.4187775105, sphere 0.4190328909. Source rule groups 318/3043, 315/1024. Destination 354/3100, 294/1024. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22950

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000112501773147256 | 1024 | Ordinary 0.1931995799, sphere 0.1933120817. Source rule groups 672/3100, 467/1024. Destination 654/3043, 493/1024. |
| Forward log loss | fail | -0.000227504671413636 | 1024 | Ordinary 0.5727694961, sphere 0.5729970008. Source rule groups 672/3100, 467/1024. Destination 654/3043, 493/1024. |
| Reverse Brier loss | fail | -6.07771211539876e-05 | 1024 | Ordinary 0.1913506274, sphere 0.1914114045. Source rule groups 654/3043, 493/1024. Destination 672/3100, 467/1024. |
| Reverse log loss | fail | -0.000108834980280692 | 1024 | Ordinary 0.5690709862, sphere 0.5691798211. Source rule groups 654/3043, 493/1024. Destination 672/3100, 467/1024. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22955

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.36048061217253e-05 | 1003 | Ordinary 0.1303956107, sphere 0.1304092155. Source rule groups 427/3079, 221/1045. Destination 406/3064, 227/1003. |
| Forward log loss | fail | -4.35316785759587e-05 | 1003 | Ordinary 0.4286543567, sphere 0.4286978884. Source rule groups 427/3079, 221/1045. Destination 406/3064, 227/1003. |
| Reverse Brier loss | fail | -1.19135524712655e-05 | 1003 | Ordinary 0.1315639753, sphere 0.1315758888. Source rule groups 406/3064, 227/1003. Destination 427/3079, 221/1045. |
| Reverse log loss | fail | -3.73624227630875e-05 | 1003 | Ordinary 0.431707677, sphere 0.4317450394. Source rule groups 406/3064, 227/1003. Destination 427/3079, 221/1045. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22960

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -0.000131766631861069 | 1003 | Ordinary 0.1919170039, sphere 0.1920487706. Source rule groups 663/3079, 476/1045. Destination 639/3064, 508/1003. |
| Forward log loss | fail | -0.000265145164585645 | 1003 | Ordinary 0.569711442, sphere 0.5699765872. Source rule groups 663/3079, 476/1045. Destination 639/3064, 508/1003. |
| Reverse Brier loss | fail | -5.11638261100622e-05 | 1003 | Ordinary 0.190618764, sphere 0.1906699278. Source rule groups 639/3064, 508/1003. Destination 663/3079, 476/1045. |
| Reverse log loss | fail | -8.21948366014347e-05 | 1003 | Ordinary 0.5673973313, sphere 0.5674795262. Source rule groups 639/3064, 508/1003. Destination 663/3079, 476/1045. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22965

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -9.42224483405918e-05 | 1023 | Ordinary 0.1270221271, sphere 0.1271163495. Source rule groups 354/3101, 294/1023. Destination 337/3042, 296/1025. |
| Forward log loss | fail | -0.000237813486735905 | 1023 | Ordinary 0.4170029382, sphere 0.4172407517. Source rule groups 354/3101, 294/1023. Destination 337/3042, 296/1025. |
| Reverse Brier loss | fail | -9.93846266986453e-05 | 1023 | Ordinary 0.1281670904, sphere 0.128266475. Source rule groups 337/3042, 296/1025. Destination 354/3101, 294/1023. |
| Reverse log loss | fail | -0.000256714764027943 | 1023 | Ordinary 0.4199130326, sphere 0.4201697474. Source rule groups 337/3042, 296/1025. Destination 354/3101, 294/1023. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22970

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000191465735213725 | 1023 | Ordinary 0.1597040664, sphere 0.1595126007. Source rule groups 439/3101, 700/1023. Destination 433/3042, 714/1025. |
| Forward log loss | pass | 0.000799829391515905 | 1023 | Ordinary 0.495884303, sphere 0.4950844736. Source rule groups 439/3101, 700/1023. Destination 433/3042, 714/1025. |
| Reverse Brier loss | pass | 0.00034554518333238 | 1023 | Ordinary 0.1581666572, sphere 0.157821112. Source rule groups 433/3042, 714/1025. Destination 439/3101, 700/1023. |
| Reverse log loss | pass | 0.00114542300485077 | 1023 | Ordinary 0.492967821, sphere 0.491822398. Source rule groups 433/3042, 714/1025. Destination 439/3101, 700/1023. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22975

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [an even-count probe] and [a four-or-more threshold]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000287919544302934 | 1020 | Ordinary 0.1277142937, sphere 0.1274263741. Source rule groups 24/1027, 624/3097. Destination 40/1020, 593/3047. |
| Forward log loss | pass | 0.00191045630323627 | 1020 | Ordinary 0.4163102034, sphere 0.4143997471. Source rule groups 24/1027, 624/3097. Destination 40/1020, 593/3047. |
| Reverse Brier loss | pass | 0.000283458302273443 | 1020 | Ordinary 0.1284001554, sphere 0.1281166971. Source rule groups 40/1020, 593/3047. Destination 24/1027, 624/3097. |
| Reverse log loss | pass | 0.00171522832786947 | 1020 | Ordinary 0.4175939358, sphere 0.4158787075. Source rule groups 40/1020, 593/3047. Destination 24/1027, 624/3097. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22980

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [an even-count probe] and [a four-or-more threshold]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000202342088420154 | 1020 | Ordinary 0.1963595653, sphere 0.1961572233. Source rule groups 108/1027, 1031/3097. Destination 134/1020, 1013/3047. |
| Forward log loss | pass | 0.000679825834868142 | 1020 | Ordinary 0.5784812174, sphere 0.5778013915. Source rule groups 108/1027, 1031/3097. Destination 134/1020, 1013/3047. |
| Reverse Brier loss | pass | 0.0002496614470264 | 1020 | Ordinary 0.1932789213, sphere 0.1930292599. Source rule groups 134/1020, 1013/3047. Destination 108/1027, 1031/3097. |
| Reverse log loss | pass | 0.000776076507359447 | 1020 | Ordinary 0.5718353606, sphere 0.5710592841. Source rule groups 134/1020, 1013/3047. Destination 108/1027, 1031/3097. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22985

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [an even-count probe] and [a central-band probe for counts two through five]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000401522388244618 | 1011 | Ordinary 0.1269005687, sphere 0.1264990463. Source rule groups 24/1011, 624/3113. Destination 23/1036, 610/3031. |
| Forward log loss | pass | 0.00265921221087451 | 1011 | Ordinary 0.4127145933, sphere 0.410055381. Source rule groups 24/1011, 624/3113. Destination 23/1036, 610/3031. |
| Reverse Brier loss | pass | 0.000373888092313202 | 1011 | Ordinary 0.1280736122, sphere 0.1276997241. Source rule groups 23/1036, 610/3031. Destination 24/1011, 624/3113. |
| Reverse log loss | pass | 0.002533041003977 | 1011 | Ordinary 0.4158222131, sphere 0.4132891721. Source rule groups 23/1036, 610/3031. Destination 24/1011, 624/3113. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22990

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [an even-count probe] and [a central-band probe for counts two through five]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000238445381842506 | 1011 | Ordinary 0.1956499415, sphere 0.1954114961. Source rule groups 121/1011, 1018/3113. Destination 117/1036, 1030/3031. |
| Forward log loss | pass | 0.000773261745387832 | 1011 | Ordinary 0.5766426618, sphere 0.5758694. Source rule groups 121/1011, 1018/3113. Destination 117/1036, 1030/3031. |
| Reverse Brier loss | pass | 0.000254752657288998 | 1011 | Ordinary 0.1936395674, sphere 0.1933848147. Source rule groups 117/1036, 1030/3031. Destination 121/1011, 1018/3113. |
| Reverse log loss | pass | 0.000822062218869157 | 1011 | Ordinary 0.572645228, sphere 0.5718231658. Source rule groups 117/1036, 1030/3031. Destination 121/1011, 1018/3113. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 22995

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [an even-count probe] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000997943168433116 | 1003 | Ordinary 0.1254111502, sphere 0.1244132071. Source rule groups 0/1044, 648/3080. Destination 0/1003, 633/3064. |
| Forward log loss | pass | 0.00870055490531746 | 1003 | Ordinary 0.405291519, sphere 0.3965909641. Source rule groups 0/1044, 648/3080. Destination 0/1003, 633/3064. |
| Reverse Brier loss | pass | 0.000998847159620286 | 1003 | Ordinary 0.1262513182, sphere 0.125252471. Source rule groups 0/1003, 633/3064. Destination 0/1044, 648/3080. |
| Reverse log loss | pass | 0.00880336688517031 | 1003 | Ordinary 0.4068826924, sphere 0.3980793255. Source rule groups 0/1003, 633/3064. Destination 0/1044, 648/3080. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23000

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [an even-count probe] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.0030540771652878 | 1003 | Ordinary 0.1831544052, sphere 0.1801003281. Source rule groups 0/1044, 1139/3080. Destination 0/1003, 1147/3064. |
| Forward log loss | pass | 0.0158742361831327 | 1003 | Ordinary 0.5393046018, sphere 0.5234303656. Source rule groups 0/1044, 1139/3080. Destination 0/1003, 1147/3064. |
| Reverse Brier loss | pass | 0.00328303069638228 | 1003 | Ordinary 0.1803965872, sphere 0.1771135565. Source rule groups 0/1003, 1147/3064. Destination 0/1044, 1139/3080. |
| Reverse log loss | pass | 0.0166775245385056 | 1003 | Ordinary 0.5334919757, sphere 0.5168144512. Source rule groups 0/1003, 1147/3064. Destination 0/1044, 1139/3080. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23005

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000459057400054613 | 1008 | Ordinary 0.1266193794, sphere 0.126160322. Source rule groups 20/1008, 628/3116. Destination 19/1039, 614/3028. |
| Forward log loss | pass | 0.00313166883097393 | 1008 | Ordinary 0.4113711071, sphere 0.4082394383. Source rule groups 20/1008, 628/3116. Destination 19/1039, 614/3028. |
| Reverse Brier loss | pass | 0.000426507233439732 | 1008 | Ordinary 0.1278263451, sphere 0.1273998379. Source rule groups 19/1039, 614/3028. Destination 20/1008, 628/3116. |
| Reverse log loss | pass | 0.00297959453849783 | 1008 | Ordinary 0.414629272, sphere 0.4116496775. Source rule groups 19/1039, 614/3028. Destination 20/1008, 628/3116. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23010

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.0031604371356635 | 1008 | Ordinary 0.1825814215, sphere 0.1794209844. Source rule groups 0/1008, 1139/3116. Destination 0/1039, 1147/3028. |
| Forward log loss | pass | 0.0164177897783867 | 1008 | Ordinary 0.5375856994, sphere 0.5211679096. Source rule groups 0/1008, 1139/3116. Destination 0/1039, 1147/3028. |
| Reverse Brier loss | pass | 0.00317562166747667 | 1008 | Ordinary 0.1810405536, sphere 0.1778649319. Source rule groups 0/1039, 1147/3028. Destination 0/1008, 1139/3116. |
| Reverse log loss | pass | 0.0161336169436574 | 1008 | Ordinary 0.5353573753, sphere 0.5192237584. Source rule groups 0/1039, 1147/3028. Destination 0/1008, 1139/3116. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23015

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.82489448589218e-05 | 1014 | Ordinary 0.130361199, sphere 0.13033295. Source rule groups 98/1033, 550/3091. Destination 90/1014, 543/3053. |
| Forward log loss | pass | 0.00013072014954657 | 1014 | Ordinary 0.428148673, sphere 0.4280179528. Source rule groups 98/1033, 550/3091. Destination 90/1014, 543/3053. |
| Reverse Brier loss | pass | 2.40089660182019e-05 | 1014 | Ordinary 0.1314267082, sphere 0.1314026992. Source rule groups 90/1014, 543/3053. Destination 98/1033, 550/3091. |
| Reverse log loss | pass | 0.00011519859795317 | 1014 | Ordinary 0.430804344, sphere 0.4306891455. Source rule groups 90/1014, 543/3053. Destination 98/1033, 550/3091. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23020

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.99082077199042e-07 | 1014 | Ordinary 0.2021905829, sphere 0.2021898838. Source rule groups 243/1033, 896/3091. Destination 251/1014, 896/3053. |
| Forward log loss | pass | 1.90038710468077e-06 | 1014 | Ordinary 0.5941073251, sphere 0.5941054247. Source rule groups 243/1033, 896/3091. Destination 251/1014, 896/3053. |
| Reverse Brier loss | pass | 2.58356727092512e-06 | 1014 | Ordinary 0.1995718655, sphere 0.1995692819. Source rule groups 251/1014, 896/3053. Destination 243/1033, 896/3091. |
| Reverse log loss | pass | 6.64149610252185e-06 | 1014 | Ordinary 0.5884727964, sphere 0.5884661549. Source rule groups 251/1014, 896/3053. Destination 243/1033, 896/3091. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23025

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000207125138761838 | 1003 | Ordinary 0.1281179048, sphere 0.1279107797. Source rule groups 49/1044, 599/3080. Destination 37/1003, 596/3064. |
| Forward log loss | pass | 0.00118783505142622 | 1003 | Ordinary 0.4184458119, sphere 0.4172579769. Source rule groups 49/1044, 599/3080. Destination 37/1003, 596/3064. |
| Reverse Brier loss | pass | 0.000196494035001299 | 1003 | Ordinary 0.1292248966, sphere 0.1290284026. Source rule groups 37/1003, 596/3064. Destination 49/1044, 599/3080. |
| Reverse log loss | pass | 0.00120705043678782 | 1003 | Ordinary 0.4211468186, sphere 0.4199397682. Source rule groups 37/1003, 596/3064. Destination 49/1044, 599/3080. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23030

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00030359412840314 | 1003 | Ordinary 0.1948892399, sphere 0.1945856458. Source rule groups 106/1044, 1033/3080. Destination 106/1003, 1041/3064. |
| Forward log loss | pass | 0.00102676379895117 | 1003 | Ordinary 0.5744567544, sphere 0.5734299906. Source rule groups 106/1044, 1033/3080. Destination 106/1003, 1041/3064. |
| Reverse Brier loss | pass | 0.000351051291281851 | 1003 | Ordinary 0.192182929, sphere 0.1918318777. Source rule groups 106/1003, 1041/3064. Destination 106/1044, 1033/3080. |
| Reverse log loss | pass | 0.00115274098825924 | 1003 | Ordinary 0.5686805623, sphere 0.5675278213. Source rule groups 106/1003, 1041/3064. Destination 106/1044, 1033/3080. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23035

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.22815198290916e-05 | 1018 | Ordinary 0.130286746, sphere 0.1302544645. Source rule groups 90/1018, 558/3106. Destination 92/1029, 541/3038. |
| Forward log loss | pass | 0.000153100179895393 | 1018 | Ordinary 0.4278237633, sphere 0.4276706632. Source rule groups 90/1018, 558/3106. Destination 92/1029, 541/3038. |
| Reverse Brier loss | pass | 2.91343557196067e-05 | 1018 | Ordinary 0.1313044803, sphere 0.1312753459. Source rule groups 92/1029, 541/3038. Destination 90/1018, 558/3106. |
| Reverse log loss | pass | 0.000139320284567424 | 1018 | Ordinary 0.4303098997, sphere 0.4301705794. Source rule groups 92/1029, 541/3038. Destination 90/1018, 558/3106. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23040

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000413001394012374 | 1018 | Ordinary 0.193511988, sphere 0.1930989866. Source rule groups 92/1018, 1047/3106. Destination 94/1029, 1053/3038. |
| Forward log loss | pass | 0.00143449605573198 | 1018 | Ordinary 0.5705821444, sphere 0.5691476483. Source rule groups 92/1018, 1047/3106. Destination 94/1029, 1053/3038. |
| Reverse Brier loss | pass | 0.000445990065590873 | 1018 | Ordinary 0.1912812813, sphere 0.1908352912. Source rule groups 94/1029, 1053/3038. Destination 92/1018, 1047/3106. |
| Reverse log loss | pass | 0.00151506189158124 | 1018 | Ordinary 0.5660946365, sphere 0.5645795746. Source rule groups 94/1029, 1053/3038. Destination 92/1018, 1047/3106. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23045

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000133175647032718 | 988 | Ordinary 0.1288701528, sphere 0.1287369772. Source rule groups 59/1059, 589/3065. Destination 52/988, 581/3079. |
| Forward log loss | pass | 0.000729501601675009 | 988 | Ordinary 0.4217468882, sphere 0.4210173866. Source rule groups 59/1059, 589/3065. Destination 52/988, 581/3079. |
| Reverse Brier loss | pass | 0.000131545689668527 | 988 | Ordinary 0.1297891495, sphere 0.1296576038. Source rule groups 52/988, 581/3079. Destination 59/1059, 589/3065. |
| Reverse log loss | pass | 0.00074017603724108 | 988 | Ordinary 0.4237590403, sphere 0.4230188642. Source rule groups 52/988, 581/3079. Destination 59/1059, 589/3065. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23050

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000345824019780006 | 988 | Ordinary 0.1942553458, sphere 0.1939095218. Source rule groups 109/1059, 1030/3065. Destination 91/988, 1056/3079. |
| Forward log loss | pass | 0.00116513656190198 | 988 | Ordinary 0.5727462551, sphere 0.5715811186. Source rule groups 109/1059, 1030/3065. Destination 91/988, 1056/3079. |
| Reverse Brier loss | pass | 0.000397240696362822 | 988 | Ordinary 0.1917746621, sphere 0.1913774214. Source rule groups 91/988, 1056/3079. Destination 109/1059, 1030/3065. |
| Reverse log loss | pass | 0.00134710171100039 | 988 | Ordinary 0.5674423927, sphere 0.566095291. Source rule groups 91/988, 1056/3079. Destination 109/1059, 1030/3065. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23055

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.37802552829447e-05 | 1014 | Ordinary 0.13016771, sphere 0.1301339298. Source rule groups 100/1014, 548/3110. Destination 80/1033, 553/3034. |
| Forward log loss | pass | 0.000154214627621219 | 1014 | Ordinary 0.4273888146, sphere 0.4272345999. Source rule groups 100/1014, 548/3110. Destination 80/1033, 553/3034. |
| Reverse Brier loss | pass | 2.16387047678457e-05 | 1014 | Ordinary 0.1314431019, sphere 0.1314214632. Source rule groups 80/1033, 553/3034. Destination 100/1014, 548/3110. |
| Reverse log loss | pass | 0.000109078569218657 | 1014 | Ordinary 0.4308434833, sphere 0.4307344047. Source rule groups 80/1033, 553/3034. Destination 100/1014, 548/3110. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23060

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000390966319338215 | 1014 | Ordinary 0.1936995456, sphere 0.1933085792. Source rule groups 97/1014, 1042/3110. Destination 95/1033, 1052/3034. |
| Forward log loss | pass | 0.00133984993924441 | 1014 | Ordinary 0.5711466939, sphere 0.5698068439. Source rule groups 97/1014, 1042/3110. Destination 95/1033, 1052/3034. |
| Reverse Brier loss | pass | 0.000416569437493297 | 1014 | Ordinary 0.1916640871, sphere 0.1912475177. Source rule groups 95/1033, 1052/3034. Destination 97/1014, 1042/3110. |
| Reverse log loss | pass | 0.00141255271489849 | 1014 | Ordinary 0.5671377248, sphere 0.5657251721. Source rule groups 95/1033, 1052/3034. Destination 97/1014, 1042/3110. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23065

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000279965660122394 | 1003 | Ordinary 0.127667466, sphere 0.1273875003. Source rule groups 30/1003, 618/3121. Destination 39/1044, 594/3023. |
| Forward log loss | pass | 0.00177605583225054 | 1003 | Ordinary 0.4162182463, sphere 0.4144421905. Source rule groups 30/1003, 618/3121. Destination 39/1044, 594/3023. |
| Reverse Brier loss | pass | 0.000258934041675762 | 1003 | Ordinary 0.128686595, sphere 0.128427661. Source rule groups 39/1044, 594/3023. Destination 30/1003, 618/3121. |
| Reverse log loss | pass | 0.00158518884411246 | 1003 | Ordinary 0.4188137488, sphere 0.41722856. Source rule groups 39/1044, 594/3023. Destination 30/1003, 618/3121. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23070

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00317525578608285 | 1003 | Ordinary 0.1825039686, sphere 0.1793287128. Source rule groups 0/1003, 1139/3121. Destination 0/1044, 1147/3023. |
| Forward log loss | pass | 0.0164932123000266 | 1003 | Ordinary 0.5373519657, sphere 0.5208587534. Source rule groups 0/1003, 1139/3121. Destination 0/1044, 1147/3023. |
| Reverse Brier loss | pass | 0.00316076392148756 | 1003 | Ordinary 0.1811323993, sphere 0.1779716354. Source rule groups 0/1044, 1147/3023. Destination 0/1003, 1139/3121. |
| Reverse log loss | pass | 0.0160580348935483 | 1003 | Ordinary 0.5356219898, sphere 0.5195639549. Source rule groups 0/1044, 1147/3023. Destination 0/1003, 1139/3121. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23075

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [an even-count probe] and [a four-or-more threshold]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.74644899345344e-06 | 2015 | Ordinary 0.1301438469, sphere 0.1301391005. Source rule groups 404/2080, 244/2044. Destination 402/2015, 231/2052. |
| Forward log loss | pass | 2.67902408526144e-05 | 2015 | Ordinary 0.4275356118, sphere 0.4275088216. Source rule groups 404/2080, 244/2044. Destination 402/2015, 231/2052. |
| Reverse Brier loss | pass | 1.45777332624664e-06 | 2015 | Ordinary 0.131286289, sphere 0.1312848312. Source rule groups 402/2015, 231/2052. Destination 404/2080, 244/2044. |
| Reverse log loss | pass | 1.43156575839187e-05 | 2015 | Ordinary 0.4304886771, sphere 0.4304743614. Source rule groups 402/2015, 231/2052. Destination 404/2080, 244/2044. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23080

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [an even-count probe] and [a four-or-more threshold]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.6462228472357e-07 | 2015 | Ordinary 0.202332014, sphere 0.2023322787. Source rule groups 602/2080, 537/2044. Destination 604/2015, 543/2052. |
| Forward log loss | fail | -6.425057426096e-07 | 2015 | Ordinary 0.5944691959, sphere 0.5944698384. Source rule groups 602/2080, 537/2044. Destination 604/2015, 543/2052. |
| Reverse Brier loss | pass | 5.15127199451904e-07 | 2015 | Ordinary 0.199787822, sphere 0.1997873069. Source rule groups 604/2015, 543/2052. Destination 602/2080, 537/2044. |
| Reverse log loss | pass | 1.29086062028438e-06 | 2015 | Ordinary 0.5890175866, sphere 0.5890162958. Source rule groups 604/2015, 543/2052. Destination 602/2080, 537/2044. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 23085

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.18051172262901e-07 | 1991 | Ordinary 0.1311400689, sphere 0.1311396508. Source rule groups 353/2019, 295/2105. Destination 365/2076, 268/1991. |
| Forward log loss | pass | 1.97341032542875e-06 | 1991 | Ordinary 0.4313217053, sphere 0.4313197319. Source rule groups 353/2019, 295/2105. Destination 365/2076, 268/1991. |
| Reverse Brier loss | fail | -2.91538358010435e-07 | 1991 | Ordinary 0.1321915533, sphere 0.1321918448. Source rule groups 365/2076, 268/1991. Destination 353/2019, 295/2105. |
| Reverse log loss | fail | -7.20375647966787e-07 | 1991 | Ordinary 0.4339372741, sphere 0.4339379945. Source rule groups 365/2076, 268/1991. Destination 353/2019, 295/2105. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23090

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.69937414399046e-07 | 1991 | Ordinary 0.2024335519, sphere 0.2024340219. Source rule groups 594/2019, 545/2105. Destination 604/2076, 543/1991. |
| Forward log loss | fail | -1.1742054741859e-06 | 1991 | Ordinary 0.5947242038, sphere 0.594725378. Source rule groups 594/2019, 545/2105. Destination 604/2076, 543/1991. |
| Reverse Brier loss | pass | 1.45693398345692e-07 | 1991 | Ordinary 0.1998012132, sphere 0.1998010675. Source rule groups 604/2076, 543/1991. Destination 594/2019, 545/2105. |
| Reverse log loss | pass | 3.67176208659892e-07 | 1991 | Ordinary 0.5890524023, sphere 0.5890520351. Source rule groups 604/2076, 543/1991. Destination 594/2019, 545/2105. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 23095

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [an even-count probe] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.75181150410542e-05 | 2021 | Ordinary 0.1289643364, sphere 0.1289468183. Source rule groups 448/2074, 200/2050. Destination 429/2021, 204/2046. |
| Forward log loss | pass | 0.000107622981459443 | 2021 | Ordinary 0.4230062509, sphere 0.4228986279. Source rule groups 448/2074, 200/2050. Destination 429/2021, 204/2046. |
| Reverse Brier loss | pass | 1.10987453168232e-05 | 2021 | Ordinary 0.1299001373, sphere 0.1298890386. Source rule groups 429/2021, 204/2046. Destination 448/2074, 200/2050. |
| Reverse log loss | pass | 8.24174226303209e-05 | 2021 | Ordinary 0.4251728849, sphere 0.4250904675. Source rule groups 429/2021, 204/2046. Destination 448/2074, 200/2050. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 23100

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [an even-count probe] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.25435077638625e-06 | 2021 | Ordinary 0.2007008346, sphere 0.200702089. Source rule groups 673/2074, 466/2050. Destination 671/2021, 476/2046. |
| Forward log loss | fail | -9.15250594979433e-07 | 2021 | Ordinary 0.5903996939, sphere 0.5904006091. Source rule groups 673/2074, 466/2050. Destination 671/2021, 476/2046. |
| Reverse Brier loss | pass | 6.48849020987163e-06 | 2021 | Ordinary 0.1981506193, sphere 0.1981441308. Source rule groups 671/2021, 476/2046. Destination 673/2074, 466/2050. |
| Reverse log loss | pass | 1.83168865349748e-05 | 2021 | Ordinary 0.5849519968, sphere 0.5849336799. Source rule groups 671/2021, 476/2046. Destination 673/2074, 466/2050. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 23105

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss, Reverse log loss. Failed — Reverse Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 7.28834905983078e-07 | 2027 | Ordinary 0.1311467053, sphere 0.1311459765. Source rule groups 374/2068, 274/2056. Destination 351/2027, 282/2040. |
| Forward log loss | pass | 3.25766757514057e-06 | 2027 | Ordinary 0.4313436245, sphere 0.4313403669. Source rule groups 374/2068, 274/2056. Destination 351/2027, 282/2040. |
| Reverse Brier loss | fail | -1.05374095532573e-07 | 2027 | Ordinary 0.1321020713, sphere 0.1321021766. Source rule groups 351/2027, 282/2040. Destination 374/2068, 274/2056. |
| Reverse log loss | pass | 1.21309450595852e-07 | 2027 | Ordinary 0.4335965814, sphere 0.4335964601. Source rule groups 351/2027, 282/2040. Destination 374/2068, 274/2056. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 37 and UAD sphere coordinates (0.790123456790123, 0.197530864197531, -0.580246913580247).

## Phase 23110

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward log loss, Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.26258604532525e-06 | 2027 | Ordinary 0.2001782173, sphere 0.2001794799. Source rule groups 694/2068, 445/2056. Destination 682/2027, 465/2040. |
| Forward log loss | pass | 8.03566836404812e-07 | 2027 | Ordinary 0.5890961107, sphere 0.5890953072. Source rule groups 694/2068, 445/2056. Destination 682/2027, 465/2040. |
| Reverse Brier loss | pass | 9.26230700792896e-06 | 2027 | Ordinary 0.1974496964, sphere 0.1974404341. Source rule groups 682/2027, 465/2040. Destination 694/2068, 445/2056. |
| Reverse log loss | pass | 2.69577232905327e-05 | 2027 | Ordinary 0.5832125687, sphere 0.583185611. Source rule groups 682/2027, 465/2040. Destination 694/2068, 445/2056. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 13 and UAD sphere coordinates (0.197530864197531, 0.790123456790123, -0.580246913580247).

## Phase 23115

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.61429709996963e-08 | 2024 | Ordinary 0.1313636492, sphere 0.1313636031. Source rule groups 339/2071, 309/2053. Destination 336/2024, 297/2043. |
| Forward log loss | pass | 1.8688557751334e-07 | 2024 | Ordinary 0.4321674731, sphere 0.4321672862. Source rule groups 339/2071, 309/2053. Destination 336/2024, 297/2043. |
| Reverse Brier loss | fail | -9.09769507506653e-08 | 2024 | Ordinary 0.1323998415, sphere 0.1323999324. Source rule groups 336/2024, 297/2043. Destination 339/2071, 309/2053. |
| Reverse log loss | fail | -3.36081342922068e-07 | 2024 | Ordinary 0.4347282597, sphere 0.4347285957. Source rule groups 336/2024, 297/2043. Destination 339/2071, 309/2053. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23120

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -8.45657379400233e-08 | 2024 | Ordinary 0.2025268127, sphere 0.2025268972. Source rule groups 557/2071, 582/2053. Destination 569/2024, 578/2043. |
| Forward log loss | fail | -2.12309451019799e-07 | 2024 | Ordinary 0.5949554147, sphere 0.594955627. Source rule groups 557/2071, 582/2053. Destination 569/2024, 578/2043. |
| Reverse Brier loss | pass | 1.11796083501758e-09 | 2024 | Ordinary 0.1999369408, sphere 0.1999369397. Source rule groups 569/2024, 578/2043. Destination 557/2071, 582/2053. |
| Reverse log loss | pass | 2.76329514825591e-09 | 2024 | Ordinary 0.589388216, sphere 0.5893882132. Source rule groups 569/2024, 578/2043. Destination 557/2071, 582/2053. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 23125

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 5.63774767009528e-07 | 2013 | Ordinary 0.1312481651, sphere 0.1312476014. Source rule groups 384/2082, 264/2042. Destination 340/2013, 293/2054. |
| Forward log loss | pass | 2.07527880197178e-06 | 2013 | Ordinary 0.431725895, sphere 0.4317238197. Source rule groups 384/2082, 264/2042. Destination 340/2013, 293/2054. |
| Reverse Brier loss | fail | -9.34549974629384e-08 | 2013 | Ordinary 0.1321222054, sphere 0.1321222988. Source rule groups 340/2013, 293/2054. Destination 384/2082, 264/2042. |
| Reverse log loss | fail | -4.61239379467848e-08 | 2013 | Ordinary 0.4336728925, sphere 0.4336729386. Source rule groups 340/2013, 293/2054. Destination 384/2082, 264/2042. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23130

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.30260527980908e-07 | 2013 | Ordinary 0.202486604, sphere 0.2024869343. Source rule groups 604/2082, 535/2042. Destination 580/2013, 567/2054. |
| Forward log loss | fail | -8.29466620499986e-07 | 2013 | Ordinary 0.5948560465, sphere 0.594856876. Source rule groups 604/2082, 535/2042. Destination 580/2013, 567/2054. |
| Reverse Brier loss | pass | 5.66925075495828e-08 | 2013 | Ordinary 0.1998682603, sphere 0.1998682036. Source rule groups 580/2013, 567/2054. Destination 604/2082, 535/2042. |
| Reverse log loss | pass | 1.41678899945319e-07 | 2013 | Ordinary 0.5892183778, sphere 0.5892182361. Source rule groups 580/2013, 567/2054. Destination 604/2082, 535/2042. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 23135

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.38305661867566e-07 | 1999 | Ordinary 0.1313269066, sphere 0.1313267683. Source rule groups 352/2096, 296/2028. Destination 334/1999, 299/2068. |
| Forward log loss | pass | 5.72002839260843e-07 | 1999 | Ordinary 0.432028096, sphere 0.432027524. Source rule groups 352/2096, 296/2028. Destination 334/1999, 299/2068. |
| Reverse Brier loss | fail | -1.00023574395314e-07 | 1999 | Ordinary 0.1323488802, sphere 0.1323489802. Source rule groups 334/1999, 299/2068. Destination 352/2096, 296/2028. |
| Reverse log loss | fail | -3.30638303347452e-07 | 1999 | Ordinary 0.4345346376, sphere 0.4345349683. Source rule groups 334/1999, 299/2068. Destination 352/2096, 296/2028. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23140

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.30734855330328e-07 | 1999 | Ordinary 0.2025275301, sphere 0.2025276608. Source rule groups 597/2096, 542/2028. Destination 567/1999, 580/2068. |
| Forward log loss | fail | -3.28744743316456e-07 | 1999 | Ordinary 0.5949574245, sphere 0.5949577532. Source rule groups 597/2096, 542/2028. Destination 567/1999, 580/2068. |
| Reverse Brier loss | pass | 3.53494089555539e-09 | 1999 | Ordinary 0.1999302734, sphere 0.1999302699. Source rule groups 567/1999, 580/2068. Destination 597/2096, 542/2028. |
| Reverse log loss | pass | 8.74814343188035e-09 | 1999 | Ordinary 0.5893717424, sphere 0.5893717337. Source rule groups 567/1999, 580/2068. Destination 597/2096, 542/2028. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 23145

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.63739804606811e-07 | 2012 | Ordinary 0.131129364, sphere 0.1311291002. Source rule groups 353/2083, 295/2041. Destination 367/2012, 266/2055. |
| Forward log loss | pass | 1.24660509742691e-06 | 2012 | Ordinary 0.4312819635, sphere 0.4312807169. Source rule groups 353/2083, 295/2041. Destination 367/2012, 266/2055. |
| Reverse Brier loss | fail | -5.82644593571935e-07 | 2012 | Ordinary 0.1322858861, sphere 0.1322864687. Source rule groups 367/2012, 266/2055. Destination 353/2083, 295/2041. |
| Reverse log loss | fail | -2.33472263816425e-06 | 2012 | Ordinary 0.4342981551, sphere 0.4343004898. Source rule groups 367/2012, 266/2055. Destination 353/2083, 295/2041. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23150

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.64256033721821e-10 | 2012 | Ordinary 0.2025178143, sphere 0.2025178145. Source rule groups 576/2083, 563/2041. Destination 584/2012, 563/2055. |
| Forward log loss | fail | -6.60528187701459e-10 | 2012 | Ordinary 0.5949324895, sphere 0.5949324902. Source rule groups 576/2083, 563/2041. Destination 584/2012, 563/2055. |
| Reverse Brier loss | pass | 1.07396825682615e-07 | 2012 | Ordinary 0.1999581087, sphere 0.1999580013. Source rule groups 584/2012, 563/2055. Destination 576/2083, 563/2041. |
| Reverse log loss | pass | 2.63689817980861e-07 | 2012 | Ordinary 0.5894399552, sphere 0.5894396915. Source rule groups 584/2012, 563/2055. Destination 576/2083, 563/2041. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 23155

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.04070568829329e-09 | 2031 | Ordinary 0.1314152477, sphere 0.1314152467. Source rule groups 321/2059, 327/2065. Destination 307/2036, 326/2031. |
| Forward log loss | pass | 3.9736985923966e-09 | 2031 | Ordinary 0.4323625119, sphere 0.4323625079. Source rule groups 321/2059, 327/2065. Destination 307/2036, 326/2031. |
| Reverse Brier loss | fail | -2.06476264141831e-08 | 2031 | Ordinary 0.1324412536, sphere 0.1324412743. Source rule groups 307/2036, 326/2031. Destination 321/2059, 327/2065. |
| Reverse log loss | fail | -7.94029808015573e-08 | 2031 | Ordinary 0.4348851881, sphere 0.4348852675. Source rule groups 307/2036, 326/2031. Destination 321/2059, 327/2065. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23160

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -7.85842260708769e-09 | 2031 | Ordinary 0.2024918557, sphere 0.2024918635. Source rule groups 573/2059, 566/2065. Destination 603/2036, 544/2031. |
| Forward log loss | fail | -1.95547685821751e-08 | 2031 | Ordinary 0.5948676095, sphere 0.5948676291. Source rule groups 573/2059, 566/2065. Destination 603/2036, 544/2031. |
| Reverse Brier loss | pass | 3.06035545905026e-07 | 2031 | Ordinary 0.1999634324, sphere 0.1999631264. Source rule groups 603/2036, 544/2031. Destination 573/2059, 566/2065. |
| Reverse log loss | pass | 7.46380622196341e-07 | 2031 | Ordinary 0.5894520742, sphere 0.5894513279. Source rule groups 603/2036, 544/2031. Destination 573/2059, 566/2065. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 23165

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.042309375065e-09 | 1998 | Ordinary 0.1314053592, sphere 0.1314053531. Source rule groups 324/2026, 324/2098. Destination 335/2069, 298/1998. |
| Forward log loss | pass | 2.34282215849646e-08 | 1998 | Ordinary 0.4323251608, sphere 0.4323251374. Source rule groups 324/2026, 324/2098. Destination 335/2069, 298/1998. |
| Reverse Brier loss | fail | -3.9779798122197e-08 | 1998 | Ordinary 0.1324343092, sphere 0.132434349. Source rule groups 335/2069, 298/1998. Destination 324/2026, 324/2098. |
| Reverse log loss | fail | -1.52232091987781e-07 | 1998 | Ordinary 0.4348589099, sphere 0.4348590622. Source rule groups 335/2069, 298/1998. Destination 324/2026, 324/2098. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 23170

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.18514732416752e-06 | 1998 | Ordinary 0.1992973675, sphere 0.1992961824. Source rule groups 700/2026, 439/2098. Destination 714/2069, 433/1998. |
| Forward log loss | pass | 1.04710649834194e-05 | 1998 | Ordinary 0.5868952849, sphere 0.5868848139. Source rule groups 700/2026, 439/2098. Destination 714/2069, 433/1998. |
| Reverse Brier loss | pass | 1.53934466287642e-05 | 1998 | Ordinary 0.1965903339, sphere 0.1965749404. Source rule groups 714/2069, 433/1998. Destination 700/2026, 439/2098. |
| Reverse log loss | pass | 4.59140582383943e-05 | 1998 | Ordinary 0.5810650978, sphere 0.5810191837. Source rule groups 714/2069, 433/1998. Destination 700/2026, 439/2098. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).
