# Membrane network and sham pulses · What the two-clue rule preserves

Every heading opens one four-test series. Score means largest within-rule rate discrepancy.

## Phase 21974

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.285479901558655 | 92 | Patterns 00,01,10,11 have 40/107, 51/106, 18/92, 37/94. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.195116279069767 | 85 | Patterns 00,01,10,11 have 36/85, 40/86, 27/100, 45/98. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.69047619047619 | 242 | 242/369 cases covered, 3/3 merged pairs compared. Largest gap at 001, 01 5/6 vs 10 1/7. |
| Worst one-label flip | fail | 0.206744186046512 | 85 | Patterns 00,01,10,11 have 36/85, 40/86, 27/100, 45/98. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21979

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.178179601787891 | 92 | Patterns 00,01,10,11 have 40/107, 26/106, 18/92, 23/94. Largest gap between 00 and 10. |
| Evaluation pattern gap | fail | 0.190971272229822 | 85 | Patterns 00,01,10,11 have 36/85, 20/86, 27/100, 33/98. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.361111111111111 | 242 | 242/369 cases covered, 3/3 merged pairs compared. Largest gap at 010, 00 7/12 vs 01 2/9. |
| Worst one-label flip | fail | 0.202735978112175 | 85 | Patterns 00,01,10,11 have 36/85, 20/86, 27/100, 33/98. Largest gap between 00 and 01. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 21984

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [coupling of at least one model unit] and [an 18 ms pulse interval]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap, Evaluation pattern gap. Failed — Largest matched evaluation gap, Worst one-label flip. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0737327188940092 | 62 | Patterns 00,01,10,11 have 61/143, 30/70, 44/124, 11/62. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0965406275140788 | 58 | Patterns 00,01,10,11 have 52/113, 24/58, 48/132, 24/66. Largest gap between 00 and 10. |
| Largest matched evaluation gap | fail | 0.287878787878788 | 270 | 270/369 cases covered, 3/3 merged pairs compared. Largest gap at 101, 00 5/6 vs 10 6/11. |
| Worst one-label flip | fail | 0.105390185036203 | 58 | Patterns 00,01,10,11 have 52/113, 24/58, 48/132, 24/66. Largest gap between 00 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 21989

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [coupling of at least one model unit] and [an 18 ms pulse interval]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Failed — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0400921658986175 | 62 | Patterns 00,01,10,11 have 44/143, 22/70, 34/124, 7/62. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0520292950869698 | 58 | Patterns 00,01,10,11 have 39/113, 17/58, 40/132, 20/66. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.285714285714286 | 270 | 270/369 cases covered, 3/3 merged pairs compared. Largest gap at 001, 01 3/7 vs 10 1/7. |
| Worst one-label flip | pass | 0.0692706743973146 | 58 | Patterns 00,01,10,11 have 39/113, 17/58, 40/132, 20/66. Largest gap between 00 and 01. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 37 and UAD sphere coordinates (0.790123456790123, 0.197530864197531, -0.580246913580247).

## Phase 21994

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [coupling of at least one model unit] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap. Failed — Calibration pattern gap, Largest matched evaluation gap, Worst one-label flip. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.261085676913015 | 47 | Patterns 00,01,10,11 have 62/158, 29/55, 37/139, 18/47. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0808642985758717 | 41 | Patterns 00,01,10,11 have 57/130, 19/41, 57/149, 15/49. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.292063492063492 | 295 | 295/369 cases covered, 3/3 merged pairs compared. Largest gap at 100, 00 18/35 vs 01 2/9. |
| Worst one-label flip | fail | 0.105254542478311 | 41 | Patterns 00,01,10,11 have 57/130, 19/41, 57/149, 15/49. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 21999

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [coupling of at least one model unit] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap, Worst one-label flip. Failed — Calibration pattern gap, Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.205755395683453 | 47 | Patterns 00,01,10,11 have 44/158, 22/55, 27/139, 14/47. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0260271730234081 | 41 | Patterns 00,01,10,11 have 42/130, 14/41, 47/149, 13/49. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.267543859649123 | 295 | 295/369 cases covered, 3/3 merged pairs compared. Largest gap at 000, 01 7/12 vs 10 12/38. |
| Worst one-label flip | pass | 0.0504174169258471 | 41 | Patterns 00,01,10,11 have 42/130, 14/41, 47/149, 13/49. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 10 and UAD sphere coordinates (0.242424242424242, 0.242424242424242, -0.939393939393939).

