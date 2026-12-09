# Fault-tolerant follow-up questions · What the two-clue rule preserves

Every heading opens one four-test series. Score means largest within-rule rate discrepancy.

## Phase 22874

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [an even-count probe] and [a four-or-more threshold]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.176041573010064 | 1018 | Patterns 00,01,10,11 have 24/1027, 41/1026, 203/1018, 380/1053. Largest gap between 00 and 10. |
| Evaluation pattern gap | fail | 0.157994034161078 | 995 | Patterns 00,01,10,11 have 40/1020, 34/1022, 197/1030, 362/995. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.29286359530262 | 3072 | 3072/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 01 15/123 vs 10 56/135. |
| Worst one-label flip | fail | 0.158972507742291 | 995 | Patterns 00,01,10,11 have 40/1020, 34/1022, 197/1030, 362/995. Largest gap between 01 and 10. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22879

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [an even-count probe] and [a four-or-more threshold]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.296607510765328 | 1018 | Patterns 00,01,10,11 have 108/1027, 128/1026, 409/1018, 494/1053. Largest gap between 00 and 10. |
| Evaluation pattern gap | fail | 0.293262781904889 | 995 | Patterns 00,01,10,11 have 134/1020, 120/1022, 423/1030, 470/995. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.488721804511278 | 3072 | 3072/4067 cases covered, 3/3 merged pairs compared. Largest gap at 101, 01 0/112 vs 10 65/133. |
| Worst one-label flip | fail | 0.294241255486102 | 995 | Patterns 00,01,10,11 have 134/1020, 120/1022, 423/1030, 470/995. Largest gap between 01 and 10. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22884

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [an even-count probe] and [a central-band probe for counts two through five]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.215207505771416 | 1008 | Patterns 00,01,10,11 have 24/1011, 41/1042, 254/1063, 329/1008. Largest gap between 00 and 10. |
| Evaluation pattern gap | fail | 0.198103796327147 | 985 | Patterns 00,01,10,11 have 23/1036, 51/1006, 217/985, 342/1040. Largest gap between 00 and 10. |
| Largest matched evaluation gap | fail | 0.476958525345622 | 3027 | 3027/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 9/126 vs 10 68/124. |
| Worst one-label flip | fail | 0.199119024753543 | 985 | Patterns 00,01,10,11 have 23/1036, 51/1006, 217/985, 342/1040. Largest gap between 00 and 10. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22889

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [an even-count probe] and [a central-band probe for counts two through five]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.2941508388059 | 1008 | Patterns 00,01,10,11 have 121/1011, 115/1042, 430/1063, 473/1008. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.299248378182388 | 985 | Patterns 00,01,10,11 have 117/1036, 137/1006, 406/985, 487/1040. Largest gap between 00 and 10. |
| Largest matched evaluation gap | fail | 0.523041474654378 | 3027 | 3027/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 54/126 vs 10 118/124. |
| Worst one-label flip | fail | 0.300263606608784 | 985 | Patterns 00,01,10,11 have 117/1036, 137/1006, 406/985, 487/1040. Largest gap between 00 and 10. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22894

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [an even-count probe] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.129682997118156 | 1009 | Patterns 00,01,10,11 have 0/1044, 65/1009, 135/1041, 448/1030. Largest gap between 00 and 10. |
| Evaluation pattern gap | fail | 0.12909632571996 | 1003 | Patterns 00,01,10,11 have 0/1003, 74/1039, 130/1007, 429/1018. Largest gap between 00 and 10. |
| Largest matched evaluation gap | fail | 0.34375 | 3049 | 3049/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 0/112 vs 10 44/128. |
| Worst one-label flip | fail | 0.130089374379345 | 1003 | Patterns 00,01,10,11 have 0/1003, 74/1039, 130/1007, 429/1018. Largest gap between 00 and 10. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22899

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [an even-count probe] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.233894945490585 | 1009 | Patterns 00,01,10,11 have 0/1044, 236/1009, 230/1041, 673/1030. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.24446583253128 | 1003 | Patterns 00,01,10,11 have 0/1003, 254/1039, 222/1007, 671/1018. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.536585365853659 | 3049 | 3049/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 0/112 vs 01 66/123. |
| Worst one-label flip | fail | 0.245428296438884 | 1003 | Patterns 00,01,10,11 have 0/1003, 254/1039, 222/1007, 671/1018. Largest gap between 00 and 01. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22904

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [an even-count probe] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.20666713767604 | 1008 | Patterns 00,01,10,11 have 20/1008, 45/1045, 229/1011, 354/1060. Largest gap between 00 and 10. |
| Evaluation pattern gap | fail | 0.200613860779642 | 988 | Patterns 00,01,10,11 have 19/1039, 55/1003, 227/1037, 332/988. Largest gap between 00 and 10. |
| Largest matched evaluation gap | fail | 0.597467883075777 | 3079 | 3079/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 8/131 vs 10 81/123. |
| Worst one-label flip | fail | 0.201578180933933 | 988 | Patterns 00,01,10,11 have 19/1039, 55/1003, 227/1037, 332/988. Largest gap between 00 and 10. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22909

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [an even-count probe] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.225837320574163 | 1008 | Patterns 00,01,10,11 have 0/1008, 236/1045, 209/1011, 694/1060. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.253240279162512 | 988 | Patterns 00,01,10,11 have 0/1039, 254/1003, 211/1037, 682/988. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.544715447154472 | 3079 | 3079/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 0/131 vs 10 67/123. |
| Worst one-label flip | fail | 0.254237288135593 | 988 | Patterns 00,01,10,11 have 0/1039, 254/1003, 211/1037, 682/988. Largest gap between 00 and 01. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22914

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a four-or-more threshold] and [a central-band probe for counts two through five]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Failed — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0780413501426973 | 1012 | Patterns 00,01,10,11 have 98/1033, 129/1012, 180/1041, 241/1038. Largest gap between 00 and 10. |
| Evaluation pattern gap | pass | 0.0601999024579423 | 1007 | Patterns 00,01,10,11 have 90/1014, 147/1036, 150/1007, 246/1010. Largest gap between 00 and 10. |
| Largest matched evaluation gap | fail | 0.260387096774194 | 3057 | 3057/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 36/125 vs 10 68/124. |
| Worst one-label flip | pass | 0.0611929511173266 | 1007 | Patterns 00,01,10,11 have 90/1014, 147/1036, 150/1007, 246/1010. Largest gap between 00 and 10. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 37 and UAD sphere coordinates (0.790123456790123, 0.197530864197531, -0.580246913580247).

