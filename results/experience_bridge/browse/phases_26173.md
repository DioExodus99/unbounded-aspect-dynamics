# Ion hydration and experience · individual phases

## Phase 26173

NaCl D3, water P1, a reported intensity above log(10), and sodium cone-water replacement. Do existing recordings identify whether local hydration exchange predicts this report at fixed dose?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [26174](#phase-26174) / [26175](#phase-26175)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Human local hydration column | fail | 0 | 68 | Human records with an observed cone-replacement value at this dose and carrier. |
| Shared trial links | fail | 0 | 0 | Intersection of source-qualified observed trial keys; the archive supplies no crosswalk. |
| Within-dose joint variation recorded | fail | 0 | 0 | Distinct observed replacement states on the same human rating records. |
| Exclude independent joint table | fail | 0 | 68 | Exact product joint checked against both feasible marginal bounds. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People with measured ratings and simulated sodium ions with tracked water identities. |
| What | What is being tested? | NaCl D3, water P1, a reported intensity above log(10), and sodium cone-water replacement. Do existing recordings identify whether local hydration exchange predicts this report at fixed dose? |
| Where | Where does the comparison apply? | Audit both source records at the stated human dose and carrier. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Human records with an observed cone-replacement value at this dose and carrier. Score 0. |
| When | When are the measurements or partitions defined? | Human rating at the named dose; molecular frames were generated in a different study. |
| How | How was the proposition tested? | Check which data columns and joint observations actually exist. |
| If | If concentration is held fixed, is a personal hydration measurement left? | Fail. Exact product joint checked against both feasible marginal bounds. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 26174, 26175. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26174

NaCl D3, water P1, a reported intensity above log(10), and sodium cone-water replacement. Do separate molecular and human event rates force the association to be positive in a hypothetical common population?

[Parent 26173](#phase-26173) · Follow [26176](#phase-26176)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Late sodium; all people | fail | -0.920642450529 | 68 | Hypothetical risk-difference range [-0.9206425, 0.4011635]. Marginals 498/715 and 19/68. |
| Early sodium; all people | fail | -0.816477820636 | 68 | Hypothetical risk-difference range [-0.8164778, 0.4247774]. Marginals 469/713 and 19/68. |
| Odd people | fail | -0.775277853077 | 34 | Hypothetical risk-difference range [-0.7752779, 0.3378219]. Marginals 498/715 and 4/17. |
| Even people | fail | -0.971237892747 | 34 | Hypothetical risk-difference range [-0.9712379, 0.4645051]. Marginals 498/715 and 11/34. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | A hypothetical population assigned the two observed marginal rates. |
| What | What is being tested? | NaCl D3, water P1, a reported intensity above log(10), and sodium cone-water replacement. Do separate molecular and human event rates force the association to be positive in a hypothetical common population? |
| Where | Where does the comparison apply? | Compare the lowest feasible conditional risk difference under four source margins. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Hypothetical risk-difference range [-0.9206425, 0.4011635]. Marginals 498/715 and 19/68. Score -0.920642450529. |
| When | When are the measurements or partitions defined? | Human rating at the named dose; molecular frames were generated in a different study. |
| How | How was the proposition tested? | Apply exact binary joint-probability bounds and translate them into risk differences. |
| If | If we use the even-numbered participants, must the association still be positive? | Fail. Hypothetical risk-difference range [-0.9712379, 0.4645051]. Marginals 498/715 and 11/34. Score -0.971237892747. |
| Can | Can all four conditions be affirmed? | No. Follow 26176. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26175

NaCl D3, water P1, a reported intensity above log(10), and sodium cone-water replacement. Can opposing pairings produce the same two marginals while reversing the inferred relation?

[Parent 26173](#phase-26173) · Follow [26177](#phase-26177)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| All three margins conserved | pass | 1 | 3 | Replacement marginal 498/715; report marginal 19/68. |
| Negative witness | pass | -0.920642450529 | 1 | Joint lower endpoint 0. |
| Positive witness | pass | 0.401163477439 | 1 | Joint upper endpoint 19/68. |
| Zero witness | pass | 0 | 1 | Independent joint probability 4731/24310. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Three constructed joint distributions with the same two marginal rates. |
| What | What is being tested? | NaCl D3, water P1, a reported intensity above log(10), and sodium cone-water replacement. Can opposing pairings produce the same two marginals while reversing the inferred relation? |
| Where | Where does the comparison apply? | Use the exact lower, upper and independent joint-frequency tables. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Replacement marginal 498/715; report marginal 19/68. Score 1. |
| When | When are the measurements or partitions defined? | Human rating at the named dose; molecular frames were generated in a different study. |
| How | How was the proposition tested? | Build the extremal couplings and the product distribution using rational arithmetic. |
| If | If the two quantities are independent, do the observed margins change? | Pass. Independent joint probability 4731/24310. Score 0. |
| Can | Can all four conditions be affirmed? | Yes. Follow 26177. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26176

NaCl D3, water P1, a reported intensity above log(10), and sodium cone-water replacement. In a blinded synthetic paired study with a real hydration effect, can a conditional test recover it?

[Parent 26174](#phase-26174)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Absolute mean bias | pass | 0.00145686178159 | 512 | Mean adjusted difference 0.2414569, truth 0.24. |
| Detection rate | pass | 1 | 512 | Two-sided clustered t interval excludes zero. |
| 95% interval coverage | pass | 0.951171875 | 512 | Fraction of intervals containing the generating coefficient. |
| Positive detection in first half | pass | 1 | 256 | Lower interval endpoint above zero. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | 32 synthetic people per replicate in a known-effect model. |
| What | What is being tested? | NaCl D3, water P1, a reported intensity above log(10), and sodium cone-water replacement. In a blinded synthetic paired study with a real hydration effect, can a conditional test recover it? |
| Where | Where does the comparison apply? | Paired synthetic local exposure and report, conditional on person and nuisance stratum. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Mean adjusted difference 0.2414569, truth 0.24. Score 0.00145686178159. |
| When | When are the measurements or partitions defined? | 512 repeated synthetic experiments, with 16 observations per person per nuisance stratum. |
| How | How was the proposition tested? | Estimate a within-person/stratum effect and assess clustered interval coverage and detection. |
| If | If we evaluate only the first half of replicates, is the planted effect detected? | Pass. Lower interval endpoint above zero. Score 1. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26177

NaCl D3, water P1, a reported intensity above log(10), and sodium cone-water replacement. In a synthetic common-cause control, does a conditional test avoid attributing the report to hydration?

[Parent 26175](#phase-26175)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Absolute mean bias | pass | 0.00431848443186 | 512 | Mean adjusted difference -0.004318484, truth 0. |
| False-positive rate | pass | 0.048828125 | 512 | Two-sided clustered t interval excludes zero. |
| 95% interval coverage | pass | 0.951171875 | 512 | Fraction of intervals containing the generating coefficient. |
| Bias reduction over naive model | pass | 0.173194949171 | 512 | Naive mean 0.1775134; within-stratum mean -0.004318484. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | 32 synthetic people per replicate in a zero-effect model. |
| What | What is being tested? | NaCl D3, water P1, a reported intensity above log(10), and sodium cone-water replacement. In a synthetic common-cause control, does a conditional test avoid attributing the report to hydration? |
| Where | Where does the comparison apply? | Paired synthetic exposure and report sharing a nuisance cause. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Mean adjusted difference -0.004318484, truth 0. Score 0.00431848443186. |
| When | When are the measurements or partitions defined? | 512 repeated synthetic experiments, with 16 observations per person per nuisance stratum. |
| How | How was the proposition tested? | Compare the naive difference with a within-person/stratum estimate under known zero effect. |
| If | If a common cause drives both variables, does adjustment reduce the apparent effect? | Pass. Naive mean 0.1775134; within-stratum mean -0.004318484. Score 0.173194949171. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26178

NaCl D3, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. Do existing recordings identify whether local hydration exchange predicts this report at fixed dose?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [26179](#phase-26179) / [26180](#phase-26180)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Human local hydration column | fail | 0 | 68 | Human records with an observed cone-replacement value at this dose and carrier. |
| Shared trial links | fail | 0 | 0 | Intersection of source-qualified observed trial keys; the archive supplies no crosswalk. |
| Within-dose joint variation recorded | fail | 0 | 0 | Distinct observed replacement states on the same human rating records. |
| Exclude independent joint table | fail | 0 | 68 | Exact product joint checked against both feasible marginal bounds. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People with measured ratings and simulated sodium ions with tracked water identities. |
| What | What is being tested? | NaCl D3, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. Do existing recordings identify whether local hydration exchange predicts this report at fixed dose? |
| Where | Where does the comparison apply? | Audit both source records at the stated human dose and carrier. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Human records with an observed cone-replacement value at this dose and carrier. Score 0. |
| When | When are the measurements or partitions defined? | Human rating at the named dose; molecular frames were generated in a different study. |
| How | How was the proposition tested? | Check which data columns and joint observations actually exist. |
| If | If concentration is held fixed, is a personal hydration measurement left? | Fail. Exact product joint checked against both feasible marginal bounds. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 26179, 26180. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26179

NaCl D3, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. Do separate molecular and human event rates force the association to be positive in a hypothetical common population?

[Parent 26178](#phase-26178) · Follow [26181](#phase-26181)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Late sodium; all people | fail | -0.971237892747 | 68 | Hypothetical risk-difference range [-0.9712379, 0.4645051]. Marginals 498/715 and 11/34. |
| Early sodium; all people | fail | -0.945395371263 | 68 | Hypothetical risk-difference range [-0.9453954, 0.4918475]. Marginals 469/713 and 11/34. |
| Odd people | fail | -0.969097316346 | 34 | Hypothetical risk-difference range [-0.9690973, 0.4222773]. Marginals 498/715 and 5/17. |
| Even people | fail | -0.92901015828 | 34 | Hypothetical risk-difference range [-0.9290102, 0.5067328]. Marginals 498/715 and 6/17. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | A hypothetical population assigned the two observed marginal rates. |
| What | What is being tested? | NaCl D3, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. Do separate molecular and human event rates force the association to be positive in a hypothetical common population? |
| Where | Where does the comparison apply? | Compare the lowest feasible conditional risk difference under four source margins. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Hypothetical risk-difference range [-0.9712379, 0.4645051]. Marginals 498/715 and 11/34. Score -0.971237892747. |
| When | When are the measurements or partitions defined? | Human rating at the named dose; molecular frames were generated in a different study. |
| How | How was the proposition tested? | Apply exact binary joint-probability bounds and translate them into risk differences. |
| If | If we use the even-numbered participants, must the association still be positive? | Fail. Hypothetical risk-difference range [-0.9290102, 0.5067328]. Marginals 498/715 and 6/17. Score -0.92901015828. |
| Can | Can all four conditions be affirmed? | No. Follow 26181. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26180

NaCl D3, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. Can opposing pairings produce the same two marginals while reversing the inferred relation?

[Parent 26178](#phase-26178) · Follow [26182](#phase-26182)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| All three margins conserved | pass | 1 | 3 | Replacement marginal 498/715; report marginal 11/34. |
| Negative witness | pass | -0.971237892747 | 1 | Joint lower endpoint 487/24310. |
| Positive witness | pass | 0.46450507914 | 1 | Joint upper endpoint 11/34. |
| Zero witness | pass | 0 | 1 | Independent joint probability 249/1105. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Three constructed joint distributions with the same two marginal rates. |
| What | What is being tested? | NaCl D3, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. Can opposing pairings produce the same two marginals while reversing the inferred relation? |
| Where | Where does the comparison apply? | Use the exact lower, upper and independent joint-frequency tables. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Replacement marginal 498/715; report marginal 11/34. Score 1. |
| When | When are the measurements or partitions defined? | Human rating at the named dose; molecular frames were generated in a different study. |
| How | How was the proposition tested? | Build the extremal couplings and the product distribution using rational arithmetic. |
| If | If the two quantities are independent, do the observed margins change? | Pass. Independent joint probability 249/1105. Score 0. |
| Can | Can all four conditions be affirmed? | Yes. Follow 26182. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26181

NaCl D3, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. In a blinded synthetic paired study with a real hydration effect, can a conditional test recover it?

[Parent 26179](#phase-26179)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Absolute mean bias | pass | 0.00112884488717 | 512 | Mean adjusted difference 0.2388712, truth 0.24. |
| Detection rate | pass | 1 | 512 | Two-sided clustered t interval excludes zero. |
| 95% interval coverage | pass | 0.962890625 | 512 | Fraction of intervals containing the generating coefficient. |
| Positive detection in first half | pass | 1 | 256 | Lower interval endpoint above zero. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | 32 synthetic people per replicate in a known-effect model. |
| What | What is being tested? | NaCl D3, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. In a blinded synthetic paired study with a real hydration effect, can a conditional test recover it? |
| Where | Where does the comparison apply? | Paired synthetic local exposure and report, conditional on person and nuisance stratum. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Mean adjusted difference 0.2388712, truth 0.24. Score 0.00112884488717. |
| When | When are the measurements or partitions defined? | 512 repeated synthetic experiments, with 16 observations per person per nuisance stratum. |
| How | How was the proposition tested? | Estimate a within-person/stratum effect and assess clustered interval coverage and detection. |
| If | If we evaluate only the first half of replicates, is the planted effect detected? | Pass. Lower interval endpoint above zero. Score 1. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26182

NaCl D3, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. In a synthetic common-cause control, does a conditional test avoid attributing the report to hydration?

[Parent 26180](#phase-26180)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Absolute mean bias | pass | 0.00161480649748 | 512 | Mean adjusted difference -0.001614806, truth 0. |
| False-positive rate | pass | 0.06640625 | 512 | Two-sided clustered t interval excludes zero. |
| 95% interval coverage | pass | 0.93359375 | 512 | Fraction of intervals containing the generating coefficient. |
| Bias reduction over naive model | pass | 0.176989336086 | 512 | Naive mean 0.1786041; within-stratum mean -0.001614806. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | 32 synthetic people per replicate in a zero-effect model. |
| What | What is being tested? | NaCl D3, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. In a synthetic common-cause control, does a conditional test avoid attributing the report to hydration? |
| Where | Where does the comparison apply? | Paired synthetic exposure and report sharing a nuisance cause. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Mean adjusted difference -0.001614806, truth 0. Score 0.00161480649748. |
| When | When are the measurements or partitions defined? | 512 repeated synthetic experiments, with 16 observations per person per nuisance stratum. |
| How | How was the proposition tested? | Compare the naive difference with a within-person/stratum estimate under known zero effect. |
| If | If a common cause drives both variables, does adjustment reduce the apparent effect? | Pass. Naive mean 0.1786041; within-stratum mean -0.001614806. Score 0.176989336086. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26183

NaCl D6, water P1, a reported intensity above log(10), and sodium cone-water replacement. Do existing recordings identify whether local hydration exchange predicts this report at fixed dose?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [26184](#phase-26184) / [26185](#phase-26185)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Human local hydration column | fail | 0 | 68 | Human records with an observed cone-replacement value at this dose and carrier. |
| Shared trial links | fail | 0 | 0 | Intersection of source-qualified observed trial keys; the archive supplies no crosswalk. |
| Within-dose joint variation recorded | fail | 0 | 0 | Distinct observed replacement states on the same human rating records. |
| Exclude independent joint table | fail | 0 | 68 | Exact product joint checked against both feasible marginal bounds. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People with measured ratings and simulated sodium ions with tracked water identities. |
| What | What is being tested? | NaCl D6, water P1, a reported intensity above log(10), and sodium cone-water replacement. Do existing recordings identify whether local hydration exchange predicts this report at fixed dose? |
| Where | Where does the comparison apply? | Audit both source records at the stated human dose and carrier. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Human records with an observed cone-replacement value at this dose and carrier. Score 0. |
| When | When are the measurements or partitions defined? | Human rating at the named dose; molecular frames were generated in a different study. |
| How | How was the proposition tested? | Check which data columns and joint observations actually exist. |
| If | If concentration is held fixed, is a personal hydration measurement left? | Fail. Exact product joint checked against both feasible marginal bounds. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 26184, 26185. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26184

NaCl D6, water P1, a reported intensity above log(10), and sodium cone-water replacement. Do separate molecular and human event rates force the association to be positive in a hypothetical common population?

[Parent 26183](#phase-26183) · Follow [26186](#phase-26186)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Late sodium; all people | fail | -0.147797070635 | 68 | Hypothetical risk-difference range [-0.1477971, 0.3391841]. Marginals 498/715 and 61/68. |
| Early sodium; all people | fail | -0.156496927129 | 68 | Hypothetical risk-difference range [-0.1564969, 0.3008076]. Marginals 469/713 and 61/68. |
| Odd people | fail | -0.211138672336 | 34 | Hypothetical risk-difference range [-0.2111387, 0.4845487]. Marginals 498/715 and 29/34. |
| Even people | fail | -0.0844554689346 | 34 | Hypothetical risk-difference range [-0.08445547, 0.1938195]. Marginals 498/715 and 16/17. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | A hypothetical population assigned the two observed marginal rates. |
| What | What is being tested? | NaCl D6, water P1, a reported intensity above log(10), and sodium cone-water replacement. Do separate molecular and human event rates force the association to be positive in a hypothetical common population? |
| Where | Where does the comparison apply? | Compare the lowest feasible conditional risk difference under four source margins. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Hypothetical risk-difference range [-0.1477971, 0.3391841]. Marginals 498/715 and 61/68. Score -0.147797070635. |
| When | When are the measurements or partitions defined? | Human rating at the named dose; molecular frames were generated in a different study. |
| How | How was the proposition tested? | Apply exact binary joint-probability bounds and translate them into risk differences. |
| If | If we use the even-numbered participants, must the association still be positive? | Fail. Hypothetical risk-difference range [-0.08445547, 0.1938195]. Marginals 498/715 and 16/17. Score -0.0844554689346. |
| Can | Can all four conditions be affirmed? | No. Follow 26186. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26185

NaCl D6, water P1, a reported intensity above log(10), and sodium cone-water replacement. Can opposing pairings produce the same two marginals while reversing the inferred relation?

[Parent 26183](#phase-26183) · Follow [26187](#phase-26187)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| All three margins conserved | pass | 1 | 3 | Replacement marginal 498/715; report marginal 61/68. |
| Negative witness | pass | -0.147797070635 | 1 | Joint lower endpoint 28859/48620. |
| Positive witness | pass | 0.339184060721 | 1 | Joint upper endpoint 498/715. |
| Zero witness | pass | 0 | 1 | Independent joint probability 15189/24310. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Three constructed joint distributions with the same two marginal rates. |
| What | What is being tested? | NaCl D6, water P1, a reported intensity above log(10), and sodium cone-water replacement. Can opposing pairings produce the same two marginals while reversing the inferred relation? |
| Where | Where does the comparison apply? | Use the exact lower, upper and independent joint-frequency tables. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Replacement marginal 498/715; report marginal 61/68. Score 1. |
| When | When are the measurements or partitions defined? | Human rating at the named dose; molecular frames were generated in a different study. |
| How | How was the proposition tested? | Build the extremal couplings and the product distribution using rational arithmetic. |
| If | If the two quantities are independent, do the observed margins change? | Pass. Independent joint probability 15189/24310. Score 0. |
| Can | Can all four conditions be affirmed? | Yes. Follow 26187. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26186

NaCl D6, water P1, a reported intensity above log(10), and sodium cone-water replacement. In a blinded synthetic paired study with a real hydration effect, can a conditional test recover it?

[Parent 26184](#phase-26184)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Absolute mean bias | pass | 0.00134178188241 | 512 | Mean adjusted difference 0.2386582, truth 0.24. |
| Detection rate | pass | 1 | 512 | Two-sided clustered t interval excludes zero. |
| 95% interval coverage | pass | 0.9375 | 512 | Fraction of intervals containing the generating coefficient. |
| Positive detection in first half | pass | 1 | 256 | Lower interval endpoint above zero. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | 32 synthetic people per replicate in a known-effect model. |
| What | What is being tested? | NaCl D6, water P1, a reported intensity above log(10), and sodium cone-water replacement. In a blinded synthetic paired study with a real hydration effect, can a conditional test recover it? |
| Where | Where does the comparison apply? | Paired synthetic local exposure and report, conditional on person and nuisance stratum. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Mean adjusted difference 0.2386582, truth 0.24. Score 0.00134178188241. |
| When | When are the measurements or partitions defined? | 512 repeated synthetic experiments, with 16 observations per person per nuisance stratum. |
| How | How was the proposition tested? | Estimate a within-person/stratum effect and assess clustered interval coverage and detection. |
| If | If we evaluate only the first half of replicates, is the planted effect detected? | Pass. Lower interval endpoint above zero. Score 1. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26187

NaCl D6, water P1, a reported intensity above log(10), and sodium cone-water replacement. In a synthetic common-cause control, does a conditional test avoid attributing the report to hydration?

[Parent 26185](#phase-26185)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Absolute mean bias | pass | 0.00019288343814 | 512 | Mean adjusted difference 0.0001928834, truth 0. |
| False-positive rate | pass | 0.060546875 | 512 | Two-sided clustered t interval excludes zero. |
| 95% interval coverage | pass | 0.939453125 | 512 | Fraction of intervals containing the generating coefficient. |
| Bias reduction over naive model | pass | 0.179062649757 | 512 | Naive mean 0.1792555; within-stratum mean 0.0001928834. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | 32 synthetic people per replicate in a zero-effect model. |
| What | What is being tested? | NaCl D6, water P1, a reported intensity above log(10), and sodium cone-water replacement. In a synthetic common-cause control, does a conditional test avoid attributing the report to hydration? |
| Where | Where does the comparison apply? | Paired synthetic exposure and report sharing a nuisance cause. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Mean adjusted difference 0.0001928834, truth 0. Score 0.00019288343814. |
| When | When are the measurements or partitions defined? | 512 repeated synthetic experiments, with 16 observations per person per nuisance stratum. |
| How | How was the proposition tested? | Compare the naive difference with a within-person/stratum estimate under known zero effect. |
| If | If a common cause drives both variables, does adjustment reduce the apparent effect? | Pass. Naive mean 0.1792555; within-stratum mean 0.0001928834. Score 0.179062649757. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26188

NaCl D6, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. Do existing recordings identify whether local hydration exchange predicts this report at fixed dose?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [26189](#phase-26189) / [26190](#phase-26190)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Human local hydration column | fail | 0 | 68 | Human records with an observed cone-replacement value at this dose and carrier. |
| Shared trial links | fail | 0 | 0 | Intersection of source-qualified observed trial keys; the archive supplies no crosswalk. |
| Within-dose joint variation recorded | fail | 0 | 0 | Distinct observed replacement states on the same human rating records. |
| Exclude independent joint table | fail | 0 | 68 | Exact product joint checked against both feasible marginal bounds. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | People with measured ratings and simulated sodium ions with tracked water identities. |
| What | What is being tested? | NaCl D6, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. Do existing recordings identify whether local hydration exchange predicts this report at fixed dose? |
| Where | Where does the comparison apply? | Audit both source records at the stated human dose and carrier. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Human records with an observed cone-replacement value at this dose and carrier. Score 0. |
| When | When are the measurements or partitions defined? | Human rating at the named dose; molecular frames were generated in a different study. |
| How | How was the proposition tested? | Check which data columns and joint observations actually exist. |
| If | If concentration is held fixed, is a personal hydration measurement left? | Fail. Exact product joint checked against both feasible marginal bounds. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 26189, 26190. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26189

NaCl D6, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. Do separate molecular and human event rates force the association to be positive in a hypothetical common population?

[Parent 26188](#phase-26188) · Follow [26191](#phase-26191)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Late sodium; all people | fail | -0.126683203402 | 68 | Hypothetical risk-difference range [-0.1266832, 0.2907292]. Marginals 498/715 and 31/34. |
| Early sodium; all people | fail | -0.134140223253 | 68 | Hypothetical risk-difference range [-0.1341402, 0.2578351]. Marginals 469/713 and 31/34. |
| Odd people | fail | -0.168910937869 | 34 | Hypothetical risk-difference range [-0.1689109, 0.3876389]. Marginals 498/715 and 15/17. |
| Even people | fail | -0.0844554689346 | 34 | Hypothetical risk-difference range [-0.08445547, 0.1938195]. Marginals 498/715 and 16/17. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | A hypothetical population assigned the two observed marginal rates. |
| What | What is being tested? | NaCl D6, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. Do separate molecular and human event rates force the association to be positive in a hypothetical common population? |
| Where | Where does the comparison apply? | Compare the lowest feasible conditional risk difference under four source margins. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Hypothetical risk-difference range [-0.1266832, 0.2907292]. Marginals 498/715 and 31/34. Score -0.126683203402. |
| When | When are the measurements or partitions defined? | Human rating at the named dose; molecular frames were generated in a different study. |
| How | How was the proposition tested? | Apply exact binary joint-probability bounds and translate them into risk differences. |
| If | If we use the even-numbered participants, must the association still be positive? | Fail. Hypothetical risk-difference range [-0.08445547, 0.1938195]. Marginals 498/715 and 16/17. Score -0.0844554689346. |
| Can | Can all four conditions be affirmed? | No. Follow 26191. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26190

NaCl D6, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. Can opposing pairings produce the same two marginals while reversing the inferred relation?

[Parent 26188](#phase-26188) · Follow [26192](#phase-26192)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| All three margins conserved | pass | 1 | 3 | Replacement marginal 498/715; report marginal 31/34. |
| Negative witness | pass | -0.126683203402 | 1 | Joint lower endpoint 14787/24310. |
| Positive witness | pass | 0.290729194904 | 1 | Joint upper endpoint 498/715. |
| Zero witness | pass | 0 | 1 | Independent joint probability 7719/12155. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Three constructed joint distributions with the same two marginal rates. |
| What | What is being tested? | NaCl D6, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. Can opposing pairings produce the same two marginals while reversing the inferred relation? |
| Where | Where does the comparison apply? | Use the exact lower, upper and independent joint-frequency tables. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Replacement marginal 498/715; report marginal 31/34. Score 1. |
| When | When are the measurements or partitions defined? | Human rating at the named dose; molecular frames were generated in a different study. |
| How | How was the proposition tested? | Build the extremal couplings and the product distribution using rational arithmetic. |
| If | If the two quantities are independent, do the observed margins change? | Pass. Independent joint probability 7719/12155. Score 0. |
| Can | Can all four conditions be affirmed? | Yes. Follow 26192. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26191

NaCl D6, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. In a blinded synthetic paired study with a real hydration effect, can a conditional test recover it?

[Parent 26189](#phase-26189)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Absolute mean bias | pass | 0.00208507782364 | 512 | Mean adjusted difference 0.2420851, truth 0.24. |
| Detection rate | pass | 1 | 512 | Two-sided clustered t interval excludes zero. |
| 95% interval coverage | pass | 0.931640625 | 512 | Fraction of intervals containing the generating coefficient. |
| Positive detection in first half | pass | 1 | 256 | Lower interval endpoint above zero. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | 32 synthetic people per replicate in a known-effect model. |
| What | What is being tested? | NaCl D6, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. In a blinded synthetic paired study with a real hydration effect, can a conditional test recover it? |
| Where | Where does the comparison apply? | Paired synthetic local exposure and report, conditional on person and nuisance stratum. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Mean adjusted difference 0.2420851, truth 0.24. Score 0.00208507782364. |
| When | When are the measurements or partitions defined? | 512 repeated synthetic experiments, with 16 observations per person per nuisance stratum. |
| How | How was the proposition tested? | Estimate a within-person/stratum effect and assess clustered interval coverage and detection. |
| If | If we evaluate only the first half of replicates, is the planted effect detected? | Pass. Lower interval endpoint above zero. Score 1. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26192

NaCl D6, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. In a synthetic common-cause control, does a conditional test avoid attributing the report to hydration?

[Parent 26190](#phase-26190)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Absolute mean bias | pass | 0.000934146210386 | 512 | Mean adjusted difference -0.0009341462, truth 0. |
| False-positive rate | pass | 0.052734375 | 512 | Two-sided clustered t interval excludes zero. |
| 95% interval coverage | pass | 0.947265625 | 512 | Fraction of intervals containing the generating coefficient. |
| Bias reduction over naive model | pass | 0.178780785866 | 512 | Naive mean 0.1797149; within-stratum mean -0.0009341462. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | 32 synthetic people per replicate in a zero-effect model. |
| What | What is being tested? | NaCl D6, pungent P1, a reported intensity above log(10), and sodium cone-water replacement. In a synthetic common-cause control, does a conditional test avoid attributing the report to hydration? |
| Where | Where does the comparison apply? | Paired synthetic exposure and report sharing a nuisance cause. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Mean adjusted difference -0.0009341462, truth 0. Score 0.000934146210386. |
| When | When are the measurements or partitions defined? | 512 repeated synthetic experiments, with 16 observations per person per nuisance stratum. |
| How | How was the proposition tested? | Compare the naive difference with a within-person/stratum estimate under known zero effect. |
| If | If a common cause drives both variables, does adjustment reduce the apparent effect? | Pass. Naive mean 0.1797149; within-stratum mean -0.0009341462. Score 0.178780785866. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26193

water P1, higher D2 minus lower D1. Is the within-person rating contrast positive by four descriptive checks?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [26194](#phase-26194) / [26195](#phase-26195)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Paired mean | pass | 0.457090233438 | 68 | Paired people 68; criterion > 0. |
| Paired median | pass | 0.405465108108 | 68 | Paired people 68; criterion > 0. |
| Fraction strictly positive | pass | 0.882352941176 | 68 | Paired people 68; criterion > 0.5. |
| Worst leave-one-person mean | pass | 0.445214520975 | 68 | Paired people 68; criterion > 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D2 minus lower D1. Is the within-person rating contrast positive by four descriptive checks? |
| Where | Where does the comparison apply? | water P1, higher D2 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Paired people 68; criterion > 0. Score 0.457090233438. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Pair ratings within person, then test the mean, median, majority and single-person omission. |
| If | If any one person is left out, is the mean still positive? | Pass. Paired people 68; criterion > 0. Score 0.445214520975. |
| Can | Can all four conditions be affirmed? | Yes. Follow 26194, 26195. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26194

water P1, higher D2 minus lower D1. Does the effect exceed 0.10 reported log units across participant groups and robust summaries?

[Parent 26193](#phase-26193) · Follow [26196](#phase-26196)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd-person mean | pass | 0.432311585577 | 34 | Paired people 34; criterion > 0.1. |
| Even-person mean | pass | 0.481868881299 | 34 | Paired people 34; criterion > 0.1. |
| 10% trimmed mean | pass | 0.439950251671 | 68 | Paired people 68; criterion > 0.1. |
| Pooled median | pass | 0.405465108108 | 68 | Paired people 68; criterion > 0.1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D2 minus lower D1. Does the effect exceed 0.10 reported log units across participant groups and robust summaries? |
| Where | Where does the comparison apply? | water P1, higher D2 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Paired people 34; criterion > 0.1. Score 0.432311585577. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Compare a prespecified size threshold with the two ID halves and two robust summaries. |
| If | If the median is used, does the 0.10-unit threshold still hold? | Pass. Paired people 68; criterion > 0.1. Score 0.405465108108. |
| Can | Can all four conditions be affirmed? | Yes. Follow 26196. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26195

water P1, higher D2 minus lower D1. Are there meaningful within-person contrasts in both directions?

[Parent 26193](#phase-26193) · Follow [26197](#phase-26197)

**Conclusion** · Passed: All ±0.10, Odd ±0.10, All ±0.25. Failed: Even ±0.10. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| All ±0.10 | pass | 1 | 68 | 56 above +0.1; 1 below −0.1. |
| Odd ±0.10 | pass | 1 | 34 | 30 above +0.1; 1 below −0.1. |
| Even ±0.10 | fail | 0 | 34 | 26 above +0.1; 0 below −0.1. |
| All ±0.25 | pass | 1 | 68 | 52 above +0.25; 1 below −0.25. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D2 minus lower D1. Are there meaningful within-person contrasts in both directions? |
| Where | Where does the comparison apply? | water P1, higher D2 minus lower D1. |
| Why | Why was this conclusion reached? | Passed: All ±0.10, Odd ±0.10, All ±0.25. Failed: Even ±0.10. Pass. 56 above +0.1; 1 below −0.1. Score 1. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Count participants whose signed contrasts exceed positive and negative cutoffs. |
| If | If the cutoff is raised to ±0.25, are both directions still observed? | Pass. 52 above +0.25; 1 below −0.25. Score 1. |
| Can | Can all four conditions be affirmed? | No. Follow 26197. |

Decision code 37. UAD sphere (0.79012345679, 0.197530864198, -0.58024691358).

## Phase 26196

water P1, higher D2 minus lower D1. Does a separate water recognition threshold improve prediction of whose contrast is positive?

[Parent 26194](#phase-26194)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even ordinary | pass | 0.00156209706105 | 34 | Baseline 0.10392557, candidate 0.10236347; minimum fitted bin 17. |
| Odd to even sphere | pass | 0.00174374899104 | 34 | Baseline 0.10392557, candidate 0.10218182; minimum fitted bin 17. |
| Even to odd ordinary | pass | 0.00429499338798 | 34 | Baseline 0.10392557, candidate 0.099630577; minimum fitted bin 15. |
| Even to odd sphere | pass | 0.00430002425896 | 34 | Baseline 0.10392557, candidate 0.099625546; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D2 minus lower D1. Does a separate water recognition threshold improve prediction of whose contrast is positive? |
| Where | Where does the comparison apply? | water P1, higher D2 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Baseline 0.10392557, candidate 0.10236347; minimum fitted bin 17. Score 0.00156209706105. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Use a separately recorded water recognition threshold to predict the sign in held-out participants. |
| If | If the groups are reversed and spherical pooling is used, does prediction improve? | Pass. Baseline 0.10392557, candidate 0.099625546; minimum fitted bin 15. Score 0.00430002425896. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26197

water P1, higher D2 minus lower D1. Can ratings from other people forecast the contrast better than predicting zero?

[Parent 26195](#phase-26195)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even squared | pass | 0.229741693205 | 34 | Baseline error 0.36377492, candidate 0.13403322. |
| Odd to even absolute | pass | 0.190697692699 | 34 | Baseline error 0.48186888, candidate 0.29117119. |
| Even to odd squared | pass | 0.184437381465 | 34 | Baseline error 0.28241794, candidate 0.097980556. |
| Even to odd absolute | pass | 0.200470037639 | 34 | Baseline error 0.44923406, candidate 0.24876402. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D2 minus lower D1. Can ratings from other people forecast the contrast better than predicting zero? |
| Where | Where does the comparison apply? | water P1, higher D2 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Baseline error 0.36377492, candidate 0.13403322. Score 0.229741693205. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Transfer a mean or median between disjoint groups and compare errors with a zero-contrast forecast. |
| If | If we reverse transfer and use absolute error, is forecasting better than zero? | Pass. Baseline error 0.44923406, candidate 0.24876402. Score 0.200470037639. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26198

water P1, higher D3 minus lower D1. Is the within-person rating contrast positive by four descriptive checks?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [26199](#phase-26199) / [26200](#phase-26200)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Paired mean | pass | 0.833862958717 | 68 | Paired people 68; criterion > 0. |
| Paired median | pass | 0.756117792239 | 68 | Paired people 68; criterion > 0. |
| Fraction strictly positive | pass | 1 | 68 | Paired people 68; criterion > 0.5. |
| Worst leave-one-person mean | pass | 0.819565995873 | 68 | Paired people 68; criterion > 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D3 minus lower D1. Is the within-person rating contrast positive by four descriptive checks? |
| Where | Where does the comparison apply? | water P1, higher D3 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Paired people 68; criterion > 0. Score 0.833862958717. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Pair ratings within person, then test the mean, median, majority and single-person omission. |
| If | If any one person is left out, is the mean still positive? | Pass. Paired people 68; criterion > 0. Score 0.819565995873. |
| Can | Can all four conditions be affirmed? | Yes. Follow 26199, 26200. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26199

water P1, higher D3 minus lower D1. Does the effect exceed 0.10 reported log units across participant groups and robust summaries?

[Parent 26198](#phase-26198) · Follow [26201](#phase-26201)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd-person mean | pass | 0.80912558225 | 34 | Paired people 34; criterion > 0.1. |
| Even-person mean | pass | 0.858600335183 | 34 | Paired people 34; criterion > 0.1. |
| 10% trimmed mean | pass | 0.819731421535 | 68 | Paired people 68; criterion > 0.1. |
| Pooled median | pass | 0.756117792239 | 68 | Paired people 68; criterion > 0.1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D3 minus lower D1. Does the effect exceed 0.10 reported log units across participant groups and robust summaries? |
| Where | Where does the comparison apply? | water P1, higher D3 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Paired people 34; criterion > 0.1. Score 0.80912558225. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Compare a prespecified size threshold with the two ID halves and two robust summaries. |
| If | If the median is used, does the 0.10-unit threshold still hold? | Pass. Paired people 68; criterion > 0.1. Score 0.756117792239. |
| Can | Can all four conditions be affirmed? | Yes. Follow 26201. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26200

water P1, higher D3 minus lower D1. Are there meaningful within-person contrasts in both directions?

[Parent 26198](#phase-26198) · Follow [26202](#phase-26202)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| All ±0.10 | fail | 0 | 68 | 68 above +0.1; 0 below −0.1. |
| Odd ±0.10 | fail | 0 | 34 | 34 above +0.1; 0 below −0.1. |
| Even ±0.10 | fail | 0 | 34 | 34 above +0.1; 0 below −0.1. |
| All ±0.25 | fail | 0 | 68 | 62 above +0.25; 0 below −0.25. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D3 minus lower D1. Are there meaningful within-person contrasts in both directions? |
| Where | Where does the comparison apply? | water P1, higher D3 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 68 above +0.1; 0 below −0.1. Score 0. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Count participants whose signed contrasts exceed positive and negative cutoffs. |
| If | If the cutoff is raised to ±0.25, are both directions still observed? | Fail. 62 above +0.25; 0 below −0.25. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 26202. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26201

water P1, higher D3 minus lower D1. Does a separate water recognition threshold improve prediction of whose contrast is positive?

[Parent 26199](#phase-26199)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even ordinary | fail | -0.000238252708491 | 34 | Baseline 0.00020408163, candidate 0.00044233434; minimum fitted bin 17. |
| Odd to even sphere | fail | -0.000215665580039 | 34 | Baseline 0.00020408163, candidate 0.00041974721; minimum fitted bin 17. |
| Even to odd ordinary | fail | -0.000248026945153 | 34 | Baseline 0.00020408163, candidate 0.00045210858; minimum fitted bin 15. |
| Even to odd sphere | fail | -0.000223005625263 | 34 | Baseline 0.00020408163, candidate 0.00042708726; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D3 minus lower D1. Does a separate water recognition threshold improve prediction of whose contrast is positive? |
| Where | Where does the comparison apply? | water P1, higher D3 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Baseline 0.00020408163, candidate 0.00044233434; minimum fitted bin 17. Score -0.000238252708491. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Use a separately recorded water recognition threshold to predict the sign in held-out participants. |
| If | If the groups are reversed and spherical pooling is used, does prediction improve? | Fail. Baseline 0.00020408163, candidate 0.00042708726; minimum fitted bin 15. Score -0.000223005625263. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26202

water P1, higher D3 minus lower D1. Can ratings from other people forecast the contrast better than predicting zero?

[Parent 26200](#phase-26200)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even squared | pass | 0.734746784398 | 34 | Baseline error 0.93766887, candidate 0.20292208. |
| Odd to even absolute | pass | 0.477778597231 | 34 | Baseline error 0.85860034, candidate 0.38082174. |
| Even to odd squared | pass | 0.652236456674 | 34 | Baseline error 0.78521783, candidate 0.13298137. |
| Even to odd absolute | pass | 0.494012323172 | 34 | Baseline error 0.80912558, candidate 0.31511326. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D3 minus lower D1. Can ratings from other people forecast the contrast better than predicting zero? |
| Where | Where does the comparison apply? | water P1, higher D3 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Baseline error 0.93766887, candidate 0.20292208. Score 0.734746784398. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Transfer a mean or median between disjoint groups and compare errors with a zero-contrast forecast. |
| If | If we reverse transfer and use absolute error, is forecasting better than zero? | Pass. Baseline error 0.80912558, candidate 0.31511326. Score 0.494012323172. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26203

water P1, higher D4 minus lower D1. Is the within-person rating contrast positive by four descriptive checks?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [26204](#phase-26204) / [26205](#phase-26205)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Paired mean | pass | 1.1923185595 | 68 | Paired people 68; criterion > 0. |
| Paired median | pass | 1.09861228867 | 68 | Paired people 68; criterion > 0. |
| Fraction strictly positive | pass | 1 | 68 | Paired people 68; criterion > 0.5. |
| Worst leave-one-person mean | pass | 1.16670061417 | 68 | Paired people 68; criterion > 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D4 minus lower D1. Is the within-person rating contrast positive by four descriptive checks? |
| Where | Where does the comparison apply? | water P1, higher D4 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Paired people 68; criterion > 0. Score 1.1923185595. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Pair ratings within person, then test the mean, median, majority and single-person omission. |
| If | If any one person is left out, is the mean still positive? | Pass. Paired people 68; criterion > 0. Score 1.16670061417. |
| Can | Can all four conditions be affirmed? | Yes. Follow 26204, 26205. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26204

water P1, higher D4 minus lower D1. Does the effect exceed 0.10 reported log units across participant groups and robust summaries?

[Parent 26203](#phase-26203) · Follow [26206](#phase-26206)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd-person mean | pass | 1.16174995049 | 34 | Paired people 34; criterion > 0.1. |
| Even-person mean | pass | 1.22288716851 | 34 | Paired people 34; criterion > 0.1. |
| 10% trimmed mean | pass | 1.16138667851 | 68 | Paired people 68; criterion > 0.1. |
| Pooled median | pass | 1.09861228867 | 68 | Paired people 68; criterion > 0.1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D4 minus lower D1. Does the effect exceed 0.10 reported log units across participant groups and robust summaries? |
| Where | Where does the comparison apply? | water P1, higher D4 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Paired people 34; criterion > 0.1. Score 1.16174995049. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Compare a prespecified size threshold with the two ID halves and two robust summaries. |
| If | If the median is used, does the 0.10-unit threshold still hold? | Pass. Paired people 68; criterion > 0.1. Score 1.09861228867. |
| Can | Can all four conditions be affirmed? | Yes. Follow 26206. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26205

water P1, higher D4 minus lower D1. Are there meaningful within-person contrasts in both directions?

[Parent 26203](#phase-26203) · Follow [26207](#phase-26207)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| All ±0.10 | fail | 0 | 68 | 68 above +0.1; 0 below −0.1. |
| Odd ±0.10 | fail | 0 | 34 | 34 above +0.1; 0 below −0.1. |
| Even ±0.10 | fail | 0 | 34 | 34 above +0.1; 0 below −0.1. |
| All ±0.25 | fail | 0 | 68 | 68 above +0.25; 0 below −0.25. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D4 minus lower D1. Are there meaningful within-person contrasts in both directions? |
| Where | Where does the comparison apply? | water P1, higher D4 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 68 above +0.1; 0 below −0.1. Score 0. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Count participants whose signed contrasts exceed positive and negative cutoffs. |
| If | If the cutoff is raised to ±0.25, are both directions still observed? | Fail. 68 above +0.25; 0 below −0.25. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 26207. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26206

water P1, higher D4 minus lower D1. Does a separate water recognition threshold improve prediction of whose contrast is positive?

[Parent 26204](#phase-26204)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even ordinary | fail | -0.000238252708491 | 34 | Baseline 0.00020408163, candidate 0.00044233434; minimum fitted bin 17. |
| Odd to even sphere | fail | -0.000215665580039 | 34 | Baseline 0.00020408163, candidate 0.00041974721; minimum fitted bin 17. |
| Even to odd ordinary | fail | -0.000248026945153 | 34 | Baseline 0.00020408163, candidate 0.00045210858; minimum fitted bin 15. |
| Even to odd sphere | fail | -0.000223005625263 | 34 | Baseline 0.00020408163, candidate 0.00042708726; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D4 minus lower D1. Does a separate water recognition threshold improve prediction of whose contrast is positive? |
| Where | Where does the comparison apply? | water P1, higher D4 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Baseline 0.00020408163, candidate 0.00044233434; minimum fitted bin 17. Score -0.000238252708491. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Use a separately recorded water recognition threshold to predict the sign in held-out participants. |
| If | If the groups are reversed and spherical pooling is used, does prediction improve? | Fail. Baseline 0.00020408163, candidate 0.00042708726; minimum fitted bin 15. Score -0.000223005625263. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26207

water P1, higher D4 minus lower D1. Can ratings from other people forecast the contrast better than predicting zero?

[Parent 26205](#phase-26205)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even squared | pass | 1.49171526748 | 34 | Baseline error 1.728889, candidate 0.23717371. |
| Odd to even absolute | pass | 0.786874542638 | 34 | Baseline error 1.2228872, candidate 0.43601263. |
| Even to odd squared | pass | 1.34592518804 | 34 | Baseline error 1.673502, candidate 0.3275768. |
| Even to odd absolute | pass | 0.682242120972 | 34 | Baseline error 1.16175, candidate 0.47950783. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D4 minus lower D1. Can ratings from other people forecast the contrast better than predicting zero? |
| Where | Where does the comparison apply? | water P1, higher D4 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Baseline error 1.728889, candidate 0.23717371. Score 1.49171526748. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Transfer a mean or median between disjoint groups and compare errors with a zero-contrast forecast. |
| If | If we reverse transfer and use absolute error, is forecasting better than zero? | Pass. Baseline error 1.16175, candidate 0.47950783. Score 0.682242120972. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26208

water P1, higher D5 minus lower D1. Is the within-person rating contrast positive by four descriptive checks?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [26209](#phase-26209) / [26210](#phase-26210)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Paired mean | pass | 1.46700086226 | 68 | Paired people 68; criterion > 0. |
| Paired median | pass | 1.38629436112 | 68 | Paired people 68; criterion > 0. |
| Fraction strictly positive | pass | 1 | 68 | Paired people 68; criterion > 0.5. |
| Worst leave-one-person mean | pass | 1.44231586892 | 68 | Paired people 68; criterion > 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D5 minus lower D1. Is the within-person rating contrast positive by four descriptive checks? |
| Where | Where does the comparison apply? | water P1, higher D5 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Paired people 68; criterion > 0. Score 1.46700086226. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Pair ratings within person, then test the mean, median, majority and single-person omission. |
| If | If any one person is left out, is the mean still positive? | Pass. Paired people 68; criterion > 0. Score 1.44231586892. |
| Can | Can all four conditions be affirmed? | Yes. Follow 26209, 26210. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26209

water P1, higher D5 minus lower D1. Does the effect exceed 0.10 reported log units across participant groups and robust summaries?

[Parent 26208](#phase-26208) · Follow [26211](#phase-26211)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd-person mean | pass | 1.42899158246 | 34 | Paired people 34; criterion > 0.1. |
| Even-person mean | pass | 1.50501014207 | 34 | Paired people 34; criterion > 0.1. |
| 10% trimmed mean | pass | 1.43623743092 | 68 | Paired people 68; criterion > 0.1. |
| Pooled median | pass | 1.38629436112 | 68 | Paired people 68; criterion > 0.1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D5 minus lower D1. Does the effect exceed 0.10 reported log units across participant groups and robust summaries? |
| Where | Where does the comparison apply? | water P1, higher D5 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Paired people 34; criterion > 0.1. Score 1.42899158246. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Compare a prespecified size threshold with the two ID halves and two robust summaries. |
| If | If the median is used, does the 0.10-unit threshold still hold? | Pass. Paired people 68; criterion > 0.1. Score 1.38629436112. |
| Can | Can all four conditions be affirmed? | Yes. Follow 26211. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26210

water P1, higher D5 minus lower D1. Are there meaningful within-person contrasts in both directions?

[Parent 26208](#phase-26208) · Follow [26212](#phase-26212)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| All ±0.10 | fail | 0 | 68 | 68 above +0.1; 0 below −0.1. |
| Odd ±0.10 | fail | 0 | 34 | 34 above +0.1; 0 below −0.1. |
| Even ±0.10 | fail | 0 | 34 | 34 above +0.1; 0 below −0.1. |
| All ±0.25 | fail | 0 | 68 | 68 above +0.25; 0 below −0.25. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D5 minus lower D1. Are there meaningful within-person contrasts in both directions? |
| Where | Where does the comparison apply? | water P1, higher D5 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 68 above +0.1; 0 below −0.1. Score 0. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Count participants whose signed contrasts exceed positive and negative cutoffs. |
| If | If the cutoff is raised to ±0.25, are both directions still observed? | Fail. 68 above +0.25; 0 below −0.25. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 26212. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26211

water P1, higher D5 minus lower D1. Does a separate water recognition threshold improve prediction of whose contrast is positive?

[Parent 26209](#phase-26209)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even ordinary | fail | -0.000238252708491 | 34 | Baseline 0.00020408163, candidate 0.00044233434; minimum fitted bin 17. |
| Odd to even sphere | fail | -0.000215665580039 | 34 | Baseline 0.00020408163, candidate 0.00041974721; minimum fitted bin 17. |
| Even to odd ordinary | fail | -0.000248026945153 | 34 | Baseline 0.00020408163, candidate 0.00045210858; minimum fitted bin 15. |
| Even to odd sphere | fail | -0.000223005625263 | 34 | Baseline 0.00020408163, candidate 0.00042708726; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D5 minus lower D1. Does a separate water recognition threshold improve prediction of whose contrast is positive? |
| Where | Where does the comparison apply? | water P1, higher D5 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Baseline 0.00020408163, candidate 0.00044233434; minimum fitted bin 17. Score -0.000238252708491. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Use a separately recorded water recognition threshold to predict the sign in held-out participants. |
| If | If the groups are reversed and spherical pooling is used, does prediction improve? | Fail. Baseline 0.00020408163, candidate 0.00042708726; minimum fitted bin 15. Score -0.000223005625263. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26212

water P1, higher D5 minus lower D1. Can ratings from other people forecast the contrast better than predicting zero?

[Parent 26210](#phase-26210)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even squared | pass | 2.25927670633 | 34 | Baseline error 2.5230765, candidate 0.26379979. |
| Odd to even absolute | pass | 1.05238339844 | 34 | Baseline error 1.5050101, candidate 0.45262674. |
| Even to odd squared | pass | 2.03623812133 | 34 | Baseline error 2.3975709, candidate 0.36133275. |
| Even to odd absolute | pass | 0.93400955614 | 34 | Baseline error 1.4289916, candidate 0.49498203. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D5 minus lower D1. Can ratings from other people forecast the contrast better than predicting zero? |
| Where | Where does the comparison apply? | water P1, higher D5 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Baseline error 2.5230765, candidate 0.26379979. Score 2.25927670633. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Transfer a mean or median between disjoint groups and compare errors with a zero-contrast forecast. |
| If | If we reverse transfer and use absolute error, is forecasting better than zero? | Pass. Baseline error 1.4289916, candidate 0.49498203. Score 0.93400955614. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26213

water P1, higher D6 minus lower D1. Is the within-person rating contrast positive by four descriptive checks?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [26214](#phase-26214) / [26215](#phase-26215)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Paired mean | pass | 1.72908959233 | 68 | Paired people 68; criterion > 0. |
| Paired median | pass | 1.60943791243 | 68 | Paired people 68; criterion > 0. |
| Fraction strictly positive | pass | 1 | 68 | Paired people 68; criterion > 0.5. |
| Worst leave-one-person mean | pass | 1.69464039 | 68 | Paired people 68; criterion > 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D6 minus lower D1. Is the within-person rating contrast positive by four descriptive checks? |
| Where | Where does the comparison apply? | water P1, higher D6 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Paired people 68; criterion > 0. Score 1.72908959233. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Pair ratings within person, then test the mean, median, majority and single-person omission. |
| If | If any one person is left out, is the mean still positive? | Pass. Paired people 68; criterion > 0. Score 1.69464039. |
| Can | Can all four conditions be affirmed? | Yes. Follow 26214, 26215. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26214

water P1, higher D6 minus lower D1. Does the effect exceed 0.10 reported log units across participant groups and robust summaries?

[Parent 26213](#phase-26213) · Follow [26216](#phase-26216)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd-person mean | pass | 1.73723723218 | 34 | Paired people 34; criterion > 0.1. |
| Even-person mean | pass | 1.72094195248 | 34 | Paired people 34; criterion > 0.1. |
| 10% trimmed mean | pass | 1.69588533178 | 68 | Paired people 68; criterion > 0.1. |
| Pooled median | pass | 1.60943791243 | 68 | Paired people 68; criterion > 0.1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D6 minus lower D1. Does the effect exceed 0.10 reported log units across participant groups and robust summaries? |
| Where | Where does the comparison apply? | water P1, higher D6 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Paired people 34; criterion > 0.1. Score 1.73723723218. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Compare a prespecified size threshold with the two ID halves and two robust summaries. |
| If | If the median is used, does the 0.10-unit threshold still hold? | Pass. Paired people 68; criterion > 0.1. Score 1.60943791243. |
| Can | Can all four conditions be affirmed? | Yes. Follow 26216. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26215

water P1, higher D6 minus lower D1. Are there meaningful within-person contrasts in both directions?

[Parent 26213](#phase-26213) · Follow [26217](#phase-26217)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| All ±0.10 | fail | 0 | 68 | 68 above +0.1; 0 below −0.1. |
| Odd ±0.10 | fail | 0 | 34 | 34 above +0.1; 0 below −0.1. |
| Even ±0.10 | fail | 0 | 34 | 34 above +0.1; 0 below −0.1. |
| All ±0.25 | fail | 0 | 68 | 68 above +0.25; 0 below −0.25. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D6 minus lower D1. Are there meaningful within-person contrasts in both directions? |
| Where | Where does the comparison apply? | water P1, higher D6 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 68 above +0.1; 0 below −0.1. Score 0. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Count participants whose signed contrasts exceed positive and negative cutoffs. |
| If | If the cutoff is raised to ±0.25, are both directions still observed? | Fail. 68 above +0.25; 0 below −0.25. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 26217. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26216

water P1, higher D6 minus lower D1. Does a separate water recognition threshold improve prediction of whose contrast is positive?

[Parent 26214](#phase-26214)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even ordinary | fail | -0.000238252708491 | 34 | Baseline 0.00020408163, candidate 0.00044233434; minimum fitted bin 17. |
| Odd to even sphere | fail | -0.000215665580039 | 34 | Baseline 0.00020408163, candidate 0.00041974721; minimum fitted bin 17. |
| Even to odd ordinary | fail | -0.000248026945153 | 34 | Baseline 0.00020408163, candidate 0.00045210858; minimum fitted bin 15. |
| Even to odd sphere | fail | -0.000223005625263 | 34 | Baseline 0.00020408163, candidate 0.00042708726; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D6 minus lower D1. Does a separate water recognition threshold improve prediction of whose contrast is positive? |
| Where | Where does the comparison apply? | water P1, higher D6 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Baseline 0.00020408163, candidate 0.00044233434; minimum fitted bin 17. Score -0.000238252708491. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Use a separately recorded water recognition threshold to predict the sign in held-out participants. |
| If | If the groups are reversed and spherical pooling is used, does prediction improve? | Fail. Baseline 0.00020408163, candidate 0.00042708726; minimum fitted bin 15. Score -0.000223005625263. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26217

water P1, higher D6 minus lower D1. Can ratings from other people forecast the contrast better than predicting zero?

[Parent 26215](#phase-26215)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even squared | pass | 2.96137566767 | 34 | Baseline error 3.2355224, candidate 0.2741467. |
| Odd to even absolute | pass | 1.28417187419 | 34 | Baseline error 1.720942, candidate 0.43677008. |
| Even to odd squared | pass | 3.01772766472 | 34 | Baseline error 3.5109738, candidate 0.49324611. |
| Even to odd absolute | pass | 1.18193177034 | 34 | Baseline error 1.7372372, candidate 0.55530546. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D6 minus lower D1. Can ratings from other people forecast the contrast better than predicting zero? |
| Where | Where does the comparison apply? | water P1, higher D6 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Baseline error 3.2355224, candidate 0.2741467. Score 2.96137566767. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Transfer a mean or median between disjoint groups and compare errors with a zero-contrast forecast. |
| If | If we reverse transfer and use absolute error, is forecasting better than zero? | Pass. Baseline error 1.7372372, candidate 0.55530546. Score 1.18193177034. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26218

water P1, higher D7 minus lower D1. Is the within-person rating contrast positive by four descriptive checks?

[Parent 23473](../../question_tree/browse/water_01.md#phase-23473) · Follow [26219](#phase-26219) / [26220](#phase-26220)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Paired mean | pass | 1.96974332208 | 68 | Paired people 68; criterion > 0. |
| Paired median | pass | 1.88952411721 | 68 | Paired people 68; criterion > 0. |
| Fraction strictly positive | pass | 1 | 68 | Paired people 68; criterion > 0.5. |
| Worst leave-one-person mean | pass | 1.92810783635 | 68 | Paired people 68; criterion > 0. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D7 minus lower D1. Is the within-person rating contrast positive by four descriptive checks? |
| Where | Where does the comparison apply? | water P1, higher D7 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Paired people 68; criterion > 0. Score 1.96974332208. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Pair ratings within person, then test the mean, median, majority and single-person omission. |
| If | If any one person is left out, is the mean still positive? | Pass. Paired people 68; criterion > 0. Score 1.92810783635. |
| Can | Can all four conditions be affirmed? | Yes. Follow 26219, 26220. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26219

water P1, higher D7 minus lower D1. Does the effect exceed 0.10 reported log units across participant groups and robust summaries?

[Parent 26218](#phase-26218) · Follow [26221](#phase-26221)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd-person mean | pass | 1.96615235314 | 34 | Paired people 34; criterion > 0.1. |
| Even-person mean | pass | 1.97333429102 | 34 | Paired people 34; criterion > 0.1. |
| 10% trimmed mean | pass | 1.93071416176 | 68 | Paired people 68; criterion > 0.1. |
| Pooled median | pass | 1.88952411721 | 68 | Paired people 68; criterion > 0.1. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D7 minus lower D1. Does the effect exceed 0.10 reported log units across participant groups and robust summaries? |
| Where | Where does the comparison apply? | water P1, higher D7 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Paired people 34; criterion > 0.1. Score 1.96615235314. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Compare a prespecified size threshold with the two ID halves and two robust summaries. |
| If | If the median is used, does the 0.10-unit threshold still hold? | Pass. Paired people 68; criterion > 0.1. Score 1.88952411721. |
| Can | Can all four conditions be affirmed? | Yes. Follow 26221. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).

## Phase 26220

water P1, higher D7 minus lower D1. Are there meaningful within-person contrasts in both directions?

[Parent 26218](#phase-26218) · Follow [26222](#phase-26222)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| All ±0.10 | fail | 0 | 68 | 68 above +0.1; 0 below −0.1. |
| Odd ±0.10 | fail | 0 | 34 | 34 above +0.1; 0 below −0.1. |
| Even ±0.10 | fail | 0 | 34 | 34 above +0.1; 0 below −0.1. |
| All ±0.25 | fail | 0 | 68 | 68 above +0.25; 0 below −0.25. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D7 minus lower D1. Are there meaningful within-person contrasts in both directions? |
| Where | Where does the comparison apply? | water P1, higher D7 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. 68 above +0.1; 0 below −0.1. Score 0. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Count participants whose signed contrasts exceed positive and negative cutoffs. |
| If | If the cutoff is raised to ±0.25, are both directions still observed? | Fail. 68 above +0.25; 0 below −0.25. Score 0. |
| Can | Can all four conditions be affirmed? | No. Follow 26222. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26221

water P1, higher D7 minus lower D1. Does a separate water recognition threshold improve prediction of whose contrast is positive?

[Parent 26219](#phase-26219)

**Conclusion** · All four checks failed the registered criterion. Compound answer **no**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even ordinary | fail | -0.000238252708491 | 34 | Baseline 0.00020408163, candidate 0.00044233434; minimum fitted bin 17. |
| Odd to even sphere | fail | -0.000215665580039 | 34 | Baseline 0.00020408163, candidate 0.00041974721; minimum fitted bin 17. |
| Even to odd ordinary | fail | -0.000248026945153 | 34 | Baseline 0.00020408163, candidate 0.00045210858; minimum fitted bin 15. |
| Even to odd sphere | fail | -0.000223005625263 | 34 | Baseline 0.00020408163, candidate 0.00042708726; minimum fitted bin 15. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D7 minus lower D1. Does a separate water recognition threshold improve prediction of whose contrast is positive? |
| Where | Where does the comparison apply? | water P1, higher D7 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks failed the registered criterion. Fail. Baseline 0.00020408163, candidate 0.00044233434; minimum fitted bin 17. Score -0.000238252708491. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Use a separately recorded water recognition threshold to predict the sign in held-out participants. |
| If | If the groups are reversed and spherical pooling is used, does prediction improve? | Fail. Baseline 0.00020408163, candidate 0.00042708726; minimum fitted bin 15. Score -0.000223005625263. |
| Can | Can all four conditions be affirmed? | No. This is a terminal question in this tree. |

Decision code 0. UAD sphere (0, 0, -1).

## Phase 26222

water P1, higher D7 minus lower D1. Can ratings from other people forecast the contrast better than predicting zero?

[Parent 26220](#phase-26220)

**Conclusion** · All four checks supported the registered claim. Compound answer **yes**.

| Check | Decision | Value | Support | Evidence |
| --- | --- | ---: | ---: | --- |
| Odd to even squared | pass | 3.89399664387 | 34 | Baseline error 4.1881883, candidate 0.29419163. |
| Odd to even absolute | pass | 1.54094097914 | 34 | Baseline error 1.9733343, candidate 0.43239331. |
| Even to odd squared | pass | 3.86570349551 | 34 | Baseline error 4.4425499, candidate 0.57684636. |
| Even to odd absolute | pass | 1.39312601439 | 34 | Baseline error 1.9661524, candidate 0.57302634. |

| Perspective | Question | Answer |
| --- | --- | --- |
| Who | Who supplied the cases? | Participants with finite paired saltiness ratings in Zhang’s public workbook. |
| What | What is being tested? | water P1, higher D7 minus lower D1. Can ratings from other people forecast the contrast better than predicting zero? |
| Where | Where does the comparison apply? | water P1, higher D7 minus lower D1. |
| Why | Why was this conclusion reached? | All four checks supported the registered claim. Pass. Baseline error 4.1881883, candidate 0.29419163. Score 3.89399664387. |
| When | When are the measurements or partitions defined? | Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels. |
| How | How was the proposition tested? | Transfer a mean or median between disjoint groups and compare errors with a zero-contrast forecast. |
| If | If we reverse transfer and use absolute error, is forecasting better than zero? | Pass. Baseline error 1.9661524, candidate 0.57302634. Score 1.39312601439. |
| Can | Can all four conditions be affirmed? | Yes. This is a terminal question in this tree. |

Decision code 40. UAD sphere (0.666666666667, 0.666666666667, -0.333333333333).