## Phase 22004

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [coupling of at least one model unit] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.145821100019573 | 55 | Patterns 00,01,10,11 have 68/156, 23/57, 38/131, 17/55. Largest gap between 00 and 10. |
| Evaluation pattern gap | fail | 0.143393761228156 | 39 | Patterns 00,01,10,11 have 56/132, 20/39, 58/157, 14/41. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.404761904761905 | 296 | 296/369 cases covered, 3/3 merged pairs compared. Largest gap at 100, 01 5/6 vs 10 18/42. |
| Worst one-label flip | fail | 0.169034786869182 | 39 | Patterns 00,01,10,11 have 56/132, 20/39, 58/157, 14/41. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22009

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [coupling of at least one model unit] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.183535762483131 | 55 | Patterns 00,01,10,11 have 56/156, 10/57, 30/131, 11/55. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.125291375291375 | 39 | Patterns 00,01,10,11 have 47/132, 9/39, 52/157, 8/41. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.371428571428571 | 296 | 296/369 cases covered, 3/3 merged pairs compared. Largest gap at 100, 00 13/35 vs 01 0/6. |
| Worst one-label flip | fail | 0.150932400932401 | 39 | Patterns 00,01,10,11 have 47/132, 9/39, 52/157, 8/41. Largest gap between 00 and 01. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22014

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.242647058823529 | 64 | Patterns 00,01,10,11 have 44/131, 14/68, 61/136, 27/64. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.141666666666667 | 60 | Patterns 00,01,10,11 have 43/125, 20/60, 57/120, 28/64. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.5 | 282 | 282/369 cases covered, 3/3 merged pairs compared. Largest gap at 001, 00 3/9 vs 10 5/6. |
| Worst one-label flip | fail | 0.158333333333333 | 60 | Patterns 00,01,10,11 have 43/125, 20/60, 57/120, 28/64. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22019

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap, Worst one-label flip. Failed — Calibration pattern gap, Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.129995509654243 | 64 | Patterns 00,01,10,11 have 44/131, 14/68, 34/136, 15/64. Largest gap between 00 and 01. |
| Evaluation pattern gap | pass | 0.044 | 60 | Patterns 00,01,10,11 have 43/125, 20/60, 36/120, 17/64. Largest gap between 00 and 10. |
| Largest matched evaluation gap | fail | 0.428571428571429 | 282 | 282/369 cases covered, 3/3 merged pairs compared. Largest gap at 001, 01 3/7 vs 10 0/6. |
| Worst one-label flip | pass | 0.0523333333333333 | 60 | Patterns 00,01,10,11 have 43/125, 20/60, 36/120, 17/64. Largest gap between 00 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 10 and UAD sphere coordinates (0.242424242424242, 0.242424242424242, -0.939393939393939).

## Phase 22024

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [mean added potassium of at least 0.4 mM] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.116946842344389 | 44 | Patterns 00,01,10,11 have 43/155, 15/44, 56/142, 32/58. Largest gap between 00 and 10. |
| Evaluation pattern gap | fail | 0.148624987125348 | 38 | Patterns 00,01,10,11 have 44/133, 19/52, 70/146, 15/38. Largest gap between 00 and 10. |
| Largest matched evaluation gap | fail | 0.5 | 311 | 311/369 cases covered, 3/3 merged pairs compared. Largest gap at 001, 00 3/9 vs 10 5/6. |
| Worst one-label flip | fail | 0.156143784117829 | 38 | Patterns 00,01,10,11 have 44/133, 19/52, 70/146, 15/38. Largest gap between 00 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22029

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [mean added potassium of at least 0.4 mM] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap, Worst one-label flip. Failed — Calibration pattern gap, Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.143725992317542 | 44 | Patterns 00,01,10,11 have 43/155, 15/44, 28/142, 21/58. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0571654373024236 | 38 | Patterns 00,01,10,11 have 44/133, 19/52, 45/146, 8/38. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.343434343434343 | 311 | 311/369 cases covered, 3/3 merged pairs compared. Largest gap at 110, 01 1/9 vs 10 10/22. |
| Worst one-label flip | pass | 0.0763962065331928 | 38 | Patterns 00,01,10,11 have 44/133, 19/52, 45/146, 8/38. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 10 and UAD sphere coordinates (0.242424242424242, 0.242424242424242, -0.939393939393939).

## Phase 22034

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.156643356643357 | 55 | Patterns 00,01,10,11 have 42/144, 16/55, 64/143, 24/57. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.12430613961312 | 39 | Patterns 00,01,10,11 have 50/144, 13/41, 64/145, 21/39. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.361111111111111 | 304 | 304/369 cases covered, 3/3 merged pairs compared. Largest gap at 001, 00 7/12 vs 10 2/9. |
| Worst one-label flip | fail | 0.148696383515559 | 39 | Patterns 00,01,10,11 have 50/144, 13/41, 64/145, 21/39. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22039

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Failed — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0167832167832168 | 55 | Patterns 00,01,10,11 have 42/144, 16/55, 44/143, 5/57. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0301490514905149 | 39 | Patterns 00,01,10,11 have 50/144, 13/41, 49/145, 4/39. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.361111111111111 | 304 | 304/369 cases covered, 3/3 merged pairs compared. Largest gap at 001, 00 7/12 vs 10 2/9. |
| Worst one-label flip | pass | 0.0545392953929539 | 39 | Patterns 00,01,10,11 have 50/144, 13/41, 49/145, 4/39. Largest gap between 00 and 01. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 37 and UAD sphere coordinates (0.790123456790123, 0.197530864197531, -0.580246913580247).

## Phase 22044

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [an 18 ms pulse interval] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap, Worst one-label flip. Failed — Calibration pattern gap, Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.218623481781377 | 37 | Patterns 00,01,10,11 have 73/202, 32/65, 26/95, 15/37. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0152625152625153 | 27 | Patterns 00,01,10,11 have 75/182, 25/63, 39/97, 9/27. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.292063492063492 | 332 | 332/369 cases covered, 3/3 merged pairs compared. Largest gap at 010, 00 18/35 vs 01 2/9. |
| Worst one-label flip | pass | 0.0311355311355311 | 27 | Patterns 00,01,10,11 have 75/182, 25/63, 39/97, 9/27. Largest gap between 00 and 01. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 10 and UAD sphere coordinates (0.242424242424242, 0.242424242424242, -0.939393939393939).