## Phase 22919

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a four-or-more threshold] and [a central-band probe for counts two through five]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Failed — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0606321831063846 | 1012 | Patterns 00,01,10,11 have 243/1033, 274/1012, 308/1041, 314/1038. Largest gap between 00 and 10. |
| Evaluation pattern gap | pass | 0.0478322786015094 | 1007 | Patterns 00,01,10,11 have 251/1014, 306/1036, 272/1007, 318/1010. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.135612903225806 | 3057 | 3057/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 102/125 vs 10 118/124. |
| Worst one-label flip | pass | 0.048818471895395 | 1007 | Patterns 00,01,10,11 have 251/1014, 306/1036, 272/1007, 318/1010. Largest gap between 00 and 01. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 37 and UAD sphere coordinates (0.790123456790123, 0.197530864197531, -0.580246913580247).

## Phase 22924

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a four-or-more threshold] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.130887311921795 | 1001 | Patterns 00,01,10,11 have 49/1044, 178/1001, 86/1041, 335/1038. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.154132635522277 | 1003 | Patterns 00,01,10,11 have 37/1003, 200/1047, 93/1007, 303/1010. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.339626844890003 | 3057 | 3057/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 10/133 vs 01 56/135. |
| Worst one-label flip | fail | 0.155129644495358 | 1003 | Patterns 00,01,10,11 have 37/1003, 200/1047, 93/1007, 303/1010. Largest gap between 00 and 01. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22929

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a four-or-more threshold] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.309056843539602 | 1001 | Patterns 00,01,10,11 have 106/1044, 411/1001, 124/1041, 498/1038. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.325071585625168 | 1003 | Patterns 00,01,10,11 have 106/1003, 451/1047, 116/1007, 474/1010. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.510791366906475 | 3057 | 3057/4067 cases covered, 3/3 merged pairs compared. Largest gap at 011, 01 71/139 vs 10 0/112. |
| Worst one-label flip | fail | 0.326068594598249 | 1003 | Patterns 00,01,10,11 have 106/1003, 451/1047, 116/1007, 474/1010. Largest gap between 00 and 01. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22934

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Failed — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.070432514440373 | 1001 | Patterns 00,01,10,11 have 90/1018, 137/1027, 159/1001, 262/1078. Largest gap between 00 and 10. |
| Evaluation pattern gap | pass | 0.0576797235472167 | 970 | Patterns 00,01,10,11 have 92/1029, 145/1021, 154/1047, 242/970. Largest gap between 00 and 10. |
| Largest matched evaluation gap | fail | 0.315253003276301 | 3097 | 3097/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 46/134 vs 10 81/123. |
| Worst one-label flip | pass | 0.0586515408455646 | 970 | Patterns 00,01,10,11 have 92/1029, 145/1021, 154/1047, 242/970. Largest gap between 00 and 10. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 37 and UAD sphere coordinates (0.790123456790123, 0.197530864197531, -0.580246913580247).

