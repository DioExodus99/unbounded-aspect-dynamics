# Membrane network and sham pulses · Prediction when a clue goes missing

Every heading opens one four-test series. Score means baseline Brier minus rule Brier.

## Phase 21976

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000968074188058915 | 94 | Frequency Brier 0.2414290354, rule Brier 0.2404609612. Evaluation N=369. |
| First clue erased | pass | 0.000994141958913841 | 94 | Frequency Brier 0.2414290354, rule Brier 0.2404348934. Evaluation N=369. |
| Second clue erased | fail | -0.000726985856665613 | 94 | Frequency Brier 0.2414290354, rule Brier 0.2421560213. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0042369407993435 | 94 | Frequency Brier 0.2414290354, rule Brier 0.2456659762. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21981

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000526168652704689 | 94 | Frequency Brier 0.2176195164, rule Brier 0.2181456851. Evaluation N=369. |
| First clue erased | pass | 0.000368132497199997 | 94 | Frequency Brier 0.2176195164, rule Brier 0.2172513839. Evaluation N=369. |
| Second clue erased | pass | 8.67587513367074e-05 | 94 | Frequency Brier 0.2176195164, rule Brier 0.2175327577. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00262544089773512 | 94 | Frequency Brier 0.2176195164, rule Brier 0.2202449573. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 21986

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [coupling of at least one model unit] and [an 18 ms pulse interval]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00440438487081524 | 62 | Frequency Brier 0.2414290354, rule Brier 0.2458334203. Evaluation N=369. |
| First clue erased | fail | -0.00137057286566231 | 62 | Frequency Brier 0.2414290354, rule Brier 0.2427996083. Evaluation N=369. |
| Second clue erased | pass | 0.00128053457185456 | 62 | Frequency Brier 0.2414290354, rule Brier 0.2401485008. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0221344403198163 | 62 | Frequency Brier 0.2414290354, rule Brier 0.2635634757. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 21991

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [coupling of at least one model unit] and [an 18 ms pulse interval]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00425792922817611 | 62 | Frequency Brier 0.2176195164, rule Brier 0.2218774457. Evaluation N=369. |
| First clue erased | fail | -0.000624992272012126 | 62 | Frequency Brier 0.2176195164, rule Brier 0.2182445087. Evaluation N=369. |
| Second clue erased | fail | -0.000467585295377382 | 62 | Frequency Brier 0.2176195164, rule Brier 0.2180871017. Evaluation N=369. |
| Worse erasure for each case | fail | -0.016183805957167 | 62 | Frequency Brier 0.2176195164, rule Brier 0.2338033224. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21996

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [coupling of at least one model unit] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000549896098271468 | 47 | Frequency Brier 0.2414290354, rule Brier 0.2419789315. Evaluation N=369. |
| First clue erased | fail | -0.000117692311064399 | 47 | Frequency Brier 0.2414290354, rule Brier 0.2415467277. Evaluation N=369. |
| Second clue erased | fail | -0.000178058031468004 | 47 | Frequency Brier 0.2414290354, rule Brier 0.2416070934. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00197433188160881 | 47 | Frequency Brier 0.2414290354, rule Brier 0.2434033673. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22001

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [coupling of at least one model unit] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000548346534796185 | 47 | Frequency Brier 0.2176195164, rule Brier 0.218167863. Evaluation N=369. |
| First clue erased | fail | -0.000146662372134315 | 47 | Frequency Brier 0.2176195164, rule Brier 0.2177661788. Evaluation N=369. |
| Second clue erased | fail | -3.11629441487049e-05 | 47 | Frequency Brier 0.2176195164, rule Brier 0.2176506794. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00288711878812867 | 47 | Frequency Brier 0.2176195164, rule Brier 0.2205066352. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22006

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [coupling of at least one model unit] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000586275796237684 | 55 | Frequency Brier 0.2414290354, rule Brier 0.2408427596. Evaluation N=369. |
| First clue erased | fail | -0.000319214887766955 | 55 | Frequency Brier 0.2414290354, rule Brier 0.2417482503. Evaluation N=369. |
| Second clue erased | pass | 0.000600313394343605 | 55 | Frequency Brier 0.2414290354, rule Brier 0.240828722. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00579799246816454 | 55 | Frequency Brier 0.2414290354, rule Brier 0.2472270279. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22011

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [coupling of at least one model unit] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00166310670465031 | 55 | Frequency Brier 0.2176195164, rule Brier 0.2159564097. Evaluation N=369. |
| First clue erased | pass | 0.0016547673521343 | 55 | Frequency Brier 0.2176195164, rule Brier 0.2159647491. Evaluation N=369. |
| Second clue erased | pass | 7.01137968456833e-05 | 55 | Frequency Brier 0.2176195164, rule Brier 0.2175494026. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00507973128612618 | 55 | Frequency Brier 0.2176195164, rule Brier 0.2226992477. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22016

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000275335669885829 | 64 | Frequency Brier 0.2414290354, rule Brier 0.2411536997. Evaluation N=369. |
| First clue erased | fail | -0.000518718822220821 | 64 | Frequency Brier 0.2414290354, rule Brier 0.2419477542. Evaluation N=369. |
| Second clue erased | pass | 0.00120473493866688 | 64 | Frequency Brier 0.2414290354, rule Brier 0.2402243005. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00648478845338141 | 64 | Frequency Brier 0.2414290354, rule Brier 0.2479138239. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22021

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000442696177614221 | 64 | Frequency Brier 0.2176195164, rule Brier 0.2171768203. Evaluation N=369. |
| First clue erased | pass | 0.000170101118563526 | 64 | Frequency Brier 0.2176195164, rule Brier 0.2174494153. Evaluation N=369. |
| Second clue erased | pass | 0.000335323579013863 | 64 | Frequency Brier 0.2176195164, rule Brier 0.2172841929. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00294459534873479 | 64 | Frequency Brier 0.2176195164, rule Brier 0.2205641118. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22026

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [mean added potassium of at least 0.4 mM] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00532047430662538 | 58 | Frequency Brier 0.2414290354, rule Brier 0.2467495097. Evaluation N=369. |
| First clue erased | fail | -0.00428610889618997 | 58 | Frequency Brier 0.2414290354, rule Brier 0.2457151443. Evaluation N=369. |
| Second clue erased | pass | 0.0028074139077898 | 58 | Frequency Brier 0.2414290354, rule Brier 0.2386216215. Evaluation N=369. |
| Worse erasure for each case | fail | -0.024175816923471 | 58 | Frequency Brier 0.2414290354, rule Brier 0.2656048523. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 22031

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [mean added potassium of at least 0.4 mM] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00394760573218944 | 58 | Frequency Brier 0.2176195164, rule Brier 0.2215671222. Evaluation N=369. |
| First clue erased | fail | -0.00121861848415902 | 58 | Frequency Brier 0.2176195164, rule Brier 0.2188381349. Evaluation N=369. |
| Second clue erased | fail | -0.00108307400029248 | 58 | Frequency Brier 0.2176195164, rule Brier 0.2187025904. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0115929173589492 | 58 | Frequency Brier 0.2176195164, rule Brier 0.2292124338. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22036

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00133398173679952 | 57 | Frequency Brier 0.2414290354, rule Brier 0.2400950537. Evaluation N=369. |
| First clue erased | pass | 2.07380191488138e-05 | 57 | Frequency Brier 0.2414290354, rule Brier 0.2414082974. Evaluation N=369. |
| Second clue erased | pass | 0.00105451356819161 | 57 | Frequency Brier 0.2414290354, rule Brier 0.2403745218. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00546409138364978 | 57 | Frequency Brier 0.2414290354, rule Brier 0.2468931268. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22041

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00590448289085246 | 57 | Frequency Brier 0.2176195164, rule Brier 0.2117150335. Evaluation N=369. |
| First clue erased | pass | 0.00338901432883987 | 57 | Frequency Brier 0.2176195164, rule Brier 0.2142305021. Evaluation N=369. |
| Second clue erased | pass | 0.000779415855229365 | 57 | Frequency Brier 0.2176195164, rule Brier 0.2168401006. Evaluation N=369. |
| Worse erasure for each case | fail | -0.013665460736499 | 57 | Frequency Brier 0.2176195164, rule Brier 0.2312849772. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22046

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [an 18 ms pulse interval] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000639541041570019 | 37 | Frequency Brier 0.2414290354, rule Brier 0.2420685764. Evaluation N=369. |
| First clue erased | fail | -0.000235498254353261 | 37 | Frequency Brier 0.2414290354, rule Brier 0.2416645337. Evaluation N=369. |
| Second clue erased | fail | -0.000135427536298971 | 37 | Frequency Brier 0.2414290354, rule Brier 0.2415644629. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00324427214598977 | 37 | Frequency Brier 0.2414290354, rule Brier 0.2446733075. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22051

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [an 18 ms pulse interval] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00126010117001255 | 37 | Frequency Brier 0.2176195164, rule Brier 0.2188796176. Evaluation N=369. |
| First clue erased | fail | -0.000257853948756187 | 37 | Frequency Brier 0.2176195164, rule Brier 0.2178773704. Evaluation N=369. |
| Second clue erased | fail | -0.00022536908366011 | 37 | Frequency Brier 0.2176195164, rule Brier 0.2178448855. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00415404350482287 | 37 | Frequency Brier 0.2176195164, rule Brier 0.2217735599. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22056

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [an 18 ms pulse interval] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000143771566400108 | 34 | Frequency Brier 0.2414290354, rule Brier 0.2412852638. Evaluation N=369. |
| First clue erased | fail | -7.4233050175232e-05 | 34 | Frequency Brier 0.2414290354, rule Brier 0.2415032684. Evaluation N=369. |
| Second clue erased | pass | 0.00010037701700269 | 34 | Frequency Brier 0.2414290354, rule Brier 0.2413286584. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00218460605571499 | 34 | Frequency Brier 0.2414290354, rule Brier 0.2436136415. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22061

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [an 18 ms pulse interval] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00122590752240886 | 34 | Frequency Brier 0.2176195164, rule Brier 0.2163936089. Evaluation N=369. |
| First clue erased | pass | 0.00203511632250788 | 34 | Frequency Brier 0.2176195164, rule Brier 0.2155844001. Evaluation N=369. |
| Second clue erased | pass | 0.000136797916312797 | 34 | Frequency Brier 0.2176195164, rule Brier 0.2174827185. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0056720565803744 | 34 | Frequency Brier 0.2176195164, rule Brier 0.223291573. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22066

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [a ring topology] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000360046535652331 | 24 | Frequency Brier 0.2414290354, rule Brier 0.2417890819. Evaluation N=369. |
| First clue erased | pass | 5.54095751707229e-05 | 24 | Frequency Brier 0.2414290354, rule Brier 0.2413736258. Evaluation N=369. |
| Second clue erased | fail | -0.000379028980099672 | 24 | Frequency Brier 0.2414290354, rule Brier 0.2418080644. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00373765153967731 | 24 | Frequency Brier 0.2414290354, rule Brier 0.2451666869. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 22071

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [a ring topology] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000127122041160083 | 24 | Frequency Brier 0.2176195164, rule Brier 0.2174923944. Evaluation N=369. |
| First clue erased | pass | 0.00015985599496976 | 24 | Frequency Brier 0.2176195164, rule Brier 0.2174596604. Evaluation N=369. |
| Second clue erased | pass | 7.21011914948388e-05 | 24 | Frequency Brier 0.2176195164, rule Brier 0.2175474152. Evaluation N=369. |
| Worse erasure for each case | fail | -0.000179693601236736 | 24 | Frequency Brier 0.2176195164, rule Brier 0.21779921. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22076

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 8.75362153193449e-05 | 107 | Frequency Brier 0.2414290354, rule Brier 0.2413414992. Evaluation N=369. |
| First clue erased | fail | -0.000362261113967033 | 107 | Frequency Brier 0.2414290354, rule Brier 0.2417912965. Evaluation N=369. |
| Second clue erased | pass | 0.000218130703959818 | 107 | Frequency Brier 0.2414290354, rule Brier 0.2412109047. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00151502108738746 | 107 | Frequency Brier 0.2414290354, rule Brier 0.2429440565. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22081

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.0030782088338083 | 107 | Frequency Brier 0.2176195164, rule Brier 0.2145413076. Evaluation N=369. |
| First clue erased | pass | 0.000584870981028579 | 107 | Frequency Brier 0.2176195164, rule Brier 0.2170346454. Evaluation N=369. |
| Second clue erased | fail | -0.000880434408609188 | 107 | Frequency Brier 0.2176195164, rule Brier 0.2184999508. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0153548589175762 | 107 | Frequency Brier 0.2176195164, rule Brier 0.2329743753. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22086

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00117716573434076 | 143 | Frequency Brier 0.2414290354, rule Brier 0.2402518697. Evaluation N=369. |
| First clue erased | fail | -9.48185014406078e-05 | 132 | Frequency Brier 0.2414290354, rule Brier 0.2415238539. Evaluation N=369. |
| Second clue erased | pass | 0.00123824372610279 | 143 | Frequency Brier 0.2414290354, rule Brier 0.2401907917. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0144464605393534 | 132 | Frequency Brier 0.2414290354, rule Brier 0.2558754959. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22091

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 9.8698164530675e-05 | 143 | Frequency Brier 0.2176195164, rule Brier 0.2175208183. Evaluation N=369. |
| First clue erased | pass | 0.000143341692147775 | 132 | Frequency Brier 0.2176195164, rule Brier 0.2174761747. Evaluation N=369. |
| Second clue erased | fail | -0.000148571631035321 | 143 | Frequency Brier 0.2176195164, rule Brier 0.2177680881. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00858829886397552 | 132 | Frequency Brier 0.2176195164, rule Brier 0.2262078153. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22096

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [coupling of at least one model unit] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000601890536628347 | 158 | Frequency Brier 0.2414290354, rule Brier 0.2408271449. Evaluation N=369. |
| First clue erased | pass | 0.000205348383006732 | 102 | Frequency Brier 0.2414290354, rule Brier 0.241223687. Evaluation N=369. |
| Second clue erased | pass | 0.000903070019018903 | 158 | Frequency Brier 0.2414290354, rule Brier 0.2405259654. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00720097177139881 | 102 | Frequency Brier 0.2414290354, rule Brier 0.2486300072. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22101

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [coupling of at least one model unit] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 1.96949516249323e-05 | 158 | Frequency Brier 0.2176195164, rule Brier 0.2175998215. Evaluation N=369. |
| First clue erased | pass | 0.000110480480899844 | 102 | Frequency Brier 0.2176195164, rule Brier 0.2175090359. Evaluation N=369. |
| Second clue erased | pass | 8.42569710607088e-05 | 158 | Frequency Brier 0.2176195164, rule Brier 0.2175352595. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00261406137117115 | 102 | Frequency Brier 0.2176195164, rule Brier 0.2202335778. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22106

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00137720513014383 | 156 | Frequency Brier 0.2414290354, rule Brier 0.2428062405. Evaluation N=369. |
| First clue erased | fail | -0.00102646056485678 | 112 | Frequency Brier 0.2414290354, rule Brier 0.242455496. Evaluation N=369. |
| Second clue erased | pass | 0.00119672274885799 | 156 | Frequency Brier 0.2414290354, rule Brier 0.2402323127. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0203592418713231 | 112 | Frequency Brier 0.2414290354, rule Brier 0.2617882773. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 22111

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00107440441553736 | 156 | Frequency Brier 0.2176195164, rule Brier 0.2186939208. Evaluation N=369. |
| First clue erased | pass | 0.00294630330374213 | 112 | Frequency Brier 0.2176195164, rule Brier 0.2146732131. Evaluation N=369. |
| Second clue erased | fail | -0.00233451864003772 | 156 | Frequency Brier 0.2176195164, rule Brier 0.2199540351. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0227844379964618 | 112 | Frequency Brier 0.2176195164, rule Brier 0.2404039544. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 22116

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00126043169656459 | 131 | Frequency Brier 0.2414290354, rule Brier 0.2401686037. Evaluation N=369. |
| First clue erased | fail | -0.000272719625546425 | 131 | Frequency Brier 0.2414290354, rule Brier 0.241701755. Evaluation N=369. |
| Second clue erased | pass | 0.00156671605736386 | 131 | Frequency Brier 0.2414290354, rule Brier 0.2398623193. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00608784651039723 | 131 | Frequency Brier 0.2414290354, rule Brier 0.2475168819. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22121

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000120065426711807 | 131 | Frequency Brier 0.2176195164, rule Brier 0.2177395819. Evaluation N=369. |
| First clue erased | pass | 4.90388219137605e-06 | 131 | Frequency Brier 0.2176195164, rule Brier 0.2176146125. Evaluation N=369. |
| Second clue erased | pass | 0.000699866474381472 | 131 | Frequency Brier 0.2176195164, rule Brier 0.21691965. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0132457762741696 | 131 | Frequency Brier 0.2176195164, rule Brier 0.2308652927. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 22126

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00280873610315635 | 155 | Frequency Brier 0.2414290354, rule Brier 0.2386202993. Evaluation N=369. |
| First clue erased | fail | -0.00192051482212499 | 102 | Frequency Brier 0.2414290354, rule Brier 0.2433495502. Evaluation N=369. |
| Second clue erased | pass | 0.00367102663967539 | 155 | Frequency Brier 0.2414290354, rule Brier 0.2377580088. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0270075204346357 | 102 | Frequency Brier 0.2414290354, rule Brier 0.2684365558. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22131

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000140904934684272 | 155 | Frequency Brier 0.2176195164, rule Brier 0.2174786115. Evaluation N=369. |
| First clue erased | pass | 0.000104862716820364 | 102 | Frequency Brier 0.2176195164, rule Brier 0.2175146537. Evaluation N=369. |
| Second clue erased | pass | 0.00033607209665576 | 155 | Frequency Brier 0.2176195164, rule Brier 0.2172834443. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00246096113389588 | 102 | Frequency Brier 0.2176195164, rule Brier 0.2200804776. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22136

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00147095240191336 | 144 | Frequency Brier 0.2414290354, rule Brier 0.239958083. Evaluation N=369. |
| First clue erased | fail | -0.000206449683026994 | 112 | Frequency Brier 0.2414290354, rule Brier 0.2416354851. Evaluation N=369. |
| Second clue erased | pass | 0.00333563184981453 | 144 | Frequency Brier 0.2414290354, rule Brier 0.2380934035. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0181250131959845 | 112 | Frequency Brier 0.2414290354, rule Brier 0.2595540486. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22141

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000772337453361471 | 144 | Frequency Brier 0.2176195164, rule Brier 0.216847179. Evaluation N=369. |
| First clue erased | pass | 0.000922214444919467 | 112 | Frequency Brier 0.2176195164, rule Brier 0.216697302. Evaluation N=369. |
| Second clue erased | pass | 0.000582102733941492 | 144 | Frequency Brier 0.2176195164, rule Brier 0.2170374137. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0049993978806 | 112 | Frequency Brier 0.2176195164, rule Brier 0.2226189143. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22146

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [an 18 ms pulse interval] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -8.88233270031902e-05 | 197 | Frequency Brier 0.2414290354, rule Brier 0.2415178587. Evaluation N=369. |
| First clue erased | fail | -5.9765004936041e-05 | 102 | Frequency Brier 0.2414290354, rule Brier 0.2414888004. Evaluation N=369. |
| Second clue erased | fail | -5.01082940446429e-05 | 132 | Frequency Brier 0.2414290354, rule Brier 0.2414791437. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00155243329199084 | 102 | Frequency Brier 0.2414290354, rule Brier 0.2429814687. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22151

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [an 18 ms pulse interval] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 4.61890212329619e-05 | 197 | Frequency Brier 0.2176195164, rule Brier 0.2175733274. Evaluation N=369. |
| First clue erased | pass | 4.25330011963321e-05 | 102 | Frequency Brier 0.2176195164, rule Brier 0.2175769834. Evaluation N=369. |
| Second clue erased | pass | 3.84578314008843e-05 | 132 | Frequency Brier 0.2176195164, rule Brier 0.2175810586. Evaluation N=369. |
| Worse erasure for each case | fail | -0.000210021171446806 | 102 | Frequency Brier 0.2176195164, rule Brier 0.2178295376. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22156

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00135195379161215 | 189 | Frequency Brier 0.2414290354, rule Brier 0.2427809892. Evaluation N=369. |
| First clue erased | fail | -0.00060028974504106 | 112 | Frequency Brier 0.2414290354, rule Brier 0.2420293251. Evaluation N=369. |
| Second clue erased | fail | -6.38516612825601e-05 | 132 | Frequency Brier 0.2414290354, rule Brier 0.2414928871. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00978732481397326 | 112 | Frequency Brier 0.2414290354, rule Brier 0.2512163602. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22161

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00162049731487476 | 189 | Frequency Brier 0.2176195164, rule Brier 0.2159990191. Evaluation N=369. |
| First clue erased | pass | 0.00264276068393718 | 112 | Frequency Brier 0.2176195164, rule Brier 0.2149767557. Evaluation N=369. |
| Second clue erased | fail | -0.000391390504606876 | 132 | Frequency Brier 0.2176195164, rule Brier 0.2180109069. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0108722146536739 | 112 | Frequency Brier 0.2176195164, rule Brier 0.2284917311. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22166

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [a ring topology] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00156526715992006 | 190 | Frequency Brier 0.2414290354, rule Brier 0.2429943026. Evaluation N=369. |
| First clue erased | fail | -8.34306575204502e-05 | 112 | Frequency Brier 0.2414290354, rule Brier 0.2415124661. Evaluation N=369. |
| Second clue erased | fail | -0.000916702685183679 | 102 | Frequency Brier 0.2414290354, rule Brier 0.2423457381. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00823037509925978 | 102 | Frequency Brier 0.2414290354, rule Brier 0.2496594105. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22171

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [a ring topology] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 2.28585586148078e-05 | 190 | Frequency Brier 0.2176195164, rule Brier 0.2175966579. Evaluation N=369. |
| First clue erased | pass | 3.09377621612039e-05 | 112 | Frequency Brier 0.2176195164, rule Brier 0.2175885787. Evaluation N=369. |
| Second clue erased | pass | 4.89139285276829e-05 | 102 | Frequency Brier 0.2176195164, rule Brier 0.2175706025. Evaluation N=369. |
| Worse erasure for each case | fail | -1.80965835122615e-05 | 102 | Frequency Brier 0.2176195164, rule Brier 0.217637613. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22176

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, Second clue erased. Failed — First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00112642957152953 | 198 | Frequency Brier 0.2414290354, rule Brier 0.2403026058. Evaluation N=369. |
| First clue erased | fail | -0.000119194022322744 | 198 | Frequency Brier 0.2414290354, rule Brier 0.2415482294. Evaluation N=369. |
| Second clue erased | pass | 1.94847569059964e-05 | 186 | Frequency Brier 0.2414290354, rule Brier 0.2414095506. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0006019856344818 | 186 | Frequency Brier 0.2414290354, rule Brier 0.242031021. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 30 and UAD sphere coordinates (0.585365853658537, 0.585365853658537, -0.560975609756098).