## Phase 22049

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [an 18 ms pulse interval] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap, Worst one-label flip. Failed — Calibration pattern gap, Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.190283400809717 | 37 | Patterns 00,01,10,11 have 54/202, 24/65, 17/95, 12/37. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0146520146520147 | 27 | Patterns 00,01,10,11 have 58/182, 21/63, 31/97, 6/27. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.232323232323232 | 332 | 332/369 cases covered, 3/3 merged pairs compared. Largest gap at 110, 01 2/9 vs 10 10/22. |
| Worst one-label flip | pass | 0.0305250305250305 | 27 | Patterns 00,01,10,11 have 58/182, 21/63, 31/97, 6/27. Largest gap between 00 and 01. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 10 and UAD sphere coordinates (0.242424242424242, 0.242424242424242, -0.939393939393939).

## Phase 22054

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [an 18 ms pulse interval] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Failed — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0959939531368103 | 34 | Patterns 00,01,10,11 have 76/189, 29/78, 30/98, 11/34. Largest gap between 00 and 10. |
| Evaluation pattern gap | pass | 0.0663829787234042 | 30 | Patterns 00,01,10,11 have 77/195, 23/50, 37/94, 11/30. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.433333333333333 | 301 | 301/369 cases covered, 3/3 merged pairs compared. Largest gap at 010, 01 5/6 vs 10 8/20. |
| Worst one-label flip | pass | 0.0863829787234043 | 30 | Patterns 00,01,10,11 have 77/195, 23/50, 37/94, 11/30. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 37 and UAD sphere coordinates (0.790123456790123, 0.197530864197531, -0.580246913580247).

## Phase 22059

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [an 18 ms pulse interval] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.104802604802605 | 34 | Patterns 00,01,10,11 have 61/189, 17/78, 25/98, 4/34. Largest gap between 00 and 01. |
| Evaluation pattern gap | fail | 0.128717948717949 | 30 | Patterns 00,01,10,11 have 68/195, 11/50, 31/94, 6/30. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.371428571428571 | 301 | 301/369 cases covered, 3/3 merged pairs compared. Largest gap at 010, 00 13/35 vs 01 0/6. |
| Worst one-label flip | fail | 0.148717948717949 | 30 | Patterns 00,01,10,11 have 68/195, 11/50, 31/94, 6/30. Largest gap between 00 and 01. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22064

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: both [a ring topology] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap, Worst one-label flip. Failed — Calibration pattern gap, Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.131993006993007 | 24 | Patterns 00,01,10,11 have 70/209, 29/88, 36/78, 11/24. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0649350649350649 | 24 | Patterns 00,01,10,11 have 90/223, 24/56, 24/66, 10/24. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.611111111111111 | 310 | 310/369 cases covered, 3/3 merged pairs compared. Largest gap at 010, 01 5/6 vs 10 2/9. |
| Worst one-label flip | pass | 0.0827922077922078 | 24 | Patterns 00,01,10,11 have 90/223, 24/56, 24/66, 10/24. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 10 and UAD sphere coordinates (0.242424242424242, 0.242424242424242, -0.939393939393939).

## Phase 22069

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: both [a ring topology] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.214160839160839 | 24 | Patterns 00,01,10,11 have 56/209, 15/88, 30/78, 6/24. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.153347213324792 | 24 | Patterns 00,01,10,11 have 78/223, 11/56, 21/66, 6/24. Largest gap between 00 and 01. |
| Largest matched evaluation gap | fail | 0.454545454545455 | 310 | 310/369 cases covered, 3/3 merged pairs compared. Largest gap at 111, 00 10/22 vs 01 0/6. |
| Worst one-label flip | fail | 0.171204356181935 | 24 | Patterns 00,01,10,11 have 78/223, 11/56, 21/66, 6/24. Largest gap between 00 and 01. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22074

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.285479901558655 | 92 | Patterns 00,01,10,11 have 40/107, 51/106, 18/92, 37/94. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.195116279069767 | 85 | Patterns 00,01,10,11 have 36/85, 40/86, 27/100, 45/98. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.69047619047619 | 255 | 255/369 cases covered, 3/3 merged pairs compared. Largest gap at 001, 01 5/6 vs 10 1/7. |
| Worst one-label flip | fail | 0.206744186046512 | 85 | Patterns 00,01,10,11 have 36/85, 40/86, 27/100, 45/98. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22079

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap. Failed — Evaluation pattern gap, Largest matched evaluation gap, Worst one-label flip. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.049630844954881 | 92 | Patterns 00,01,10,11 have 40/107, 26/106, 18/92, 23/94. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.104176554342667 | 85 | Patterns 00,01,10,11 have 36/85, 20/86, 27/100, 33/98. Largest gap between 01 and 11. |
| Largest matched evaluation gap | fail | 0.333333333333333 | 255 | 255/369 cases covered, 3/3 merged pairs compared. Largest gap at 101, 10 2/6 vs 11 0/6. |
| Worst one-label flip | fail | 0.115804461319411 | 85 | Patterns 00,01,10,11 have 36/85, 20/86, 27/100, 33/98. Largest gap between 01 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 27 and UAD sphere coordinates (0.657534246575342, 0, -0.753424657534246).

## Phase 22084

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap, Worst one-label flip. Failed — Calibration pattern gap, Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.251152073732719 | 62 | Patterns 00,01,10,11 have 61/143, 30/70, 44/124, 11/62. Largest gap between 01 and 11. |
| Evaluation pattern gap | pass | 0.0501567398119122 | 58 | Patterns 00,01,10,11 have 52/113, 24/58, 48/132, 24/66. Largest gap between 01 and 11. |
| Largest matched evaluation gap | fail | 0.285714285714286 | 216 | 216/369 cases covered, 3/3 merged pairs compared. Largest gap at 001, 01 3/7 vs 10 1/7. |
| Worst one-label flip | pass | 0.0673981191222571 | 58 | Patterns 00,01,10,11 have 52/113, 24/58, 48/132, 24/66. Largest gap between 01 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 10 and UAD sphere coordinates (0.242424242424242, 0.242424242424242, -0.939393939393939).