## Phase 22939

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.323453398706439 | 1001 | Patterns 00,01,10,11 have 92/1018, 425/1027, 117/1001, 505/1078. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.362126157304954 | 970 | Patterns 00,01,10,11 have 94/1029, 463/1021, 117/1047, 473/970. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.530624654505252 | 3097 | 3097/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 49/134 vs 01 121/135. |
| Worst one-label flip | fail | 0.363105589234434 | 970 | Patterns 00,01,10,11 have 94/1029, 463/1021, 117/1047, 473/970. Largest gap between 00 and 01. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22944

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.160050610065263 | 1015 | Patterns 00,01,10,11 have 59/1059, 219/1015, 76/1026, 294/1024. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.129362612727365 | 988 | Patterns 00,01,10,11 have 52/988, 188/1033, 78/1022, 315/1024. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.330995792426367 | 3043 | 3043/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 25/115 vs 01 68/124. |
| Worst one-label flip | fail | 0.130374758476353 | 988 | Patterns 00,01,10,11 have 52/988, 188/1033, 78/1022, 315/1024. Largest gap between 00 and 01. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22949

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.332540690399438 | 1015 | Patterns 00,01,10,11 have 109/1059, 442/1015, 121/1026, 467/1024. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.326094156009579 | 988 | Patterns 00,01,10,11 have 91/988, 432/1033, 131/1022, 493/1024. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.516830294530154 | 3043 | 3043/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 50/115 vs 01 118/124. |
| Worst one-label flip | fail | 0.327106301758566 | 988 | Patterns 00,01,10,11 have 91/988, 432/1033, 131/1022, 493/1024. Largest gap between 00 and 01. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22954

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Failed — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0693051989133266 | 1005 | Patterns 00,01,10,11 have 100/1014, 178/1060, 149/1005, 221/1045. Largest gap between 00 and 01. |
| Evaluation pattern gap | pass | 0.0844989829551912 | 988 | Patterns 00,01,10,11 have 80/1033, 160/988, 166/1043, 227/1003. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.358536585365854 | 3064 | 3064/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 39/130 vs 10 81/123. |
| Worst one-label flip | pass | 0.0855111287041791 | 988 | Patterns 00,01,10,11 have 80/1033, 160/988, 166/1043, 227/1003. Largest gap between 00 and 01. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 37 and UAD sphere coordinates (0.790123456790123, 0.197530864197531, -0.580246913580247).