## Phase 22181

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00357153537729049 | 198 | Frequency Brier 0.2176195164, rule Brier 0.2140479811. Evaluation N=369. |
| First clue erased | pass | 0.000205656796290338 | 198 | Frequency Brier 0.2176195164, rule Brier 0.2174138596. Evaluation N=369. |
| Second clue erased | pass | 5.081079996061e-05 | 186 | Frequency Brier 0.2176195164, rule Brier 0.2175687056. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0011474696767638 | 186 | Frequency Brier 0.2176195164, rule Brier 0.2187669861. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22186

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000830992311185663 | 194 | Frequency Brier 0.2414290354, rule Brier 0.2422600277. Evaluation N=369. |
| First clue erased | pass | 4.17073367287024e-06 | 132 | Frequency Brier 0.2414290354, rule Brier 0.2414248647. Evaluation N=369. |
| Second clue erased | fail | -0.000362856976580589 | 186 | Frequency Brier 0.2414290354, rule Brier 0.2417918924. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00259921668868754 | 132 | Frequency Brier 0.2414290354, rule Brier 0.2440282521. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 22191

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000828957420748178 | 194 | Frequency Brier 0.2176195164, rule Brier 0.2184484739. Evaluation N=369. |
| First clue erased | pass | 2.3615345040251e-05 | 132 | Frequency Brier 0.2176195164, rule Brier 0.2175959011. Evaluation N=369. |
| Second clue erased | fail | -7.19164012086548e-05 | 186 | Frequency Brier 0.2176195164, rule Brier 0.2176914328. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00281727246911995 | 132 | Frequency Brier 0.2176195164, rule Brier 0.2204367889. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 22196

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [coupling of at least one model unit] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000639856999085947 | 194 | Frequency Brier 0.2414290354, rule Brier 0.2420688924. Evaluation N=369. |
| First clue erased | pass | 6.41875452496998e-05 | 102 | Frequency Brier 0.2414290354, rule Brier 0.2413648479. Evaluation N=369. |
| Second clue erased | pass | 0.000732859753895115 | 186 | Frequency Brier 0.2414290354, rule Brier 0.2406961756. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00537822408663416 | 102 | Frequency Brier 0.2414290354, rule Brier 0.2468072595. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 22201

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [coupling of at least one model unit] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000460565611840547 | 194 | Frequency Brier 0.2176195164, rule Brier 0.218080082. Evaluation N=369. |
| First clue erased | pass | 6.89144760630533e-05 | 102 | Frequency Brier 0.2176195164, rule Brier 0.217550602. Evaluation N=369. |
| Second clue erased | pass | 8.3139937659571e-05 | 186 | Frequency Brier 0.2176195164, rule Brier 0.2175363765. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00299080211199554 | 102 | Frequency Brier 0.2176195164, rule Brier 0.2206103185. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 22206

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00157309133180461 | 188 | Frequency Brier 0.2414290354, rule Brier 0.2430021267. Evaluation N=369. |
| First clue erased | fail | -3.38641779595861e-06 | 112 | Frequency Brier 0.2414290354, rule Brier 0.2414324218. Evaluation N=369. |
| Second clue erased | pass | 0.000932317621811979 | 186 | Frequency Brier 0.2414290354, rule Brier 0.2404967178. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00763896555518009 | 112 | Frequency Brier 0.2414290354, rule Brier 0.249068001. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 22211

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00289981449642773 | 188 | Frequency Brier 0.2176195164, rule Brier 0.2205193309. Evaluation N=369. |
| First clue erased | pass | 0.000321205909222827 | 112 | Frequency Brier 0.2176195164, rule Brier 0.2172983105. Evaluation N=369. |
| Second clue erased | fail | -0.00020595615027888 | 186 | Frequency Brier 0.2176195164, rule Brier 0.2178254726. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00941033125365934 | 112 | Frequency Brier 0.2176195164, rule Brier 0.2270298477. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 22216

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000105479292662469 | 195 | Frequency Brier 0.2414290354, rule Brier 0.2413235561. Evaluation N=369. |
| First clue erased | pass | 2.29563984964765e-05 | 132 | Frequency Brier 0.2414290354, rule Brier 0.241406079. Evaluation N=369. |
| Second clue erased | pass | 9.43892630779208e-05 | 195 | Frequency Brier 0.2414290354, rule Brier 0.2413346461. Evaluation N=369. |
| Worse erasure for each case | fail | -0.000221306237270236 | 132 | Frequency Brier 0.2414290354, rule Brier 0.2416503416. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22221

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000717482677789233 | 195 | Frequency Brier 0.2176195164, rule Brier 0.2183369991. Evaluation N=369. |
| First clue erased | pass | 5.58841378467678e-05 | 132 | Frequency Brier 0.2176195164, rule Brier 0.2175636323. Evaluation N=369. |
| Second clue erased | pass | 0.000523688725839133 | 195 | Frequency Brier 0.2176195164, rule Brier 0.2170958277. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00440084776526842 | 132 | Frequency Brier 0.2176195164, rule Brier 0.2220203642. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 22226

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.00148010903133297 | 186 | Frequency Brier 0.2414290354, rule Brier 0.2399489264. Evaluation N=369. |
| First clue erased | pass | 3.92510103117139e-05 | 102 | Frequency Brier 0.2414290354, rule Brier 0.2413897844. Evaluation N=369. |
| Second clue erased | pass | 0.000845013646582515 | 186 | Frequency Brier 0.2414290354, rule Brier 0.2405840218. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00294688736459273 | 102 | Frequency Brier 0.2414290354, rule Brier 0.2443759228. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22231

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00223736887358666 | 186 | Frequency Brier 0.2176195164, rule Brier 0.2198568853. Evaluation N=369. |
| First clue erased | pass | 2.54905544527784e-05 | 102 | Frequency Brier 0.2176195164, rule Brier 0.2175940259. Evaluation N=369. |
| Second clue erased | pass | 0.00066117187251416 | 186 | Frequency Brier 0.2176195164, rule Brier 0.2169583446. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0065509402830318 | 102 | Frequency Brier 0.2176195164, rule Brier 0.2241704567. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 22236

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000375597647718884 | 198 | Frequency Brier 0.2414290354, rule Brier 0.241804633. Evaluation N=369. |
| First clue erased | pass | 1.97513040261221e-05 | 112 | Frequency Brier 0.2414290354, rule Brier 0.2414092841. Evaluation N=369. |
| Second clue erased | pass | 0.00174969660241228 | 198 | Frequency Brier 0.2414290354, rule Brier 0.2396793388. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00692031871898907 | 112 | Frequency Brier 0.2414290354, rule Brier 0.2483493541. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 22241

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased. Failed — Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000231793033194982 | 198 | Frequency Brier 0.2176195164, rule Brier 0.2173877234. Evaluation N=369. |
| First clue erased | pass | 7.68266043764121e-05 | 112 | Frequency Brier 0.2176195164, rule Brier 0.2175426898. Evaluation N=369. |
| Second clue erased | fail | -0.000975995575790395 | 198 | Frequency Brier 0.2176195164, rule Brier 0.218595512. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00670979920208081 | 112 | Frequency Brier 0.2176195164, rule Brier 0.2243293156. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 22246

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [an 18 ms pulse interval] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 9.06299853767334e-06 | 160 | Frequency Brier 0.2414290354, rule Brier 0.2414199724. Evaluation N=369. |
| First clue erased | pass | 4.36258942718426e-05 | 102 | Frequency Brier 0.2414290354, rule Brier 0.2413854095. Evaluation N=369. |
| Second clue erased | pass | 4.5069258118563e-05 | 132 | Frequency Brier 0.2414290354, rule Brier 0.2413839661. Evaluation N=369. |
| Worse erasure for each case | fail | -0.000507484084600857 | 102 | Frequency Brier 0.2414290354, rule Brier 0.2419365195. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22251

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [an 18 ms pulse interval] and [a ring topology]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased, Second clue erased. Failed — Both clues visible, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000273854583909855 | 160 | Frequency Brier 0.2176195164, rule Brier 0.217893371. Evaluation N=369. |
| First clue erased | pass | 9.56388591248358e-05 | 102 | Frequency Brier 0.2176195164, rule Brier 0.2175238776. Evaluation N=369. |
| Second clue erased | pass | 0.00012871493505151 | 132 | Frequency Brier 0.2176195164, rule Brier 0.2174908015. Evaluation N=369. |
| Worse erasure for each case | fail | -0.0016284718550971 | 102 | Frequency Brier 0.2176195164, rule Brier 0.2192479883. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 12 and UAD sphere coordinates (0.216216216216216, 0.648648648648649, -0.72972972972973).