## Phase 22089

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap, Worst one-label flip. Failed — Calibration pattern gap, Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.201382488479263 | 62 | Patterns 00,01,10,11 have 44/143, 22/70, 34/124, 7/62. Largest gap between 01 and 11. |
| Evaluation pattern gap | pass | 0.00992685475444096 | 58 | Patterns 00,01,10,11 have 39/113, 17/58, 40/132, 20/66. Largest gap between 01 and 11. |
| Largest matched evaluation gap | fail | 0.285714285714286 | 216 | 216/369 cases covered, 3/3 merged pairs compared. Largest gap at 001, 01 3/7 vs 10 1/7. |
| Worst one-label flip | pass | 0.0271682340647858 | 58 | Patterns 00,01,10,11 have 39/113, 17/58, 40/132, 20/66. Largest gap between 01 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 10 and UAD sphere coordinates (0.242424242424242, 0.242424242424242, -0.939393939393939).

## Phase 22094

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [coupling of at least one model unit] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.261085676913015 | 47 | Patterns 00,01,10,11 have 62/158, 29/55, 37/139, 18/47. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.15729218516675 | 41 | Patterns 00,01,10,11 have 57/130, 19/41, 57/149, 15/49. Largest gap between 01 and 11. |
| Largest matched evaluation gap | insufficient | — | 181 | 181/369 cases covered, 3/3 merged pairs compared. |
| Worst one-label flip | fail | 0.181682429069189 | 41 | Patterns 00,01,10,11 have 57/130, 19/41, 57/149, 15/49. Largest gap between 01 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 6 and UAD sphere coordinates (0, 0.96, -0.28).

## Phase 22099

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [coupling of at least one model unit] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap. Failed — Calibration pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.205755395683453 | 47 | Patterns 00,01,10,11 have 44/158, 22/55, 27/139, 14/47. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0761572921851667 | 41 | Patterns 00,01,10,11 have 42/130, 14/41, 47/149, 13/49. Largest gap between 01 and 11. |
| Largest matched evaluation gap | insufficient | — | 181 | 181/369 cases covered, 3/3 merged pairs compared. |
| Worst one-label flip | fail | 0.100547536087606 | 41 | Patterns 00,01,10,11 have 42/130, 14/41, 47/149, 13/49. Largest gap between 01 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 15 and UAD sphere coordinates (0.158415841584158, 0.95049504950495, -0.267326732673267).

## Phase 22104

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.113432436051962 | 55 | Patterns 00,01,10,11 have 68/156, 23/57, 38/131, 17/55. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.171357098186366 | 39 | Patterns 00,01,10,11 have 56/132, 20/39, 58/157, 14/41. Largest gap between 01 and 11. |
| Largest matched evaluation gap | fail | 0.404761904761905 | 207 | 207/369 cases covered, 3/3 merged pairs compared. Largest gap at 100, 01 5/6 vs 10 18/42. |
| Worst one-label flip | fail | 0.196998123827392 | 39 | Patterns 00,01,10,11 have 56/132, 20/39, 58/157, 14/41. Largest gap between 01 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22109

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [coupling of at least one model unit] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap. Failed — Evaluation pattern gap, Largest matched evaluation gap, Worst one-label flip. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0535690370965582 | 55 | Patterns 00,01,10,11 have 56/156, 10/57, 30/131, 11/55. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.13608823986329 | 39 | Patterns 00,01,10,11 have 47/132, 9/39, 52/157, 8/41. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 0.454545454545455 | 207 | 207/369 cases covered, 3/3 merged pairs compared. Largest gap at 110, 10 10/22 vs 11 0/6. |
| Worst one-label flip | fail | 0.160478483765729 | 39 | Patterns 00,01,10,11 have 47/132, 9/39, 52/157, 8/41. Largest gap between 10 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 27 and UAD sphere coordinates (0.657534246575342, 0, -0.753424657534246).

## Phase 22114

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.242647058823529 | 64 | Patterns 00,01,10,11 have 44/131, 14/68, 61/136, 27/64. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.141666666666667 | 60 | Patterns 00,01,10,11 have 43/125, 20/60, 57/120, 28/64. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.404761904761905 | 205 | 205/369 cases covered, 3/3 merged pairs compared. Largest gap at 001, 01 3/7 vs 10 5/6. |
| Worst one-label flip | fail | 0.158333333333333 | 60 | Patterns 00,01,10,11 have 43/125, 20/60, 57/120, 28/64. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22119

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Failed — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0441176470588235 | 64 | Patterns 00,01,10,11 have 44/131, 14/68, 34/136, 15/64. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0677083333333333 | 60 | Patterns 00,01,10,11 have 43/125, 20/60, 36/120, 17/64. Largest gap between 01 and 11. |
| Largest matched evaluation gap | fail | 0.428571428571429 | 205 | 205/369 cases covered, 3/3 merged pairs compared. Largest gap at 001, 01 3/7 vs 10 0/6. |
| Worst one-label flip | pass | 0.084375 | 60 | Patterns 00,01,10,11 have 43/125, 20/60, 36/120, 17/64. Largest gap between 01 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 37 and UAD sphere coordinates (0.790123456790123, 0.197530864197531, -0.580246913580247).