## Phase 22959

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.33264113728555 | 1005 | Patterns 00,01,10,11 have 97/1014, 454/1060, 112/1005, 476/1045. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.341233230518399 | 988 | Patterns 00,01,10,11 have 95/1033, 428/988, 116/1043, 508/1003. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.566997518610422 | 3064 | 3064/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 50/130 vs 01 118/124. |
| Worst one-label flip | fail | 0.342245376267387 | 988 | Patterns 00,01,10,11 have 95/1033, 428/988, 116/1043, 508/1003. Largest gap between 00 and 01. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22964

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.185640911909939 | 1003 | Patterns 00,01,10,11 have 30/1003, 105/1082, 219/1016, 294/1023. Largest gap between 00 and 10. |
| Evaluation pattern gap | fail | 0.163225073509757 | 966 | Patterns 00,01,10,11 have 39/1044, 91/966, 207/1032, 296/1025. Largest gap between 00 and 10. |
| Largest matched evaluation gap | fail | 0.532610659439928 | 3042 | 3042/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 17/135 vs 10 81/123. |
| Worst one-label flip | fail | 0.164194065757819 | 966 | Patterns 00,01,10,11 have 39/1044, 91/966, 207/1032, 296/1025. Largest gap between 00 and 10. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22969

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: both [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.212569316081331 | 1003 | Patterns 00,01,10,11 have 0/1003, 230/1082, 209/1016, 700/1023. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.229813664596273 | 966 | Patterns 00,01,10,11 have 0/1044, 222/966, 211/1032, 714/1025. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.544715447154472 | 3042 | 3042/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 0/135 vs 10 67/123. |
| Worst one-label flip | fail | 0.230848861283644 | 966 | Patterns 00,01,10,11 have 0/1044, 222/966, 211/1032, 714/1025. Largest gap between 00 and 01. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22974

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [an even-count probe] and [a four-or-more threshold]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.320912680561803 | 1018 | Patterns 00,01,10,11 have 24/1027, 41/1026, 203/1018, 380/1053. Largest gap between 01 and 11. |
| Evaluation pattern gap | fail | 0.330550993716135 | 995 | Patterns 00,01,10,11 have 40/1020, 34/1022, 197/1030, 362/995. Largest gap between 01 and 11. |
| Largest matched evaluation gap | fail | 0.597467883075777 | 3047 | 3047/4067 cases covered, 3/3 merged pairs compared. Largest gap at 110, 01 8/131 vs 11 81/123. |
| Worst one-label flip | fail | 0.331556018841763 | 995 | Patterns 00,01,10,11 have 40/1020, 34/1022, 197/1030, 362/995. Largest gap between 01 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22979

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [an even-count probe] and [a four-or-more threshold]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.344379467186485 | 1018 | Patterns 00,01,10,11 have 108/1027, 128/1026, 409/1018, 494/1053. Largest gap between 01 and 11. |
| Evaluation pattern gap | fail | 0.354944979299629 | 995 | Patterns 00,01,10,11 have 134/1020, 120/1022, 423/1030, 470/995. Largest gap between 01 and 11. |
| Largest matched evaluation gap | fail | 0.544715447154472 | 3047 | 3047/4067 cases covered, 3/3 merged pairs compared. Largest gap at 110, 01 0/131 vs 11 67/123. |
| Worst one-label flip | fail | 0.355950004425257 | 995 | Patterns 00,01,10,11 have 134/1020, 120/1022, 423/1030, 470/995. Largest gap between 01 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22984

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [an even-count probe] and [a central-band probe for counts two through five]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.287041480059714 | 1008 | Patterns 00,01,10,11 have 24/1011, 41/1042, 254/1063, 329/1008. Largest gap between 01 and 11. |
| Evaluation pattern gap | fail | 0.278150328796452 | 985 | Patterns 00,01,10,11 have 23/1036, 51/1006, 217/985, 342/1040. Largest gap between 01 and 11. |
| Largest matched evaluation gap | fail | 0.597467883075777 | 3031 | 3031/4067 cases covered, 3/3 merged pairs compared. Largest gap at 110, 01 8/131 vs 11 81/123. |
| Worst one-label flip | fail | 0.27914436458174 | 985 | Patterns 00,01,10,11 have 23/1036, 51/1006, 217/985, 342/1040. Largest gap between 01 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22989

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [an even-count probe] and [a central-band probe for counts two through five]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.358881348444688 | 1008 | Patterns 00,01,10,11 have 121/1011, 115/1042, 430/1063, 473/1008. Largest gap between 01 and 11. |
| Evaluation pattern gap | fail | 0.332086328184738 | 985 | Patterns 00,01,10,11 have 117/1036, 137/1006, 406/985, 487/1040. Largest gap between 01 and 11. |
| Largest matched evaluation gap | fail | 0.544715447154472 | 3031 | 3031/4067 cases covered, 3/3 merged pairs compared. Largest gap at 110, 01 0/131 vs 11 67/123. |
| Worst one-label flip | fail | 0.333080363970026 | 985 | Patterns 00,01,10,11 have 117/1036, 137/1006, 406/985, 487/1040. Largest gap between 01 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22994

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [an even-count probe] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.370531238273019 | 1009 | Patterns 00,01,10,11 have 0/1044, 65/1009, 135/1041, 448/1030. Largest gap between 01 and 11. |
| Evaluation pattern gap | fail | 0.350192209147756 | 1003 | Patterns 00,01,10,11 have 0/1003, 74/1039, 130/1007, 429/1018. Largest gap between 01 and 11. |
| Largest matched evaluation gap | fail | 0.597467883075777 | 3064 | 3064/4067 cases covered, 3/3 merged pairs compared. Largest gap at 110, 01 8/131 vs 11 81/123. |
| Worst one-label flip | fail | 0.351174527418876 | 1003 | Patterns 00,01,10,11 have 0/1003, 74/1039, 130/1007, 429/1018. Largest gap between 01 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22999

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [an even-count probe] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.432456655754829 | 1009 | Patterns 00,01,10,11 have 0/1044, 236/1009, 230/1041, 673/1030. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.438678757538098 | 1003 | Patterns 00,01,10,11 have 0/1003, 254/1039, 222/1007, 671/1018. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 0.544715447154472 | 3064 | 3064/4067 cases covered, 3/3 merged pairs compared. Largest gap at 110, 10 0/135 vs 11 67/123. |
| Worst one-label flip | fail | 0.439671806197482 | 1003 | Patterns 00,01,10,11 have 0/1003, 254/1039, 222/1007, 671/1018. Largest gap between 10 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23004

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.290900063194006 | 1008 | Patterns 00,01,10,11 have 20/1008, 45/1045, 229/1011, 354/1060. Largest gap between 01 and 11. |
| Evaluation pattern gap | fail | 0.281196895144526 | 988 | Patterns 00,01,10,11 have 19/1039, 55/1003, 227/1037, 332/988. Largest gap between 01 and 11. |
| Largest matched evaluation gap | fail | 0.553048780487805 | 3028 | 3028/4067 cases covered, 3/3 merged pairs compared. Largest gap at 111, 01 15/123 vs 11 81/120. |
| Worst one-label flip | fail | 0.282209040893514 | 988 | Patterns 00,01,10,11 have 19/1039, 55/1003, 227/1037, 332/988. Largest gap between 01 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23009

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [an even-count probe] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.4479909672844 | 1008 | Patterns 00,01,10,11 have 0/1008, 236/1045, 209/1011, 694/1060. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.486811848254268 | 988 | Patterns 00,01,10,11 have 0/1039, 254/1003, 211/1037, 682/988. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 0.566997518610422 | 3028 | 3028/4067 cases covered, 3/3 merged pairs compared. Largest gap at 101, 10 50/130 vs 11 118/124. |
| Worst one-label flip | fail | 0.487823994003256 | 988 | Patterns 00,01,10,11 have 0/1039, 254/1003, 211/1037, 682/988. Largest gap between 10 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23014

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.104706908237946 | 1012 | Patterns 00,01,10,11 have 98/1033, 129/1012, 180/1041, 241/1038. Largest gap between 01 and 11. |
| Evaluation pattern gap | fail | 0.101672464543752 | 1007 | Patterns 00,01,10,11 have 90/1014, 147/1036, 150/1007, 246/1010. Largest gap between 01 and 11. |
| Largest matched evaluation gap | fail | 0.358536585365854 | 3053 | 3053/4067 cases covered, 3/3 merged pairs compared. Largest gap at 110, 10 39/130 vs 11 81/123. |
| Worst one-label flip | fail | 0.102662563553653 | 1007 | Patterns 00,01,10,11 have 90/1014, 147/1036, 150/1007, 246/1010. Largest gap between 01 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23019

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Failed — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0317538288133915 | 1012 | Patterns 00,01,10,11 have 243/1033, 274/1012, 308/1041, 314/1038. Largest gap between 01 and 11. |
| Evaluation pattern gap | pass | 0.0447422497959826 | 1007 | Patterns 00,01,10,11 have 251/1014, 306/1036, 272/1007, 318/1010. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 0.179043805363427 | 3053 | 3053/4067 cases covered, 3/3 merged pairs compared. Largest gap at 110, 01 49/134 vs 11 67/123. |
| Worst one-label flip | pass | 0.0457352984553669 | 1007 | Patterns 00,01,10,11 have 251/1014, 306/1036, 272/1007, 318/1010. Largest gap between 10 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 37 and UAD sphere coordinates (0.790123456790123, 0.197530864197531, -0.580246913580247).

## Phase 23024

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.240123158590284 | 1001 | Patterns 00,01,10,11 have 49/1044, 178/1001, 86/1041, 335/1038. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.207646474677259 | 1003 | Patterns 00,01,10,11 have 37/1003, 200/1047, 93/1007, 303/1010. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 0.532610659439928 | 3064 | 3064/4067 cases covered, 3/3 merged pairs compared. Largest gap at 110, 10 17/135 vs 11 81/123. |
| Worst one-label flip | fail | 0.208639523336643 | 1003 | Patterns 00,01,10,11 have 37/1003, 200/1047, 93/1007, 303/1010. Largest gap between 10 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23029

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a four-or-more threshold] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.360652551737158 | 1001 | Patterns 00,01,10,11 have 106/1044, 411/1001, 124/1041, 498/1038. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.354113286204489 | 1003 | Patterns 00,01,10,11 have 106/1003, 451/1047, 116/1007, 474/1010. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 0.544715447154472 | 3064 | 3064/4067 cases covered, 3/3 merged pairs compared. Largest gap at 110, 10 0/135 vs 11 67/123. |
| Worst one-label flip | fail | 0.355106334863874 | 1003 | Patterns 00,01,10,11 have 106/1003, 451/1047, 116/1007, 474/1010. Largest gap between 10 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23034

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.109644424291802 | 1001 | Patterns 00,01,10,11 have 90/1018, 137/1027, 159/1001, 262/1078. Largest gap between 01 and 11. |
| Evaluation pattern gap | fail | 0.107466906307744 | 970 | Patterns 00,01,10,11 have 92/1029, 145/1021, 154/1047, 242/970. Largest gap between 01 and 11. |
| Largest matched evaluation gap | fail | 0.268562030075188 | 3038 | 3038/4067 cases covered, 3/3 merged pairs compared. Largest gap at 110, 01 10/133 vs 11 44/128. |
| Worst one-label flip | fail | 0.108497834142795 | 970 | Patterns 00,01,10,11 have 92/1029, 145/1021, 154/1047, 242/970. Largest gap between 01 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23039

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.351576994434137 | 1001 | Patterns 00,01,10,11 have 92/1018, 425/1027, 117/1001, 505/1078. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.375881014976516 | 970 | Patterns 00,01,10,11 have 94/1029, 463/1021, 117/1047, 473/970. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 0.566997518610422 | 3038 | 3038/4067 cases covered, 3/3 merged pairs compared. Largest gap at 101, 10 50/130 vs 11 118/124. |
| Worst one-label flip | fail | 0.376911942811568 | 970 | Patterns 00,01,10,11 have 94/1029, 463/1021, 117/1047, 473/970. Largest gap between 10 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23044

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.213035300925926 | 1015 | Patterns 00,01,10,11 have 59/1059, 219/1015, 76/1026, 294/1024. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.231296248165362 | 988 | Patterns 00,01,10,11 have 52/988, 188/1033, 78/1022, 315/1024. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 0.532610659439928 | 3079 | 3079/4067 cases covered, 3/3 merged pairs compared. Largest gap at 110, 10 17/135 vs 11 81/123. |
| Worst one-label flip | fail | 0.232274721746575 | 988 | Patterns 00,01,10,11 have 52/988, 188/1033, 78/1022, 315/1024. Largest gap between 10 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23049

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.338120964303119 | 1015 | Patterns 00,01,10,11 have 109/1059, 442/1015, 121/1026, 467/1024. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.353265273361057 | 988 | Patterns 00,01,10,11 have 91/988, 432/1033, 131/1022, 493/1024. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 0.544715447154472 | 3079 | 3079/4067 cases covered, 3/3 merged pairs compared. Largest gap at 110, 10 0/135 vs 11 67/123. |
| Worst one-label flip | fail | 0.35424374694227 | 988 | Patterns 00,01,10,11 have 91/988, 432/1033, 131/1022, 493/1024. Largest gap between 10 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23054

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Failed — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0632245471208551 | 1005 | Patterns 00,01,10,11 have 100/1014, 178/1060, 149/1005, 221/1045. Largest gap between 10 and 11. |
| Evaluation pattern gap | pass | 0.0671647569276829 | 988 | Patterns 00,01,10,11 have 80/1033, 160/988, 166/1043, 227/1003. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 0.217824074074074 | 3034 | 3034/4067 cases covered, 3/3 merged pairs compared. Largest gap at 110, 10 17/135 vs 11 44/128. |
| Worst one-label flip | pass | 0.0681617659007637 | 988 | Patterns 00,01,10,11 have 80/1033, 160/988, 166/1043, 227/1003. Largest gap between 10 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 37 and UAD sphere coordinates (0.790123456790123, 0.197530864197531, -0.580246913580247).