## Phase 22256

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.00116074204076722 | 176 | Frequency Brier 0.2414290354, rule Brier 0.2425897774. Evaluation N=369. |
| First clue erased | fail | -0.000156054271862355 | 112 | Frequency Brier 0.2414290354, rule Brier 0.2415850897. Evaluation N=369. |
| Second clue erased | pass | 0.000111738961069335 | 132 | Frequency Brier 0.2414290354, rule Brier 0.2413172964. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00486468126164591 | 112 | Frequency Brier 0.2414290354, rule Brier 0.2462937167. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).

## Phase 22261

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Both clues visible, First clue erased, Second clue erased. Failed — Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | pass | 0.000561682879735487 | 176 | Frequency Brier 0.2176195164, rule Brier 0.2170578335. Evaluation N=369. |
| First clue erased | pass | 0.000920481536547085 | 112 | Frequency Brier 0.2176195164, rule Brier 0.2166990349. Evaluation N=369. |
| Second clue erased | pass | 0.000171704866980454 | 132 | Frequency Brier 0.2176195164, rule Brier 0.2174478116. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00341192432839404 | 112 | Frequency Brier 0.2176195164, rule Brier 0.2210314408. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 39 and UAD sphere coordinates (0.719101123595506, 0.539325842696629, -0.438202247191011).