## Phase 22124

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.210815047021944 | 44 | Patterns 00,01,10,11 have 43/155, 15/44, 56/142, 32/58. Largest gap between 01 and 11. |
| Evaluation pattern gap | fail | 0.114067439409905 | 38 | Patterns 00,01,10,11 have 44/133, 19/52, 70/146, 15/38. Largest gap between 01 and 10. |
| Largest matched evaluation gap | insufficient | — | 182 | 182/369 cases covered, 3/3 merged pairs compared. |
| Worst one-label flip | fail | 0.133298208640674 | 38 | Patterns 00,01,10,11 have 44/133, 19/52, 70/146, 15/38. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 6 and UAD sphere coordinates (0, 0.96, -0.28).

## Phase 22129

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.164885866925692 | 44 | Patterns 00,01,10,11 have 43/155, 15/44, 28/142, 21/58. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.154858299595142 | 38 | Patterns 00,01,10,11 have 44/133, 19/52, 45/146, 8/38. Largest gap between 01 and 11. |
| Largest matched evaluation gap | insufficient | — | 182 | 182/369 cases covered, 3/3 merged pairs compared. |
| Worst one-label flip | fail | 0.181174089068826 | 38 | Patterns 00,01,10,11 have 44/133, 19/52, 45/146, 8/38. Largest gap between 01 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 6 and UAD sphere coordinates (0, 0.96, -0.28).

## Phase 22134

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.156643356643357 | 55 | Patterns 00,01,10,11 have 42/144, 16/55, 64/143, 24/57. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.221388367729831 | 39 | Patterns 00,01,10,11 have 50/144, 13/41, 64/145, 21/39. Largest gap between 01 and 11. |
| Largest matched evaluation gap | fail | 0.5 | 200 | 200/369 cases covered, 3/3 merged pairs compared. Largest gap at 000, 01 3/9 vs 11 5/6. |
| Worst one-label flip | fail | 0.247029393370857 | 39 | Patterns 00,01,10,11 have 50/144, 13/41, 64/145, 21/39. Largest gap between 01 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22139

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.219973009446694 | 55 | Patterns 00,01,10,11 have 42/144, 16/55, 44/143, 5/57. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.235366931918656 | 39 | Patterns 00,01,10,11 have 50/144, 13/41, 49/145, 4/39. Largest gap between 10 and 11. |
| Largest matched evaluation gap | fail | 0.454545454545455 | 200 | 200/369 cases covered, 3/3 merged pairs compared. Largest gap at 110, 10 10/22 vs 11 0/6. |
| Worst one-label flip | fail | 0.261007957559682 | 39 | Patterns 00,01,10,11 have 50/144, 13/41, 49/145, 4/39. Largest gap between 10 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22144

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [an 18 ms pulse interval] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap. Failed — Calibration pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.218623481781377 | 37 | Patterns 00,01,10,11 have 73/202, 32/65, 26/95, 15/37. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0687285223367698 | 27 | Patterns 00,01,10,11 have 75/182, 25/63, 39/97, 9/27. Largest gap between 10 and 11. |
| Largest matched evaluation gap | insufficient | — | 141 | 141/369 cases covered, 3/3 merged pairs compared. |
| Worst one-label flip | fail | 0.105765559373807 | 27 | Patterns 00,01,10,11 have 75/182, 25/63, 39/97, 9/27. Largest gap between 10 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 15 and UAD sphere coordinates (0.158415841584158, 0.95049504950495, -0.267326732673267).

## Phase 22149

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [an 18 ms pulse interval] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.190283400809717 | 37 | Patterns 00,01,10,11 have 54/202, 24/65, 17/95, 12/37. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.111111111111111 | 27 | Patterns 00,01,10,11 have 58/182, 21/63, 31/97, 6/27. Largest gap between 01 and 11. |
| Largest matched evaluation gap | insufficient | — | 141 | 141/369 cases covered, 3/3 merged pairs compared. |
| Worst one-label flip | fail | 0.148148148148148 | 27 | Patterns 00,01,10,11 have 58/182, 21/63, 31/97, 6/27. Largest gap between 01 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 6 and UAD sphere coordinates (0, 0.96, -0.28).

## Phase 22154

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap, Evaluation pattern gap. Failed — Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.06567242281528 | 34 | Patterns 00,01,10,11 have 76/189, 29/78, 30/98, 11/34. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0933333333333333 | 30 | Patterns 00,01,10,11 have 77/195, 23/50, 37/94, 11/30. Largest gap between 01 and 11. |
| Largest matched evaluation gap | insufficient | — | 141 | 141/369 cases covered, 3/3 merged pairs compared. |
| Worst one-label flip | fail | 0.126666666666667 | 30 | Patterns 00,01,10,11 have 77/195, 23/50, 37/94, 11/30. Largest gap between 01 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 42 and UAD sphere coordinates (0.551724137931034, 0.827586206896552, -0.103448275862069).

## Phase 22159

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [an 18 ms pulse interval] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.137454981992797 | 34 | Patterns 00,01,10,11 have 61/189, 17/78, 25/98, 4/34. Largest gap between 10 and 11. |
| Evaluation pattern gap | fail | 0.129787234042553 | 30 | Patterns 00,01,10,11 have 68/195, 11/50, 31/94, 6/30. Largest gap between 10 and 11. |
| Largest matched evaluation gap | insufficient | — | 141 | 141/369 cases covered, 3/3 merged pairs compared. |
| Worst one-label flip | fail | 0.163120567375887 | 30 | Patterns 00,01,10,11 have 68/195, 11/50, 31/94, 6/30. Largest gap between 10 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 6 and UAD sphere coordinates (0, 0.96, -0.28).