## Phase 23059

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.344059606274846 | 1005 | Patterns 00,01,10,11 have 97/1014, 454/1060, 112/1005, 476/1045. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.395262916906041 | 988 | Patterns 00,01,10,11 have 95/1033, 428/988, 116/1043, 508/1003. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 0.536585365853659 | 3034 | 3034/4067 cases covered, 3/3 merged pairs compared. Largest gap at 011, 10 0/131 vs 11 66/123. |
| Worst one-label flip | fail | 0.396259925879122 | 988 | Patterns 00,01,10,11 have 95/1033, 428/988, 116/1043, 508/1003. Largest gap between 10 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23064

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.190347515462297 | 1003 | Patterns 00,01,10,11 have 30/1003, 105/1082, 219/1016, 294/1023. Largest gap between 01 and 11. |
| Evaluation pattern gap | fail | 0.194577589254153 | 966 | Patterns 00,01,10,11 have 39/1044, 91/966, 207/1032, 296/1025. Largest gap between 01 and 11. |
| Largest matched evaluation gap | fail | 0.339626844890003 | 3023 | 3023/4067 cases covered, 3/3 merged pairs compared. Largest gap at 101, 01 10/133 vs 11 56/135. |
| Worst one-label flip | fail | 0.195612785941524 | 966 | Patterns 00,01,10,11 have 39/1044, 91/966, 207/1032, 296/1025. Largest gap between 01 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23069

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: at least one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.478553313167232 | 1003 | Patterns 00,01,10,11 have 0/1003, 230/1082, 209/1016, 700/1023. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.492128001512573 | 966 | Patterns 00,01,10,11 have 0/1044, 222/966, 211/1032, 714/1025. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 0.566997518610422 | 3023 | 3023/4067 cases covered, 3/3 merged pairs compared. Largest gap at 110, 10 50/130 vs 11 118/124. |
| Worst one-label flip | fail | 0.493103611268671 | 966 | Patterns 00,01,10,11 have 0/1044, 222/966, 211/1032, 714/1025. Largest gap between 10 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23074

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [an even-count probe] and [a four-or-more threshold]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.337504658179764 | 1018 | Patterns 00,01,10,11 have 24/1027, 41/1026, 203/1018, 380/1053. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.324603409202877 | 995 | Patterns 00,01,10,11 have 40/1020, 34/1022, 197/1030, 362/995. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.599713055954089 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 110, 00 7/119 vs 11 81/123. |
| Worst one-label flip | fail | 0.325608434328505 | 995 | Patterns 00,01,10,11 have 40/1020, 34/1022, 197/1030, 362/995. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23079

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [an even-count probe] and [a four-or-more threshold]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.363975140346448 | 1018 | Patterns 00,01,10,11 have 108/1027, 128/1026, 409/1018, 494/1053. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.340989260025618 | 995 | Patterns 00,01,10,11 have 134/1020, 120/1022, 423/1030, 470/995. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.544715447154472 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 110, 00 0/119 vs 11 67/123. |
| Worst one-label flip | fail | 0.341994285151246 | 995 | Patterns 00,01,10,11 have 134/1020, 120/1022, 423/1030, 470/995. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23084

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.302650016485328 | 1008 | Patterns 00,01,10,11 have 24/1011, 41/1042, 254/1063, 329/1008. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.306645381645382 | 985 | Patterns 00,01,10,11 have 23/1036, 51/1006, 217/985, 342/1040. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.643498991380891 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 110, 00 2/133 vs 11 81/123. |
| Worst one-label flip | fail | 0.307610632610633 | 985 | Patterns 00,01,10,11 have 23/1036, 51/1006, 217/985, 342/1040. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23089

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [an even-count probe] and [a central-band probe for counts two through five]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.349562550044746 | 1008 | Patterns 00,01,10,11 have 121/1011, 115/1042, 430/1063, 473/1008. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.355334867834868 | 985 | Patterns 00,01,10,11 have 117/1036, 137/1006, 406/985, 487/1040. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.563095238095238 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 111, 00 54/126 vs 11 119/120. |
| Worst one-label flip | fail | 0.356300118800119 | 985 | Patterns 00,01,10,11 have 117/1036, 137/1006, 406/985, 487/1040. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23094

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [an even-count probe] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.43495145631068 | 1009 | Patterns 00,01,10,11 have 0/1044, 65/1009, 135/1041, 448/1030. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.421414538310413 | 1003 | Patterns 00,01,10,11 have 0/1003, 74/1039, 130/1007, 429/1018. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.675 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 111, 00 0/112 vs 11 81/120. |
| Worst one-label flip | fail | 0.422396856581532 | 1003 | Patterns 00,01,10,11 have 0/1003, 74/1039, 130/1007, 429/1018. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23099

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [an even-count probe] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.653398058252427 | 1009 | Patterns 00,01,10,11 have 0/1044, 236/1009, 230/1041, 673/1030. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.659135559921415 | 1003 | Patterns 00,01,10,11 have 0/1003, 254/1039, 222/1007, 671/1018. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.991666666666667 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 111, 00 0/112 vs 11 119/120. |
| Worst one-label flip | fail | 0.660117878192534 | 1003 | Patterns 00,01,10,11 have 0/1003, 254/1039, 222/1007, 671/1018. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23104

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.314120994309674 | 1008 | Patterns 00,01,10,11 have 20/1008, 45/1045, 229/1011, 354/1060. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.317745574419502 | 988 | Patterns 00,01,10,11 have 19/1039, 55/1003, 227/1037, 332/988. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.613931297709924 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 111, 00 8/131 vs 11 81/120. |
| Worst one-label flip | fail | 0.31875772016849 | 988 | Patterns 00,01,10,11 have 19/1039, 55/1003, 227/1037, 332/988. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23109

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [an even-count probe] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.654716981132075 | 1008 | Patterns 00,01,10,11 have 0/1008, 236/1045, 209/1011, 694/1060. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.690283400809717 | 988 | Patterns 00,01,10,11 have 0/1039, 254/1003, 211/1037, 682/988. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.991666666666667 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 111, 00 0/131 vs 11 119/120. |
| Worst one-label flip | fail | 0.691295546558704 | 988 | Patterns 00,01,10,11 have 0/1039, 254/1003, 211/1037, 682/988. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23114

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.137307951287661 | 1012 | Patterns 00,01,10,11 have 98/1033, 129/1012, 180/1041, 241/1038. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.154806959985939 | 1007 | Patterns 00,01,10,11 have 90/1014, 147/1036, 150/1007, 246/1010. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.485308238909161 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 110, 00 22/127 vs 11 81/123. |
| Worst one-label flip | fail | 0.15579705899584 | 1007 | Patterns 00,01,10,11 have 90/1014, 147/1036, 150/1007, 246/1010. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23119

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a four-or-more threshold] and [a central-band probe for counts two through five]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Failed — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0672676436739802 | 1012 | Patterns 00,01,10,11 have 243/1033, 274/1012, 308/1041, 314/1038. Largest gap between 00 and 11. |
| Evaluation pattern gap | pass | 0.0673169683832289 | 1007 | Patterns 00,01,10,11 have 251/1014, 306/1036, 272/1007, 318/1010. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.190384738493054 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 110, 00 45/127 vs 11 67/123. |
| Worst one-label flip | pass | 0.0683070673931298 | 1007 | Patterns 00,01,10,11 have 251/1014, 306/1036, 272/1007, 318/1010. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 37 and UAD sphere coordinates (0.790123456790123, 0.197530864197531, -0.580246913580247).