## Phase 22266

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [a ring topology] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — First clue erased. Failed — Both clues visible, Second clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000900190407332413 | 166 | Frequency Brier 0.2414290354, rule Brier 0.2423292258. Evaluation N=369. |
| First clue erased | pass | 6.77565896539667e-05 | 112 | Frequency Brier 0.2414290354, rule Brier 0.2413612788. Evaluation N=369. |
| Second clue erased | fail | -0.00030685396486721 | 102 | Frequency Brier 0.2414290354, rule Brier 0.2417358894. Evaluation N=369. |
| Worse erasure for each case | fail | -0.00382812841566363 | 102 | Frequency Brier 0.2414290354, rule Brier 0.2452571638. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 22271

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [a ring topology] and [receiver-localized potassium]. Did the rule-based forecast beat the source-frequency baseline with two clues visible, each clue missing in turn, and the worse missing-clue choice per case?

**Conclusion.** Passed — Second clue erased. Failed — Both clues visible, First clue erased, Worse erasure for each case. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Both clues visible | fail | -0.000180326112127649 | 166 | Frequency Brier 0.2176195164, rule Brier 0.2177998425. Evaluation N=369. |
| First clue erased | fail | -8.68000543765568e-05 | 112 | Frequency Brier 0.2176195164, rule Brier 0.2177063165. Evaluation N=369. |
| Second clue erased | pass | 3.06609280109893e-05 | 102 | Frequency Brier 0.2176195164, rule Brier 0.2175888555. Evaluation N=369. |
| Worse erasure for each case | fail | -0.000405360595486098 | 102 | Frequency Brier 0.2176195164, rule Brier 0.218024877. Evaluation N=369. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for baseline Brier minus rule Brier. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** is a missing clue handled? Average the original rule forecast over its calibration distribution given the surviving clue. **If** the more damaging clue goes missing? The last check selects the higher loss for each evaluated case. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 3 and UAD sphere coordinates (0, 0.657534246575342, -0.753424657534246).