## Phase 22164

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: at least one of [a ring topology] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap, Worst one-label flip. Failed — Calibration pattern gap. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.131993006993007 | 24 | Patterns 00,01,10,11 have 70/209, 29/88, 36/78, 11/24. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0649350649350649 | 24 | Patterns 00,01,10,11 have 90/223, 24/56, 24/66, 10/24. Largest gap between 01 and 10. |
| Largest matched evaluation gap | insufficient | — | 105 | 105/369 cases covered, 3/3 merged pairs compared. |
| Worst one-label flip | pass | 0.0946969696969697 | 24 | Patterns 00,01,10,11 have 90/223, 24/56, 24/66, 10/24. Largest gap between 10 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 16 and UAD sphere coordinates (0.140350877192982, 0.982456140350877, -0.12280701754386).

## Phase 22169

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: at least one of [a ring topology] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.214160839160839 | 24 | Patterns 00,01,10,11 have 56/209, 15/88, 30/78, 6/24. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.121753246753247 | 24 | Patterns 00,01,10,11 have 78/223, 11/56, 21/66, 6/24. Largest gap between 01 and 10. |
| Largest matched evaluation gap | insufficient | — | 105 | 105/369 cases covered, 3/3 merged pairs compared. |
| Worst one-label flip | fail | 0.13961038961039 | 24 | Patterns 00,01,10,11 have 78/223, 11/56, 21/66, 6/24. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 6 and UAD sphere coordinates (0, 0.96, -0.28).

## Phase 22174

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.285479901558655 | 92 | Patterns 00,01,10,11 have 40/107, 51/106, 18/92, 37/94. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.195116279069767 | 85 | Patterns 00,01,10,11 have 36/85, 40/86, 27/100, 45/98. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.69047619047619 | 326 | 326/369 cases covered, 2/2 merged pairs compared. Largest gap at 001, 01 5/6 vs 10 1/7. |
| Worst one-label flip | fail | 0.206744186046512 | 85 | Patterns 00,01,10,11 have 36/85, 40/86, 27/100, 45/98. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22179

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [coupling of at least one model unit] and [mean added potassium of at least 0.4 mM]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap, Worst one-label flip. Failed — Calibration pattern gap, Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.129150924637105 | 92 | Patterns 00,01,10,11 have 40/107, 26/106, 18/92, 23/94. Largest gap between 00 and 11. |
| Evaluation pattern gap | pass | 0.0867947178871549 | 85 | Patterns 00,01,10,11 have 36/85, 20/86, 27/100, 33/98. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.428571428571429 | 326 | 326/369 cases covered, 2/2 merged pairs compared. Largest gap at 101, 00 3/7 vs 11 0/6. |
| Worst one-label flip | pass | 0.0985594237695078 | 85 | Patterns 00,01,10,11 have 36/85, 20/86, 27/100, 33/98. Largest gap between 00 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 10 and UAD sphere coordinates (0.242424242424242, 0.242424242424242, -0.939393939393939).

## Phase 22184

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap. Failed — Calibration pattern gap, Largest matched evaluation gap, Worst one-label flip. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.249154071734717 | 62 | Patterns 00,01,10,11 have 61/143, 30/70, 44/124, 11/62. Largest gap between 00 and 11. |
| Evaluation pattern gap | pass | 0.0965406275140788 | 58 | Patterns 00,01,10,11 have 52/113, 24/58, 48/132, 24/66. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.5 | 285 | 285/369 cases covered, 2/2 merged pairs compared. Largest gap at 101, 00 5/6 vs 11 2/6. |
| Worst one-label flip | fail | 0.111692142665594 | 58 | Patterns 00,01,10,11 have 52/113, 24/58, 48/132, 24/66. Largest gap between 00 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 22189

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [coupling of at least one model unit] and [an 18 ms pulse interval]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap, Worst one-label flip. Failed — Calibration pattern gap, Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.194789081885856 | 62 | Patterns 00,01,10,11 have 44/143, 22/70, 34/124, 7/62. Largest gap between 00 and 11. |
| Evaluation pattern gap | pass | 0.0421024403325288 | 58 | Patterns 00,01,10,11 have 39/113, 17/58, 40/132, 20/66. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.472222222222222 | 285 | 285/369 cases covered, 2/2 merged pairs compared. Largest gap at 010, 00 7/12 vs 11 1/9. |
| Worst one-label flip | pass | 0.057253955484044 | 58 | Patterns 00,01,10,11 have 39/113, 17/58, 40/132, 20/66. Largest gap between 00 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 10 and UAD sphere coordinates (0.242424242424242, 0.242424242424242, -0.939393939393939).

## Phase 22194

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [coupling of at least one model unit] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.261085676913015 | 47 | Patterns 00,01,10,11 have 62/158, 29/55, 37/139, 18/47. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.132339089481947 | 41 | Patterns 00,01,10,11 have 57/130, 19/41, 57/149, 15/49. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.288888888888889 | 250 | 250/369 cases covered, 2/2 merged pairs compared. Largest gap at 010, 00 6/15 vs 11 1/9. |
| Worst one-label flip | fail | 0.152747252747253 | 41 | Patterns 00,01,10,11 have 57/130, 19/41, 57/149, 15/49. Largest gap between 00 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22199

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [coupling of at least one model unit] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap, Worst one-label flip. Failed — Calibration pattern gap, Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.205755395683453 | 47 | Patterns 00,01,10,11 have 44/158, 22/55, 27/139, 14/47. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0577708006279435 | 41 | Patterns 00,01,10,11 have 42/130, 14/41, 47/149, 13/49. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.288888888888889 | 250 | 250/369 cases covered, 2/2 merged pairs compared. Largest gap at 010, 00 6/15 vs 11 1/9. |
| Worst one-label flip | pass | 0.0781789638932496 | 41 | Patterns 00,01,10,11 have 42/130, 14/41, 47/149, 13/49. Largest gap between 00 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 10 and UAD sphere coordinates (0.242424242424242, 0.242424242424242, -0.939393939393939).