## Phase 23124

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.275801164928133 | 1001 | Patterns 00,01,10,11 have 49/1044, 178/1001, 86/1041, 335/1038. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.263110667996012 | 1003 | Patterns 00,01,10,11 have 37/1003, 200/1047, 93/1007, 303/1010. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.605506282335551 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 110, 00 7/132 vs 11 81/123. |
| Worst one-label flip | fail | 0.264107676969093 | 1003 | Patterns 00,01,10,11 have 37/1003, 200/1047, 93/1007, 303/1010. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23129

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a four-or-more threshold] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.378236219077359 | 1001 | Patterns 00,01,10,11 have 106/1044, 411/1001, 124/1041, 498/1038. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.363623979546509 | 1003 | Patterns 00,01,10,11 have 106/1003, 451/1047, 116/1007, 474/1010. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.571983273596177 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 101, 00 41/108 vs 11 118/124. |
| Worst one-label flip | fail | 0.36462098851959 | 1003 | Patterns 00,01,10,11 have 106/1003, 451/1047, 116/1007, 474/1010. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23134

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.154634027213314 | 1001 | Patterns 00,01,10,11 have 90/1018, 137/1027, 159/1001, 262/1078. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.160077344634466 | 970 | Patterns 00,01,10,11 have 92/1029, 145/1021, 154/1047, 242/970. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.375158750317501 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 101, 00 22/127 vs 11 68/124. |
| Worst one-label flip | fail | 0.161108272469518 | 970 | Patterns 00,01,10,11 have 92/1029, 145/1021, 154/1047, 242/970. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23139

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a four-or-more threshold] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.378086830374229 | 1001 | Patterns 00,01,10,11 have 92/1018, 425/1027, 117/1001, 505/1078. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.396278039934678 | 970 | Patterns 00,01,10,11 have 94/1029, 463/1021, 117/1047, 473/970. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.625995024875622 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 111, 00 49/134 vs 11 119/120. |
| Worst one-label flip | fail | 0.397308967769729 | 970 | Patterns 00,01,10,11 have 94/1029, 463/1021, 117/1047, 473/970. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23144

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.231396438267233 | 1015 | Patterns 00,01,10,11 have 59/1059, 219/1015, 76/1026, 294/1024. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.254985608552632 | 988 | Patterns 00,01,10,11 have 52/988, 188/1033, 78/1022, 315/1024. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.60020325203252 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 110, 00 7/120 vs 11 81/123. |
| Worst one-label flip | fail | 0.255997754301619 | 988 | Patterns 00,01,10,11 have 52/988, 188/1033, 78/1022, 315/1024. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23149

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a central-band probe for counts two through five] and [a divisibility-by-three probe]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.353127397603872 | 1015 | Patterns 00,01,10,11 have 109/1059, 442/1015, 121/1026, 467/1024. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.389340049342105 | 988 | Patterns 00,01,10,11 have 91/988, 432/1033, 131/1022, 493/1024. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.556884057971014 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 111, 00 50/115 vs 11 119/120. |
| Worst one-label flip | fail | 0.390352195091093 | 988 | Patterns 00,01,10,11 have 91/988, 432/1033, 131/1022, 493/1024. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23154

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.112863924199957 | 1005 | Patterns 00,01,10,11 have 100/1014, 178/1060, 149/1005, 221/1045. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.148876700006467 | 988 | Patterns 00,01,10,11 have 80/1033, 160/988, 166/1043, 227/1003. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.375 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 111, 00 39/130 vs 11 81/120. |
| Worst one-label flip | fail | 0.149873708979547 | 988 | Patterns 00,01,10,11 have 80/1033, 160/988, 166/1043, 227/1003. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23159

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a central-band probe for counts two through five] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.359841642837594 | 1005 | Patterns 00,01,10,11 have 97/1014, 454/1060, 112/1005, 476/1045. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.414515408276622 | 988 | Patterns 00,01,10,11 have 95/1033, 428/988, 116/1043, 508/1003. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.607051282051282 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 111, 00 50/130 vs 11 119/120. |
| Worst one-label flip | fail | 0.415512417249703 | 988 | Patterns 00,01,10,11 have 95/1033, 428/988, 116/1043, 508/1003. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23164

Fault-tolerant follow-up questions. Outcome: exact recovery of the count despite one marked erasure. Rule: exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.25747976013309 | 1003 | Patterns 00,01,10,11 have 30/1003, 105/1082, 219/1016, 294/1023. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.251424165965798 | 966 | Patterns 00,01,10,11 have 39/1044, 91/966, 207/1032, 296/1025. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.549074074074074 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 111, 00 17/135 vs 11 81/120. |
| Worst one-label flip | fail | 0.252399775721895 | 966 | Patterns 00,01,10,11 have 39/1044, 91/966, 207/1032, 296/1025. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? exact recovery of the count despite one marked erasure. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 23169

Fault-tolerant follow-up questions. Outcome: recognition of any replacement despite one incorrect reply. Rule: exactly one of [a divisibility-by-three probe] and [an endpoint probe for zero or seven]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.684261974584555 | 1003 | Patterns 00,01,10,11 have 0/1003, 230/1082, 209/1016, 700/1023. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.696585365853658 | 966 | Patterns 00,01,10,11 have 0/1044, 222/966, 211/1032, 714/1025. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.991666666666667 | 4067 | 4067/4067 cases covered, 2/2 merged pairs compared. Largest gap at 111, 00 0/135 vs 11 119/120. |
| Worst one-label flip | fail | 0.697560975609756 | 966 | Patterns 00,01,10,11 have 0/1044, 222/966, 211/1032, 714/1025. Largest gap between 00 and 11. |

**Who** supplied the observations? Fault-tolerant follow-up questions. **What** was tested? recognition of any replacement despite one incorrect reply. **Where** can the source be traced? `reproducibility/distinct_questions/panels.py`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? All nonempty panels of 13 distinct yes/no probes on counts zero through seven. Split complete panels by hash. Corruptions are bounded adversarially. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).