## Phase 22204

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.126806526806527 | 55 | Patterns 00,01,10,11 have 68/156, 23/57, 38/131, 17/55. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.143393761228156 | 39 | Patterns 00,01,10,11 have 56/132, 20/39, 58/157, 14/41. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.416666666666667 | 285 | 285/369 cases covered, 2/2 merged pairs compared. Largest gap at 001, 00 7/12 vs 11 1/6. |
| Worst one-label flip | fail | 0.169034786869182 | 39 | Patterns 00,01,10,11 have 56/132, 20/39, 58/157, 14/41. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22209

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [coupling of at least one model unit] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.158974358974359 | 55 | Patterns 00,01,10,11 have 56/156, 10/57, 30/131, 11/55. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.160938654841094 | 39 | Patterns 00,01,10,11 have 47/132, 9/39, 52/157, 8/41. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.416666666666667 | 285 | 285/369 cases covered, 2/2 merged pairs compared. Largest gap at 001, 00 7/12 vs 11 1/6. |
| Worst one-label flip | fail | 0.185328898743533 | 39 | Patterns 00,01,10,11 have 47/132, 9/39, 52/157, 8/41. Largest gap between 00 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22214

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.242647058823529 | 64 | Patterns 00,01,10,11 have 44/131, 14/68, 61/136, 27/64. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.141666666666667 | 60 | Patterns 00,01,10,11 have 43/125, 20/60, 57/120, 28/64. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.404761904761905 | 284 | 284/369 cases covered, 2/2 merged pairs compared. Largest gap at 001, 01 3/7 vs 10 5/6. |
| Worst one-label flip | fail | 0.158333333333333 | 60 | Patterns 00,01,10,11 have 43/125, 20/60, 57/120, 28/64. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22219

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [an 18 ms pulse interval]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap, Worst one-label flip. Failed — Calibration pattern gap, Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.10150286259542 | 64 | Patterns 00,01,10,11 have 44/131, 14/68, 34/136, 15/64. Largest gap between 00 and 11. |
| Evaluation pattern gap | pass | 0.078375 | 60 | Patterns 00,01,10,11 have 43/125, 20/60, 36/120, 17/64. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.428571428571429 | 284 | 284/369 cases covered, 2/2 merged pairs compared. Largest gap at 001, 01 3/7 vs 10 0/6. |
| Worst one-label flip | pass | 0.094 | 60 | Patterns 00,01,10,11 have 43/125, 20/60, 36/120, 17/64. Largest gap between 00 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 10 and UAD sphere coordinates (0.242424242424242, 0.242424242424242, -0.939393939393939).

## Phase 22224

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.274304783092325 | 44 | Patterns 00,01,10,11 have 43/155, 15/44, 56/142, 32/58. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.114067439409905 | 38 | Patterns 00,01,10,11 have 44/133, 19/52, 70/146, 15/38. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.388888888888889 | 257 | 257/369 cases covered, 2/2 merged pairs compared. Largest gap at 110, 01 1/9 vs 10 11/22. |
| Worst one-label flip | fail | 0.133298208640674 | 38 | Patterns 00,01,10,11 have 44/133, 19/52, 70/146, 15/38. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22229

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.143725992317542 | 44 | Patterns 00,01,10,11 have 43/155, 15/44, 28/142, 21/58. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.120300751879699 | 38 | Patterns 00,01,10,11 have 44/133, 19/52, 45/146, 8/38. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.343434343434343 | 257 | 257/369 cases covered, 2/2 merged pairs compared. Largest gap at 110, 01 1/9 vs 10 10/22. |
| Worst one-label flip | fail | 0.146616541353383 | 38 | Patterns 00,01,10,11 have 44/133, 19/52, 45/146, 8/38. Largest gap between 00 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22234

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.156643356643357 | 55 | Patterns 00,01,10,11 have 42/144, 16/55, 64/143, 24/57. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.191239316239316 | 39 | Patterns 00,01,10,11 have 50/144, 13/41, 64/145, 21/39. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.480392156862745 | 292 | 292/369 cases covered, 2/2 merged pairs compared. Largest gap at 000, 00 12/34 vs 11 5/6. |
| Worst one-label flip | fail | 0.216880341880342 | 39 | Patterns 00,01,10,11 have 50/144, 13/41, 64/145, 21/39. Largest gap between 00 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22239

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [mean added potassium of at least 0.4 mM] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.203947368421053 | 55 | Patterns 00,01,10,11 have 42/144, 16/55, 44/143, 5/57. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.24465811965812 | 39 | Patterns 00,01,10,11 have 50/144, 13/41, 49/145, 4/39. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.583333333333333 | 292 | 292/369 cases covered, 2/2 merged pairs compared. Largest gap at 001, 00 7/12 vs 11 0/5. |
| Worst one-label flip | fail | 0.270299145299145 | 39 | Patterns 00,01,10,11 have 50/144, 13/41, 49/145, 4/39. Largest gap between 00 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22244

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [an 18 ms pulse interval] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap. Failed — Calibration pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.218623481781377 | 37 | Patterns 00,01,10,11 have 73/202, 32/65, 26/95, 15/37. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0787545787545788 | 27 | Patterns 00,01,10,11 have 75/182, 25/63, 39/97, 9/27. Largest gap between 00 and 11. |
| Largest matched evaluation gap | insufficient | — | 179 | 179/369 cases covered, 2/2 merged pairs compared. |
| Worst one-label flip | fail | 0.115791615791616 | 27 | Patterns 00,01,10,11 have 75/182, 25/63, 39/97, 9/27. Largest gap between 00 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 15 and UAD sphere coordinates (0.158415841584158, 0.95049504950495, -0.267326732673267).

## Phase 22249

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [an 18 ms pulse interval] and [a ring topology]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap. Failed — Calibration pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.190283400809717 | 37 | Patterns 00,01,10,11 have 54/202, 24/65, 17/95, 12/37. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0964590964590965 | 27 | Patterns 00,01,10,11 have 58/182, 21/63, 31/97, 6/27. Largest gap between 00 and 11. |
| Largest matched evaluation gap | insufficient | — | 179 | 179/369 cases covered, 2/2 merged pairs compared. |
| Worst one-label flip | fail | 0.133496133496133 | 27 | Patterns 00,01,10,11 have 58/182, 21/63, 31/97, 6/27. Largest gap between 00 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 15 and UAD sphere coordinates (0.158415841584158, 0.95049504950495, -0.267326732673267).

## Phase 22254

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Failed — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | pass | 0.0785869903516962 | 34 | Patterns 00,01,10,11 have 76/189, 29/78, 30/98, 11/34. Largest gap between 00 and 11. |
| Evaluation pattern gap | pass | 0.0663829787234042 | 30 | Patterns 00,01,10,11 have 77/195, 23/50, 37/94, 11/30. Largest gap between 01 and 10. |
| Largest matched evaluation gap | fail | 0.433333333333333 | 255 | 255/369 cases covered, 2/2 merged pairs compared. Largest gap at 010, 01 5/6 vs 10 8/20. |
| Worst one-label flip | pass | 0.0863829787234043 | 30 | Patterns 00,01,10,11 have 77/195, 23/50, 37/94, 11/30. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 37 and UAD sphere coordinates (0.790123456790123, 0.197530864197531, -0.580246913580247).

## Phase 22259

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [an 18 ms pulse interval] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.205104263927793 | 34 | Patterns 00,01,10,11 have 61/189, 17/78, 25/98, 4/34. Largest gap between 00 and 11. |
| Evaluation pattern gap | fail | 0.148717948717949 | 30 | Patterns 00,01,10,11 have 68/195, 11/50, 31/94, 6/30. Largest gap between 00 and 11. |
| Largest matched evaluation gap | fail | 0.357142857142857 | 255 | 255/369 cases covered, 2/2 merged pairs compared. Largest gap at 110, 00 15/42 vs 11 0/6. |
| Worst one-label flip | fail | 0.182051282051282 | 30 | Patterns 00,01,10,11 have 68/195, 11/50, 31/94, 6/30. Largest gap between 00 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 22264

Membrane network and sham pulses. Outcome: at least one receiver spike under stimulation. Rule: exactly one of [a ring topology] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Passed — Evaluation pattern gap, Worst one-label flip. Failed — Calibration pattern gap. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.131993006993007 | 24 | Patterns 00,01,10,11 have 70/209, 29/88, 36/78, 11/24. Largest gap between 01 and 10. |
| Evaluation pattern gap | pass | 0.0649350649350649 | 24 | Patterns 00,01,10,11 have 90/223, 24/56, 24/66, 10/24. Largest gap between 01 and 10. |
| Largest matched evaluation gap | insufficient | — | 178 | 178/369 cases covered, 2/2 merged pairs compared. |
| Worst one-label flip | pass | 0.0827922077922078 | 24 | Patterns 00,01,10,11 have 90/223, 24/56, 24/66, 10/24. Largest gap between 01 and 10. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? at least one receiver spike under stimulation. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 16 and UAD sphere coordinates (0.140350877192982, 0.982456140350877, -0.12280701754386).

## Phase 22269

Membrane network and sham pulses. Outcome: more receiver spikes under stimulation than under sham. Rule: exactly one of [a ring topology] and [receiver-localized potassium]. Did keeping only the rule preserve the outcome rates of the four underlying patterns within ten percentage points across the sensitivity checks?

**Conclusion.** Failed — Calibration pattern gap, Evaluation pattern gap, Worst one-label flip. Too little support — Largest matched evaluation gap. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Calibration pattern gap | fail | 0.214160839160839 | 24 | Patterns 00,01,10,11 have 56/209, 15/88, 30/78, 6/24. Largest gap between 01 and 10. |
| Evaluation pattern gap | fail | 0.121753246753247 | 24 | Patterns 00,01,10,11 have 78/223, 11/56, 21/66, 6/24. Largest gap between 01 and 10. |
| Largest matched evaluation gap | insufficient | — | 178 | 178/369 cases covered, 2/2 merged pairs compared. |
| Worst one-label flip | fail | 0.14144245142003 | 24 | Patterns 00,01,10,11 have 78/223, 11/56, 21/66, 6/24. Largest gap between 00 and 11. |

**Who** supplied the observations? Membrane network and sham pulses. **What** was tested? more receiver spikes under stimulation than under sham. **Where** can the source be traced? `results/ion_action/membrane.tsv`. **Why** was this the decision? The four checks above use the registered criterion for largest within-rule rate discrepancy. **When** were the records split? Use fine integrator dt=0.01. Hash complete distinct configurations to separate calibration and evaluation. These are paired model runs. **How** much information does merging patterns discard? The largest merged-pair gap is measured in probability units. **If** one recorded outcome were wrong? The last check allows one target bit to flip. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 6 and UAD sphere coordinates (0, 0.96, -0.28).
