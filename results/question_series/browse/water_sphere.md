# Water exchange around an ion pair · Spherical versus ordinary pooling

Every heading opens one four-test series. Score means ordinary loss minus spherical loss.

## Phase 20475

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: both [at least two earlier cone waters] and [at least two current cone waters]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00123633657283401 | 126 | Ordinary 0.2174803837, sphere 0.2162440472. Source rule groups 210/430, 111/126. Destination 216/426, 129/143. |
| Forward log loss | pass | 0.00317610258099521 | 126 | Ordinary 0.6239672685, sphere 0.6207911659. Source rule groups 210/430, 111/126. Destination 216/426, 129/143. |
| Reverse Brier loss | pass | 0.000885457542724843 | 126 | Ordinary 0.2243320386, sphere 0.2234465811. Source rule groups 216/426, 129/143. Destination 210/430, 111/126. |
| Reverse log loss | pass | 0.0024563737505422 | 126 | Ordinary 0.6375002589, sphere 0.6350438851. Source rule groups 216/426, 129/143. Destination 210/430, 111/126. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20480

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: both [at least two earlier cone waters] and [at least two current cone waters]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 8.61575371622625e-05 | 126 | Ordinary 0.2369927859, sphere 0.2369066283. Source rule groups 173/430, 86/126. Destination 162/426, 94/143. |
| Forward log loss | pass | 0.000176108008286269 | 126 | Ordinary 0.6669969199, sphere 0.6668208119. Source rule groups 173/430, 86/126. Destination 162/426, 94/143. |
| Reverse Brier loss | pass | 7.3193974500535e-05 | 126 | Ordinary 0.2389958681, sphere 0.2389226741. Source rule groups 162/426, 94/143. Destination 173/430, 86/126. |
| Reverse log loss | pass | 0.000148247923530076 | 126 | Ordinary 0.6710260838, sphere 0.6708778359. Source rule groups 162/426, 94/143. Destination 173/430, 86/126. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20485

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: both [at least two earlier cone waters] and [six or more waters in the full shell]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss, Reverse log loss. Failed — Reverse Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 9.0100742635546e-05 | 161 | Ordinary 0.2316822699, sphere 0.2315921691. Source rule groups 209/395, 112/161. Destination 197/377, 148/192. |
| Forward log loss | pass | 0.000195023419364726 | 161 | Ordinary 0.6557258901, sphere 0.6555308666. Source rule groups 209/395, 112/161. Destination 197/377, 148/192. |
| Reverse Brier loss | fail | -4.8087031959132e-07 | 161 | Ordinary 0.2392113692, sphere 0.2392118501. Source rule groups 197/377, 148/192. Destination 209/395, 112/161. |
| Reverse log loss | pass | 2.3448630509515e-06 | 161 | Ordinary 0.6709919693, sphere 0.6709896245. Source rule groups 197/377, 148/192. Destination 209/395, 112/161. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 37 and UAD sphere coordinates (0.790123456790123, 0.197530864197531, -0.580246913580247).

## Phase 20490

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: both [at least two earlier cone waters] and [six or more waters in the full shell]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.81381955800908e-05 | 161 | Ordinary 0.2400231081, sphere 0.2399949699. Source rule groups 159/395, 100/161. Destination 142/377, 114/192. |
| Forward log loss | pass | 5.69072504987833e-05 | 161 | Ordinary 0.6731096374, sphere 0.6730527302. Source rule groups 159/395, 100/161. Destination 142/377, 114/192. |
| Reverse Brier loss | pass | 1.66787967252613e-05 | 161 | Ordinary 0.241954329, sphere 0.2419376502. Source rule groups 142/377, 114/192. Destination 159/395, 100/161. |
| Reverse log loss | pass | 3.36344738911531e-05 | 161 | Ordinary 0.6769731225, sphere 0.6769394881. Source rule groups 142/377, 114/192. Destination 159/395, 100/161. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20495

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000410403044840857 | 110 | Ordinary 0.2290375331, sphere 0.22862713. Source rule groups 230/446, 91/110. Destination 247/451, 98/118. |
| Forward log loss | pass | 0.000985966607763289 | 110 | Ordinary 0.6494475115, sphere 0.6484615449. Source rule groups 230/446, 91/110. Destination 247/451, 98/118. |
| Reverse Brier loss | pass | 0.000282032991667291 | 110 | Ordinary 0.2340209976, sphere 0.2337389646. Source rule groups 247/451, 98/118. Destination 230/446, 91/110. |
| Reverse log loss | pass | 0.000705882153162141 | 110 | Ordinary 0.6592947252, sphere 0.6585888431. Source rule groups 247/451, 98/118. Destination 230/446, 91/110. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20500

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: both [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.10890628646243e-05 | 110 | Ordinary 0.2410657022, sphere 0.2410246131. Source rule groups 185/446, 74/110. Destination 182/451, 74/118. |
| Forward log loss | pass | 8.37398319354365e-05 | 110 | Ordinary 0.6752047349, sphere 0.675120995. Source rule groups 185/446, 74/110. Destination 182/451, 74/118. |
| Reverse Brier loss | pass | 3.38279193524971e-05 | 110 | Ordinary 0.2419811743, sphere 0.2419473464. Source rule groups 182/451, 74/118. Destination 185/446, 74/110. |
| Reverse log loss | pass | 6.81051235071894e-05 | 110 | Ordinary 0.6770498269, sphere 0.6769817218. Source rule groups 182/451, 74/118. Destination 185/446, 74/110. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20505

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.89080167512457e-06 | 113 | Ordinary 0.2384281512, sphere 0.2384212604. Source rule groups 249/443, 72/113. Destination 252/432, 93/137. |
| Forward log loss | pass | 1.44292292045822e-05 | 113 | Ordinary 0.6698029039, sphere 0.6697884747. Source rule groups 249/443, 72/113. Destination 252/432, 93/137. |
| Reverse Brier loss | fail | -2.12977649571844e-06 | 113 | Ordinary 0.2439550491, sphere 0.2439571789. Source rule groups 252/432, 93/137. Destination 249/443, 72/113. |
| Reverse log loss | fail | -4.49698645688112e-06 | 113 | Ordinary 0.6809925109, sphere 0.6809970079. Source rule groups 252/432, 93/137. Destination 249/443, 72/113. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20510

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: both [at least two earlier cone waters] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.94371743822519e-06 | 113 | Ordinary 0.2450496716, sphere 0.2450467279. Source rule groups 189/443, 70/113. Destination 181/432, 75/137. |
| Forward log loss | pass | 5.94530107267399e-06 | 113 | Ordinary 0.6832193334, sphere 0.6832133881. Source rule groups 189/443, 70/113. Destination 181/432, 75/137. |
| Reverse Brier loss | pass | 6.19053388550839e-08 | 113 | Ordinary 0.2458328039, sphere 0.245832742. Source rule groups 181/432, 75/137. Destination 189/443, 70/113. |
| Reverse log loss | pass | 1.37748129014348e-07 | 113 | Ordinary 0.6847836486, sphere 0.6847835108. Source rule groups 181/432, 75/137. Destination 189/443, 70/113. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20515

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: both [at least two current cone waters] and [six or more waters in the full shell]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.98942200271934e-07 | 255 | Ordinary 0.2391087614, sphere 0.2391084625. Source rule groups 171/301, 150/255. Destination 173/307, 172/262. |
| Forward log loss | pass | 6.15045544161141e-07 | 255 | Ordinary 0.6712219981, sphere 0.671221383. Source rule groups 171/301, 150/255. Destination 173/307, 172/262. |
| Reverse Brier loss | fail | -8.30678123125983e-06 | 255 | Ordinary 0.2449071687, sphere 0.2449154755. Source rule groups 173/307, 172/262. Destination 171/301, 150/255. |
| Reverse log loss | fail | -1.77122626641157e-05 | 255 | Ordinary 0.6830138072, sphere 0.6830315194. Source rule groups 173/307, 172/262. Destination 171/301, 150/255. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20520

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: both [at least two current cone waters] and [six or more waters in the full shell]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.19478140808427e-05 | 255 | Ordinary 0.2423747135, sphere 0.2423627657. Source rule groups 120/301, 139/255. Destination 112/307, 144/262. |
| Forward log loss | pass | 2.43153707414345e-05 | 255 | Ordinary 0.6778208451, sphere 0.6777965298. Source rule groups 120/301, 139/255. Destination 112/307, 144/262. |
| Reverse Brier loss | pass | 3.22655258921944e-06 | 255 | Ordinary 0.2444967738, sphere 0.2444935473. Source rule groups 112/307, 144/262. Destination 120/301, 139/255. |
| Reverse log loss | pass | 6.68619734933706e-06 | 255 | Ordinary 0.6820666355, sphere 0.6820599493. Source rule groups 112/307, 144/262. Destination 120/301, 139/255. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20525

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: both [at least two current cone waters] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 8.75019705956492e-06 | 203 | Ordinary 0.2376368785, sphere 0.2376281283. Source rule groups 193/353, 128/203. Destination 206/366, 139/203. |
| Forward log loss | pass | 1.82837847104711e-05 | 203 | Ordinary 0.6681757809, sphere 0.6681574971. Source rule groups 193/353, 128/203. Destination 206/366, 139/203. |
| Reverse Brier loss | fail | -9.0845128973005e-06 | 203 | Ordinary 0.2433677279, sphere 0.2433768124. Source rule groups 206/366, 139/203. Destination 193/353, 128/203. |
| Reverse log loss | fail | -1.93488481402548e-05 | 203 | Ordinary 0.6797848252, sphere 0.679804174. Source rule groups 206/366, 139/203. Destination 193/353, 128/203. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20530

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: both [at least two current cone waters] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.47223979790712e-06 | 203 | Ordinary 0.2455879723, sphere 0.2455855001. Source rule groups 142/353, 117/203. Destination 152/366, 104/203. |
| Forward log loss | pass | 5.05700685227151e-06 | 203 | Ordinary 0.6842883426, sphere 0.6842832856. Source rule groups 142/353, 117/203. Destination 152/366, 104/203. |
| Reverse Brier loss | fail | -9.7896658482477e-07 | 203 | Ordinary 0.2457084604, sphere 0.2457094394. Source rule groups 152/366, 104/203. Destination 142/353, 117/203. |
| Reverse log loss | fail | -1.90716930326129e-06 | 203 | Ordinary 0.6845161296, sphere 0.6845180367. Source rule groups 152/366, 104/203. Destination 142/353, 117/203. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20535

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: both [at least two current cone waters] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.46457398634026e-07 | 145 | Ordinary 0.2392467706, sphere 0.2392463242. Source rule groups 235/411, 86/145. Destination 243/415, 102/154. |
| Forward log loss | pass | 9.19112389308196e-07 | 145 | Ordinary 0.6715041543, sphere 0.6715032351. Source rule groups 235/411, 86/145. Destination 243/415, 102/154. |
| Reverse Brier loss | fail | -5.42690753768671e-06 | 145 | Ordinary 0.2447857044, sphere 0.2447911314. Source rule groups 243/415, 102/154. Destination 235/411, 86/145. |
| Reverse log loss | fail | -1.16317229876817e-05 | 145 | Ordinary 0.6827460063, sphere 0.6827576381. Source rule groups 243/415, 102/154. Destination 235/411, 86/145. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20540

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: both [at least two current cone waters] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.12901907128871e-07 | 145 | Ordinary 0.2472631943, sphere 0.2472630814. Source rule groups 179/411, 80/145. Destination 181/415, 75/154. |
| Forward log loss | pass | 2.35060906073059e-07 | 145 | Ordinary 0.6876610311, sphere 0.687660796. Source rule groups 179/411, 80/145. Destination 181/415, 75/154. |
| Reverse Brier loss | fail | -8.82762911963431e-07 | 145 | Ordinary 0.2480763901, sphere 0.2480772728. Source rule groups 181/415, 75/154. Destination 179/411, 80/145. |
| Reverse log loss | fail | -1.77143229762589e-06 | 145 | Ordinary 0.689287311, sphere 0.6892890824. Source rule groups 181/415, 75/154. Destination 179/411, 80/145. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20545

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 7.18328746579511e-06 | 185 | Ordinary 0.2378837509, sphere 0.2378765676. Source rule groups 205/371, 116/185. Destination 210/371, 135/198. |
| Forward log loss | pass | 1.49866391693232e-05 | 185 | Ordinary 0.6686868434, sphere 0.6686718568. Source rule groups 205/371, 116/185. Destination 210/371, 135/198. |
| Reverse Brier loss | fail | -8.10352470806408e-06 | 185 | Ordinary 0.2436243275, sphere 0.2436324311. Source rule groups 210/371, 135/198. Destination 205/371, 116/185. |
| Reverse log loss | fail | -1.7283981554872e-05 | 185 | Ordinary 0.680320003, sphere 0.6803372869. Source rule groups 210/371, 135/198. Destination 205/371, 116/185. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20550

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: both [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.2134682771392e-06 | 185 | Ordinary 0.2465029481, sphere 0.2465017347. Source rule groups 158/371, 101/185. Destination 157/371, 99/198. |
| Forward log loss | pass | 2.45737118798051e-06 | 185 | Ordinary 0.6861330554, sphere 0.686130598. Source rule groups 158/371, 101/185. Destination 157/371, 99/198. |
| Reverse Brier loss | fail | -1.15345722062621e-06 | 185 | Ordinary 0.2473842255, sphere 0.247385379. Source rule groups 157/371, 99/198. Destination 158/371, 101/185. |
| Reverse log loss | fail | -2.30363761111185e-06 | 185 | Ordinary 0.6878931837, sphere 0.6878954873. Source rule groups 157/371, 99/198. Destination 158/371, 101/185. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20555

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.06580047271143e-06 | 135 | Ordinary 0.2402774468, sphere 0.240275381. Source rule groups 248/421, 73/135. Destination 242/410, 103/159. |
| Forward log loss | pass | 4.19135018936423e-06 | 135 | Ordinary 0.6736080664, sphere 0.673603875. Source rule groups 248/421, 73/135. Destination 242/410, 103/159. |
| Reverse Brier loss | fail | -4.86116316250618e-06 | 135 | Ordinary 0.2454368475, sphere 0.2454417087. Source rule groups 242/410, 103/159. Destination 248/421, 73/135. |
| Reverse log loss | fail | -1.03776307009973e-05 | 135 | Ordinary 0.6841099154, sphere 0.684120293. Source rule groups 242/410, 103/159. Destination 248/421, 73/135. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20560

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: both [six or more waters in the full shell] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.80445885403324e-08 | 135 | Ordinary 0.2476913046, sphere 0.2476912766. Source rule groups 194/421, 65/135. Destination 182/410, 74/159. |
| Forward log loss | pass | 5.6311712848256e-08 | 135 | Ordinary 0.6885239727, sphere 0.6885239164. Source rule groups 194/421, 65/135. Destination 182/410, 74/159. |
| Reverse Brier loss | fail | -7.95136001763286e-08 | 135 | Ordinary 0.2490336265, sphere 0.2490337061. Source rule groups 182/410, 74/159. Destination 194/421, 65/135. |
| Reverse log loss | fail | -1.60333963772352e-07 | 135 | Ordinary 0.6912160629, sphere 0.6912162232. Source rule groups 182/410, 74/159. Destination 194/421, 65/135. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20565

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.05302839756394e-07 | 124 | Ordinary 0.2393475129, sphere 0.2393473076. Source rule groups 248/432, 73/124. Destination 248/422, 97/147. |
| Forward log loss | pass | 4.22055632331997e-07 | 124 | Ordinary 0.6717115074, sphere 0.6717110853. Source rule groups 248/432, 73/124. Destination 248/422, 97/147. |
| Reverse Brier loss | fail | -4.49023137147342e-06 | 124 | Ordinary 0.2448100952, sphere 0.2448145855. Source rule groups 248/422, 97/147. Destination 248/432, 73/124. |
| Reverse log loss | fail | -9.61400370869114e-06 | 124 | Ordinary 0.6827945259, sphere 0.6828041399. Source rule groups 248/422, 97/147. Destination 248/432, 73/124. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20570

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: both [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.32515331935568e-08 | 124 | Ordinary 0.2489118584, sphere 0.2489118252. Source rule groups 193/432, 66/124. Destination 195/422, 61/147. |
| Forward log loss | pass | 6.54736077576601e-08 | 124 | Ordinary 0.6909691872, sphere 0.6909691218. Source rule groups 193/432, 66/124. Destination 195/422, 61/147. |
| Reverse Brier loss | fail | -1.758432119775e-06 | 124 | Ordinary 0.2498405598, sphere 0.2498423182. Source rule groups 195/422, 61/147. Destination 193/432, 66/124. |
| Reverse log loss | fail | -3.5826700627295e-06 | 124 | Ordinary 0.692851382, sphere 0.6928549647. Source rule groups 195/422, 61/147. Destination 193/432, 66/124. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20575

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: at least one of [at least two earlier cone waters] and [at least two current cone waters]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -8.51109109800685e-07 | 132 | Ordinary 0.2401426399, sphere 0.240143491. Source rule groups 84/132, 237/424. Destination 80/136, 265/433. |
| Forward log loss | fail | -1.82762702294337e-06 | 132 | Ordinary 0.673340746, sphere 0.6733425736. Source rule groups 84/132, 237/424. Destination 80/136, 265/433. |
| Reverse Brier loss | pass | 1.87482864871802e-07 | 132 | Ordinary 0.2452097633, sphere 0.2452095758. Source rule groups 80/136, 265/433. Destination 84/132, 237/424. |
| Reverse log loss | pass | 3.86614451231004e-07 | 132 | Ordinary 0.6836164962, sphere 0.6836161096. Source rule groups 80/136, 265/433. Destination 84/132, 237/424. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20580

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: at least one of [at least two earlier cone waters] and [at least two current cone waters]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000238347031724873 | 132 | Ordinary 0.2370998259, sphere 0.2368614789. Source rule groups 29/132, 230/424. Destination 34/136, 222/433. |
| Forward log loss | pass | 0.000530190774301276 | 132 | Ordinary 0.6666653646, sphere 0.6661351738. Source rule groups 29/132, 230/424. Destination 34/136, 222/433. |
| Reverse Brier loss | pass | 0.000201786763274037 | 132 | Ordinary 0.2369084136, sphere 0.2367066268. Source rule groups 34/136, 222/433. Destination 29/132, 230/424. |
| Reverse log loss | pass | 0.000444606126676295 | 132 | Ordinary 0.6662213338, sphere 0.6657767277. Source rule groups 34/136, 222/433. Destination 29/132, 230/424. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20585

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.04604016013277e-07 | 87 | Ordinary 0.238386678, sphere 0.2383862734. Source rule groups 42/87, 279/469. Destination 51/98, 294/471. |
| Forward log loss | pass | 8.58106854351171e-07 | 87 | Ordinary 0.6697504997, sphere 0.6697496416. Source rule groups 42/87, 279/469. Destination 51/98, 294/471. |
| Reverse Brier loss | fail | -6.66389088727071e-06 | 87 | Ordinary 0.2437140035, sphere 0.2437206673. Source rule groups 51/98, 294/471. Destination 42/87, 279/469. |
| Reverse log loss | fail | -1.35967065489906e-05 | 87 | Ordinary 0.6805302689, sphere 0.6805438656. Source rule groups 51/98, 294/471. Destination 42/87, 279/469. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20590

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: at least one of [at least two earlier cone waters] and [six or more waters in the full shell]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 8.10497365856533e-05 | 87 | Ordinary 0.24215942, sphere 0.2420783703. Source rule groups 26/87, 233/469. Destination 24/98, 232/471. |
| Forward log loss | pass | 0.00017156675325114 | 87 | Ordinary 0.6772148993, sphere 0.6770433325. Source rule groups 26/87, 233/469. Destination 24/98, 232/471. |
| Reverse Brier loss | pass | 5.23596562719553e-05 | 87 | Ordinary 0.2445985511, sphere 0.2445461914. Source rule groups 24/98, 232/471. Destination 26/87, 233/469. |
| Reverse log loss | pass | 0.000115766496316616 | 87 | Ordinary 0.6820802541, sphere 0.6819644876. Source rule groups 24/98, 232/471. Destination 26/87, 233/469. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20595

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.45805385654008e-07 | 161 | Ordinary 0.2388450388, sphere 0.2388451846. Source rule groups 104/184, 217/372. Destination 76/161, 269/408. |
| Forward log loss | fail | -2.95732637045631e-07 | 161 | Ordinary 0.6706835482, sphere 0.670683844. Source rule groups 104/184, 217/372. Destination 76/161, 269/408. |
| Reverse Brier loss | fail | -6.99848733809461e-06 | 161 | Ordinary 0.2457899768, sphere 0.2457969753. Source rule groups 76/161, 269/408. Destination 104/184, 217/372. |
| Reverse log loss | fail | -1.59084660499298e-05 | 161 | Ordinary 0.6848668764, sphere 0.6848827849. Source rule groups 76/161, 269/408. Destination 104/184, 217/372. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20600

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: at least one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.17591567282693e-05 | 161 | Ordinary 0.2456194614, sphere 0.2456077022. Source rule groups 57/184, 202/372. Destination 60/161, 196/408. |
| Forward log loss | pass | 2.48169876662097e-05 | 161 | Ordinary 0.6842923301, sphere 0.6842675131. Source rule groups 57/184, 202/372. Destination 60/161, 196/408. |
| Reverse Brier loss | pass | 1.63843611671322e-05 | 161 | Ordinary 0.2442763296, sphere 0.2442599452. Source rule groups 60/161, 196/408. Destination 57/184, 202/372. |
| Reverse log loss | pass | 3.39186672371206e-05 | 161 | Ordinary 0.6815569896, sphere 0.681523071. Source rule groups 60/161, 196/408. Destination 57/184, 202/372. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20605

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward log loss. Failed — Forward Brier loss, Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.4809195970098e-08 | 144 | Ordinary 0.2370571942, sphere 0.237057229. Source rule groups 83/162, 238/394. Destination 70/144, 275/425. |
| Forward log loss | pass | 7.4128447713484e-08 | 144 | Ordinary 0.6670292807, sphere 0.6670292065. Source rule groups 83/162, 238/394. Destination 70/144, 275/425. |
| Reverse Brier loss | fail | -1.02472921114649e-05 | 144 | Ordinary 0.2429699417, sphere 0.242980189. Source rule groups 70/144, 275/425. Destination 83/162, 238/394. |
| Reverse log loss | fail | -2.10945930569917e-05 | 144 | Ordinary 0.6790203939, sphere 0.6790414885. Source rule groups 70/144, 275/425. Destination 83/162, 238/394. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 9 and UAD sphere coordinates (0.246153846153846, 0, -0.969230769230769).

## Phase 20610

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: at least one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.64590424176037e-06 | 144 | Ordinary 0.2470948428, sphere 0.2470921969. Source rule groups 64/162, 195/394. Destination 58/144, 198/425. |
| Forward log loss | pass | 5.38893953716535e-06 | 144 | Ordinary 0.6873158055, sphere 0.6873104165. Source rule groups 64/162, 195/394. Destination 58/144, 198/425. |
| Reverse Brier loss | pass | 1.21537382813397e-06 | 144 | Ordinary 0.2480324069, sphere 0.2480311916. Source rule groups 58/144, 198/425. Destination 64/162, 195/394. |
| Reverse log loss | pass | 2.49255168105478e-06 | 144 | Ordinary 0.6891885339, sphere 0.6891860413. Source rule groups 58/144, 198/425. Destination 64/162, 195/394. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20615

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: at least one of [at least two current cone waters] and [six or more waters in the full shell]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.04864865297017e-08 | 89 | Ordinary 0.2378060657, sphere 0.2378060352. Source rule groups 42/89, 279/467. Destination 51/102, 294/467. |
| Forward log loss | pass | 1.33616777975298e-07 | 89 | Ordinary 0.6685702694, sphere 0.6685701357. Source rule groups 42/89, 279/467. Destination 51/102, 294/467. |
| Reverse Brier loss | fail | -9.076668595287e-06 | 89 | Ordinary 0.2433002373, sphere 0.243309314. Source rule groups 51/102, 294/467. Destination 42/89, 279/467. |
| Reverse log loss | fail | -1.84687972056841e-05 | 89 | Ordinary 0.6796897523, sphere 0.6797082211. Source rule groups 51/102, 294/467. Destination 42/89, 279/467. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20620

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: at least one of [at least two current cone waters] and [six or more waters in the full shell]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.09138663858455e-05 | 89 | Ordinary 0.2446786091, sphere 0.2446476952. Source rule groups 29/89, 230/467. Destination 32/102, 224/467. |
| Forward log loss | pass | 6.46066014481361e-05 | 89 | Ordinary 0.6823871186, sphere 0.682322512. Source rule groups 29/89, 230/467. Destination 32/102, 224/467. |
| Reverse Brier loss | pass | 1.98280180095378e-05 | 89 | Ordinary 0.2462587827, sphere 0.2462389546. Source rule groups 32/102, 224/467. Destination 29/89, 230/467. |
| Reverse log loss | pass | 4.20646125649515e-05 | 89 | Ordinary 0.685546213, sphere 0.6855041484. Source rule groups 32/102, 224/467. Destination 29/89, 230/467. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20625

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -7.33431385624428e-08 | 180 | Ordinary 0.2387066217, sphere 0.238706695. Source rule groups 103/185, 218/371. Destination 93/180, 252/389. |
| Forward log loss | fail | -1.4179988228058e-07 | 180 | Ordinary 0.6703999206, sphere 0.6704000624. Source rule groups 103/185, 218/371. Destination 93/180, 252/389. |
| Reverse Brier loss | fail | -6.85094195118641e-06 | 180 | Ordinary 0.2448393013, sphere 0.2448461523. Source rule groups 93/180, 252/389. Destination 103/185, 218/371. |
| Reverse log loss | fail | -1.45598773017008e-05 | 180 | Ordinary 0.682881058, sphere 0.6828956179. Source rule groups 93/180, 252/389. Destination 103/185, 218/371. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20630

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: at least one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.25632603656944e-05 | 180 | Ordinary 0.2454469015, sphere 0.2454343383. Source rule groups 64/185, 195/371. Destination 68/180, 188/389. |
| Forward log loss | pass | 2.60379505528929e-05 | 180 | Ordinary 0.6839675991, sphere 0.6839415611. Source rule groups 64/185, 195/371. Destination 68/180, 188/389. |
| Reverse Brier loss | pass | 8.838598125116e-06 | 180 | Ordinary 0.2455351237, sphere 0.2455262852. Source rule groups 68/180, 188/389. Destination 64/185, 195/371. |
| Reverse log loss | pass | 1.82906157029095e-05 | 180 | Ordinary 0.6841219746, sphere 0.6841036839. Source rule groups 68/180, 188/389. Destination 64/185, 195/371. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20635

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.78779241410965e-10 | 95 | Ordinary 0.2395508625, sphere 0.2395508623. Source rule groups 59/102, 262/454. Destination 55/95, 290/474. |
| Forward log loss | pass | 3.66260577422395e-10 | 95 | Ordinary 0.6721289598, sphere 0.6721289594. Source rule groups 59/102, 262/454. Destination 55/95, 290/474. |
| Reverse Brier loss | fail | -2.76205835619825e-07 | 95 | Ordinary 0.2448770031, sphere 0.2448772793. Source rule groups 55/95, 290/474. Destination 59/102, 262/454. |
| Reverse log loss | fail | -5.74395720209786e-07 | 95 | Ordinary 0.6829218751, sphere 0.6829224495. Source rule groups 55/95, 290/474. Destination 59/102, 262/454. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20640

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: at least one of [at least two current cone waters] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.88234111356567e-06 | 95 | Ordinary 0.2468853517, sphere 0.2468804694. Source rule groups 38/102, 221/454. Destination 36/95, 220/474. |
| Forward log loss | pass | 1.00183309289514e-05 | 95 | Ordinary 0.6868884783, sphere 0.68687846. Source rule groups 38/102, 221/454. Destination 36/95, 220/474. |
| Reverse Brier loss | pass | 3.11726318419359e-06 | 95 | Ordinary 0.2479288804, sphere 0.2479257631. Source rule groups 36/95, 220/474. Destination 38/102, 221/454. |
| Reverse log loss | pass | 6.42953190532758e-06 | 95 | Ordinary 0.6889727097, sphere 0.6889662802. Source rule groups 36/95, 220/474. Destination 38/102, 221/454. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20645

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.93409426152824e-07 | 87 | Ordinary 0.2389068637, sphere 0.2389074571. Source rule groups 48/87, 273/469. Destination 41/88, 304/481. |
| Forward log loss | fail | -1.20521527768869e-06 | 87 | Ordinary 0.6708124627, sphere 0.6708136679. Source rule groups 48/87, 273/469. Destination 41/88, 304/481. |
| Reverse Brier loss | fail | -8.38342262526881e-07 | 87 | Ordinary 0.2450803079, sphere 0.2450811462. Source rule groups 41/88, 304/481. Destination 48/87, 273/469. |
| Reverse log loss | fail | -1.96685893150139e-06 | 87 | Ordinary 0.68336531, sphere 0.6833672769. Source rule groups 41/88, 304/481. Destination 48/87, 273/469. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20650

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: at least one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.16383689519551e-06 | 87 | Ordinary 0.24680557, sphere 0.2467994062. Source rule groups 31/87, 228/469. Destination 33/88, 223/481. |
| Forward log loss | pass | 1.2718733454653e-05 | 87 | Ordinary 0.6867234037, sphere 0.686710685. Source rule groups 31/87, 228/469. Destination 33/88, 223/481. |
| Reverse Brier loss | pass | 4.12243072783758e-06 | 87 | Ordinary 0.2478379311, sphere 0.2478338087. Source rule groups 33/88, 223/481. Destination 31/87, 228/469. |
| Reverse log loss | pass | 8.51131727985788e-06 | 87 | Ordinary 0.6887861679, sphere 0.6887776566. Source rule groups 33/88, 223/481. Destination 31/87, 228/469. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20655

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.57090835216289e-05 | 12 | Ordinary 0.2401625384, sphere 0.2401982475. Source rule groups 3/12, 318/544. Destination 8/13, 337/556. |
| Forward log loss | fail | -7.32378610939222e-05 | 12 | Ordinary 0.6733551113, sphere 0.6734283492. Source rule groups 3/12, 318/544. Destination 8/13, 337/556. |
| Reverse Brier loss | fail | -9.72875280336183e-10 | 12 | Ordinary 0.2448515484, sphere 0.2448515494. Source rule groups 8/13, 337/556. Destination 3/12, 318/544. |
| Reverse log loss | fail | -2.03835681666931e-09 | 12 | Ordinary 0.6828670446, sphere 0.6828670466. Source rule groups 8/13, 337/556. Destination 3/12, 318/544. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20660

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: at least one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.4941476262661e-08 | 12 | Ordinary 0.2478059744, sphere 0.2478059294. Source rule groups 6/12, 253/544. Destination 5/13, 251/556. |
| Forward log loss | pass | 8.99896648309806e-08 | 12 | Ordinary 0.6887542037, sphere 0.6887541137. Source rule groups 6/12, 253/544. Destination 5/13, 251/556. |
| Reverse Brier loss | fail | -4.49244004635529e-07 | 12 | Ordinary 0.2491400807, sphere 0.24914053. Source rule groups 5/13, 251/556. Destination 6/12, 253/544. |
| Reverse log loss | fail | -9.2122561778929e-07 | 12 | Ordinary 0.6914319563, sphere 0.6914328775. Source rule groups 5/13, 251/556. Destination 6/12, 253/544. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20665

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.02684138969522e-10 | 138 | Ordinary 0.2395403205, sphere 0.2395403206. Source rule groups 86/149, 235/407. Destination 77/138, 268/431. |
| Forward log loss | fail | -2.10348072293698e-10 | 138 | Ordinary 0.672107362, sphere 0.6721073623. Source rule groups 86/149, 235/407. Destination 77/138, 268/431. |
| Reverse Brier loss | fail | -1.00989198012491e-06 | 138 | Ordinary 0.2449965809, sphere 0.2449975908. Source rule groups 77/138, 268/431. Destination 86/149, 235/407. |
| Reverse log loss | fail | -2.11658592852437e-06 | 138 | Ordinary 0.6831770874, sphere 0.6831792039. Source rule groups 77/138, 268/431. Destination 86/149, 235/407. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20670

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: at least one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -6.03927767961476e-07 | 138 | Ordinary 0.248390422, sphere 0.248391026. Source rule groups 64/149, 195/407. Destination 68/138, 188/431. |
| Forward log loss | fail | -1.2232224121389e-06 | 138 | Ordinary 0.6899302445, sphere 0.6899314677. Source rule groups 64/149, 195/407. Destination 68/138, 188/431. |
| Reverse Brier loss | pass | 3.07936329407843e-07 | 138 | Ordinary 0.2497655236, sphere 0.2497652157. Source rule groups 68/138, 188/431. Destination 64/149, 195/407. |
| Reverse log loss | pass | 6.12354621565281e-07 | 138 | Ordinary 0.6926923094, sphere 0.692691697. Source rule groups 68/138, 188/431. Destination 64/149, 195/407. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20675

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.000243004554351778 | 258 | Ordinary 0.2229631341, sphere 0.2227201296. Source rule groups 195/258, 126/298. Destination 209/279, 136/290. |
| Forward log loss | pass | 0.000547481173192588 | 258 | Ordinary 0.6374879552, sphere 0.636940474. Source rule groups 195/258, 126/298. Destination 209/279, 136/290. |
| Reverse Brier loss | pass | 0.000105958042203536 | 258 | Ordinary 0.2263723157, sphere 0.2262663576. Source rule groups 209/279, 136/290. Destination 195/258, 126/298. |
| Reverse log loss | pass | 0.00025517677802267 | 258 | Ordinary 0.6440932574, sphere 0.6438380807. Source rule groups 209/279, 136/290. Destination 195/258, 126/298. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20680

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: exactly one of [at least two earlier cone waters] and [at least two current cone waters]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.05558128737915e-07 | 258 | Ordinary 0.2479814514, sphere 0.2479813459. Source rule groups 115/258, 144/298. Destination 128/279, 128/290. |
| Forward log loss | pass | 2.11402538807803e-07 | 258 | Ordinary 0.6891064833, sphere 0.6891062719. Source rule groups 115/258, 144/298. Destination 128/279, 128/290. |
| Reverse Brier loss | fail | -6.31889500724014e-08 | 258 | Ordinary 0.2492690552, sphere 0.2492691184. Source rule groups 128/279, 128/290. Destination 115/258, 144/298. |
| Reverse log loss | fail | -1.27985858244806e-07 | 258 | Ordinary 0.6916915381, sphere 0.6916916661. Source rule groups 128/279, 128/290. Destination 115/258, 144/298. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20685

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 7.25678446639177e-06 | 248 | Ordinary 0.2365998707, sphere 0.2365926139. Source rule groups 154/248, 167/308. Destination 199/290, 146/279. |
| Forward log loss | pass | 1.51743748788569e-05 | 248 | Ordinary 0.6660581917, sphere 0.6660430174. Source rule groups 154/248, 167/308. Destination 199/290, 146/279. |
| Reverse Brier loss | fail | -1.70324081412987e-05 | 248 | Ordinary 0.2430420112, sphere 0.2430590436. Source rule groups 199/290, 146/279. Destination 154/248, 167/308. |
| Reverse log loss | fail | -3.63771634429577e-05 | 248 | Ordinary 0.6791512652, sphere 0.6791876424. Source rule groups 199/290, 146/279. Destination 154/248, 167/308. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20690

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: exactly one of [at least two earlier cone waters] and [six or more waters in the full shell]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 8.85512165899049e-07 | 248 | Ordinary 0.2471861285, sphere 0.2471852429. Source rule groups 126/248, 133/308. Destination 138/290, 118/279. |
| Forward log loss | pass | 1.78709601150739e-06 | 248 | Ordinary 0.6875057927, sphere 0.6875040056. Source rule groups 126/248, 133/308. Destination 138/290, 118/279. |
| Reverse Brier loss | fail | -3.82001366178164e-07 | 248 | Ordinary 0.2483154176, sphere 0.2483157996. Source rule groups 138/290, 118/279. Destination 126/248, 133/308. |
| Reverse log loss | fail | -7.65566632643377e-07 | 248 | Ordinary 0.6897667139, sphere 0.6897674795. Source rule groups 138/290, 118/279. Destination 126/248, 133/308. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20695

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 9.98198203835954e-06 | 262 | Ordinary 0.2402816854, sphere 0.2402717035. Source rule groups 195/294, 126/262. Destination 174/279, 171/290. |
| Forward log loss | pass | 2.02164702338692e-05 | 262 | Ordinary 0.6735501139, sphere 0.6735298974. Source rule groups 195/294, 126/262. Destination 174/279, 171/290. |
| Reverse Brier loss | fail | -6.71611857266941e-07 | 262 | Ordinary 0.2434134531, sphere 0.2434141247. Source rule groups 174/279, 171/290. Destination 195/294, 126/262. |
| Reverse log loss | fail | -1.36796459027089e-06 | 262 | Ordinary 0.6798584882, sphere 0.6798598561. Source rule groups 174/279, 171/290. Destination 195/294, 126/262. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20700

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: exactly one of [at least two earlier cone waters] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.22557577919569e-07 | 262 | Ordinary 0.2485269068, sphere 0.2485267842. Source rule groups 131/294, 128/262. Destination 134/279, 122/290. |
| Forward log loss | pass | 2.43117461717901e-07 | 262 | Ordinary 0.69020204, sphere 0.6902017969. Source rule groups 131/294, 128/262. Destination 134/279, 122/290. |
| Reverse Brier loss | fail | -1.05043902468016e-06 | 262 | Ordinary 0.2499023555, sphere 0.2499034059. Source rule groups 134/279, 122/290. Destination 131/294, 128/262. |
| Reverse log loss | fail | -2.14453321212282e-06 | 262 | Ordinary 0.6929737339, sphere 0.6929758785. Source rule groups 134/279, 122/290. Destination 131/294, 128/262. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20705

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.33352741774362e-07 | 275 | Ordinary 0.2392417084, sphere 0.239241275. Source rule groups 155/275, 166/281. Destination 163/281, 182/288. |
| Forward log loss | pass | 8.90613807147389e-07 | 275 | Ordinary 0.6714938436, sphere 0.671492953. Source rule groups 155/275, 166/281. Destination 163/281, 182/288. |
| Reverse Brier loss | fail | -2.12024419041223e-06 | 275 | Ordinary 0.244658615, sphere 0.2446607352. Source rule groups 163/281, 182/288. Destination 155/275, 166/281. |
| Reverse log loss | fail | -4.44765082030507e-06 | 275 | Ordinary 0.6824718901, sphere 0.6824763377. Source rule groups 163/281, 182/288. Destination 155/275, 166/281. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20710

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: exactly one of [at least two earlier cone waters] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.97975167373732e-07 | 275 | Ordinary 0.247370058, sphere 0.24736976. Source rule groups 134/275, 125/281. Destination 133/281, 123/288. |
| Forward log loss | pass | 6.00514493909188e-07 | 275 | Ordinary 0.6878775234, sphere 0.6878769229. Source rule groups 134/275, 125/281. Destination 133/281, 123/288. |
| Reverse Brier loss | fail | -3.66991625477819e-07 | 275 | Ordinary 0.2487247968, sphere 0.2487251638. Source rule groups 133/281, 123/288. Destination 134/275, 125/281. |
| Reverse log loss | fail | -7.40190478909497e-07 | 275 | Ordinary 0.6905934348, sphere 0.690594175. Source rule groups 133/281, 123/288. Destination 134/275, 125/281. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20715

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 8.1586817846091e-07 | 205 | Ordinary 0.2399246319, sphere 0.2399238161. Source rule groups 192/344, 129/212. Destination 223/364, 122/205. |
| Forward log loss | pass | 1.66489042519036e-06 | 205 | Ordinary 0.6728907955, sphere 0.6728891306. Source rule groups 192/344, 129/212. Destination 223/364, 122/205. |
| Reverse Brier loss | fail | -9.63614976701166e-08 | 205 | Ordinary 0.2450609417, sphere 0.2450610381. Source rule groups 223/364, 122/205. Destination 192/344, 129/212. |
| Reverse log loss | fail | -2.03071831350599e-07 | 205 | Ordinary 0.6833060071, sphere 0.6833062101. Source rule groups 223/364, 122/205. Destination 192/344, 129/212. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20720

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: exactly one of [at least two current cone waters] and [six or more waters in the full shell]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.39681751590293e-06 | 205 | Ordinary 0.2467027755, sphere 0.2467013787. Source rule groups 168/344, 91/212. Destination 176/364, 80/205. |
| Forward log loss | pass | 2.82536872575623e-06 | 205 | Ordinary 0.6865332806, sphere 0.6865304553. Source rule groups 168/344, 91/212. Destination 176/364, 80/205. |
| Reverse Brier loss | fail | -1.48080636180881e-06 | 205 | Ordinary 0.2483258363, sphere 0.2483273171. Source rule groups 176/364, 80/205. Destination 168/344, 91/212. |
| Reverse log loss | fail | -3.0170509015548e-06 | 205 | Ordinary 0.689789062, sphere 0.689792079. Source rule groups 176/364, 80/205. Destination 168/344, 91/212. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20725

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.03719038135985e-06 | 168 | Ordinary 0.2398082327, sphere 0.2398061955. Source rule groups 231/388, 90/168. Destination 232/383, 113/186. |
| Forward log loss | pass | 4.14016870498024e-06 | 168 | Ordinary 0.6726473016, sphere 0.6726431614. Source rule groups 231/388, 90/168. Destination 232/383, 113/186. |
| Reverse Brier loss | fail | -1.93730748110355e-09 | 168 | Ordinary 0.2448607271, sphere 0.244860729. Source rule groups 232/383, 113/186. Destination 231/388, 90/168. |
| Reverse log loss | fail | -4.05842082162877e-09 | 168 | Ordinary 0.6828862723, sphere 0.6828862763. Source rule groups 232/383, 113/186. Destination 231/388, 90/168. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20730

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: exactly one of [at least two current cone waters] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.8834986055013e-10 | 168 | Ordinary 0.2477480299, sphere 0.2477480294. Source rule groups 181/388, 78/168. Destination 172/383, 84/186. |
| Forward log loss | pass | 9.81347780815156e-10 | 168 | Ordinary 0.688638053, sphere 0.688638052. Source rule groups 181/388, 78/168. Destination 172/383, 84/186. |
| Reverse Brier loss | fail | -1.06618697204297e-09 | 168 | Ordinary 0.2490840186, sphere 0.2490840197. Source rule groups 172/383, 84/186. Destination 181/388, 78/168. |
| Reverse log loss | fail | -2.15350060006614e-09 | 168 | Ordinary 0.6913174966, sphere 0.6913174988. Source rule groups 172/383, 84/186. Destination 181/388, 78/168. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20735

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.98219066521732e-07 | 247 | Ordinary 0.2393854218, sphere 0.2393852235. Source rule groups 145/247, 176/309. Destination 157/249, 188/320. |
| Forward log loss | pass | 4.06964505761387e-07 | 247 | Ordinary 0.671789201, sphere 0.671788794. Source rule groups 145/247, 176/309. Destination 157/249, 188/320. |
| Reverse Brier loss | fail | -1.52370657041656e-06 | 247 | Ordinary 0.2447794196, sphere 0.2447809433. Source rule groups 157/249, 188/320. Destination 145/247, 176/309. |
| Reverse log loss | fail | -3.20553380173116e-06 | 247 | Ordinary 0.6827220148, sphere 0.6827252203. Source rule groups 157/249, 188/320. Destination 145/247, 176/309. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20740

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: exactly one of [at least two current cone waters] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.16217106230721e-08 | 247 | Ordinary 0.2478118158, sphere 0.2478117542. Source rule groups 118/247, 141/309. Destination 111/249, 145/320. |
| Forward log loss | pass | 1.2372613267253e-07 | 247 | Ordinary 0.6887659597, sphere 0.688765836. Source rule groups 118/247, 141/309. Destination 111/249, 145/320. |
| Reverse Brier loss | fail | -1.24672555890104e-08 | 247 | Ordinary 0.2491238058, sphere 0.2491238183. Source rule groups 111/249, 145/320. Destination 118/247, 141/309. |
| Reverse log loss | fail | -2.52031107095263e-08 | 247 | Ordinary 0.6913979194, sphere 0.6913979446. Source rule groups 111/249, 145/320. Destination 118/247, 141/309. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20745

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.40547411314751e-06 | 272 | Ordinary 0.2394561316, sphere 0.2394547261. Source rule groups 164/272, 157/284. Destination 176/286, 169/283. |
| Forward log loss | pass | 2.88405917092671e-06 | 272 | Ordinary 0.6719289972, sphere 0.6719261131. Source rule groups 164/272, 157/284. Destination 176/286, 169/283. |
| Reverse Brier loss | fail | -2.61960260150573e-07 | 272 | Ordinary 0.2446292887, sphere 0.2446295507. Source rule groups 176/286, 169/283. Destination 164/272, 157/284. |
| Reverse log loss | fail | -5.47005388096267e-07 | 272 | Ordinary 0.6824026731, sphere 0.6824032201. Source rule groups 176/286, 169/283. Destination 164/272, 157/284. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20750

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: exactly one of [six or more waters in the full shell] and [positive mean water projection toward the chloride]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.03176157537177e-07 | 272 | Ordinary 0.2476238423, sphere 0.2476236391. Source rule groups 132/272, 127/284. Destination 132/286, 124/283. |
| Forward log loss | pass | 4.08752505176579e-07 | 272 | Ordinary 0.6883877121, sphere 0.6883873034. Source rule groups 132/272, 127/284. Destination 132/286, 124/283. |
| Reverse Brier loss | fail | -9.90829142621941e-08 | 272 | Ordinary 0.2488983804, sphere 0.2488984795. Source rule groups 132/286, 124/283. Destination 132/272, 127/284. |
| Reverse log loss | fail | -1.99835113678937e-07 | 272 | Ordinary 0.6909428915, sphere 0.6909430913. Source rule groups 132/286, 124/283. Destination 132/272, 127/284. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20755

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 5.18385339012828e-06 | 147 | Ordinary 0.2409574438, sphere 0.2409522599. Source rule groups 76/147, 245/409. Destination 111/172, 234/397. |
| Forward log loss | pass | 1.04624153496324e-05 | 147 | Ordinary 0.6749833348, sphere 0.6749728724. Source rule groups 76/147, 245/409. Destination 111/172, 234/397. |
| Reverse Brier loss | fail | -5.61864140893875e-06 | 147 | Ordinary 0.2458139427, sphere 0.2458195613. Source rule groups 111/172, 234/397. Destination 76/147, 245/409. |
| Reverse log loss | fail | -1.19928071694586e-05 | 147 | Ordinary 0.6849026479, sphere 0.6849146407. Source rule groups 111/172, 234/397. Destination 76/147, 245/409. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20760

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: exactly one of [six or more waters in the full shell] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 5.14833985443275e-08 | 147 | Ordinary 0.2477239381, sphere 0.2477238866. Source rule groups 71/147, 188/409. Destination 79/172, 177/397. |
| Forward log loss | pass | 1.03333688605822e-07 | 147 | Ordinary 0.6885894407, sphere 0.6885893374. Source rule groups 71/147, 188/409. Destination 79/172, 177/397. |
| Reverse Brier loss | fail | -3.8253140183242e-08 | 147 | Ordinary 0.2490370821, sphere 0.2490371203. Source rule groups 79/172, 177/397. Destination 71/147, 188/409. |
| Reverse log loss | fail | -7.71767597607109e-08 | 147 | Ordinary 0.6912228395, sphere 0.6912229167. Source rule groups 79/172, 177/397. Destination 71/147, 188/409. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20765

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 5.68681157719908e-08 | 273 | Ordinary 0.2395294662, sphere 0.2395294093. Source rule groups 159/273, 162/283. Destination 174/285, 171/284. |
| Forward log loss | pass | 1.16528917404324e-07 | 273 | Ordinary 0.6720848902, sphere 0.6720847737. Source rule groups 159/273, 162/283. Destination 174/285, 171/284. |
| Reverse Brier loss | fail | -5.64396282765056e-08 | 273 | Ordinary 0.244824142, sphere 0.2448241984. Source rule groups 174/285, 171/284. Destination 159/273, 162/283. |
| Reverse log loss | fail | -1.18157135742258e-07 | 273 | Ordinary 0.6828098791, sphere 0.6828099973. Source rule groups 174/285, 171/284. Destination 159/273, 162/283. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20770

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: exactly one of [positive mean water projection toward the chloride] and [shell angular spread above the calibration median]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 5.53999929819859e-08 | 273 | Ordinary 0.2477487335, sphere 0.2477486781. Source rule groups 130/273, 129/283. Destination 129/285, 127/284. |
| Forward log loss | pass | 1.11319238160767e-07 | 273 | Ordinary 0.688639242, sphere 0.6886391307. Source rule groups 130/273, 129/283. Destination 129/285, 127/284. |
| Reverse Brier loss | fail | -5.97967125814947e-09 | 273 | Ordinary 0.2490564138, sphere 0.2490564198. Source rule groups 129/285, 127/284. Destination 130/273, 129/283. |
| Reverse log loss | fail | -1.20763093969245e-08 | 273 | Ordinary 0.6912617494, sphere 0.6912617615. Source rule groups 129/285, 127/284. Destination 130/273, 129/283. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20775

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: [at least two earlier cone waters] with [at least two current cone waters] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.44042917646559e-06 | 103 | Ordinary 0.2370952646, sphere 0.2370918242. Source rule groups 277/453, 44/103. Destination 289/457, 56/112. |
| Forward log loss | pass | 7.13646381178545e-06 | 103 | Ordinary 0.6671123791, sphere 0.6671052427. Source rule groups 277/453, 44/103. Destination 289/457, 56/112. |
| Reverse Brier loss | fail | -1.4773772917559e-05 | 103 | Ordinary 0.2418757035, sphere 0.2418904772. Source rule groups 289/457, 56/112. Destination 277/453, 44/103. |
| Reverse log loss | fail | -2.99379622721307e-05 | 103 | Ordinary 0.6767495983, sphere 0.6767795363. Source rule groups 289/457, 56/112. Destination 277/453, 44/103. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20780

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: [at least two earlier cone waters] with [at least two current cone waters] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.60132955145942e-07 | 103 | Ordinary 0.2476335126, sphere 0.2476333525. Source rule groups 205/453, 54/103. Destination 203/457, 53/112. |
| Forward log loss | pass | 3.21444069140142e-07 | 103 | Ordinary 0.6884068677, sphere 0.6884065462. Source rule groups 205/453, 54/103. Destination 203/457, 53/112. |
| Reverse Brier loss | fail | -2.53002566952265e-07 | 103 | Ordinary 0.2488038435, sphere 0.2488040965. Source rule groups 203/457, 53/112. Destination 205/453, 54/103. |
| Reverse log loss | fail | -5.09069934651052e-07 | 103 | Ordinary 0.6907527778, sphere 0.6907532868. Source rule groups 203/457, 53/112. Destination 205/453, 54/103. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20785

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: [at least two earlier cone waters] with [six or more waters in the full shell] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -4.27629336607893e-07 | 63 | Ordinary 0.2397898073, sphere 0.2397902349. Source rule groups 278/488, 43/68. Destination 308/506, 37/63. |
| Forward log loss | fail | -9.00259571445794e-07 | 63 | Ordinary 0.6726188615, sphere 0.6726197618. Source rule groups 278/488, 43/68. Destination 308/506, 37/63. |
| Reverse Brier loss | pass | 1.60406985028061e-07 | 63 | Ordinary 0.2450017592, sphere 0.2450015988. Source rule groups 308/506, 37/63. Destination 278/488, 43/68. |
| Reverse log loss | pass | 3.32700042959821e-07 | 63 | Ordinary 0.6831809862, sphere 0.6831806535. Source rule groups 308/506, 37/63. Destination 278/488, 43/68. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20790

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: [at least two earlier cone waters] with [six or more waters in the full shell] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.63315070092985e-08 | 63 | Ordinary 0.2470591918, sphere 0.2470591255. Source rule groups 219/488, 40/68. Destination 223/506, 33/63. |
| Forward log loss | pass | 1.34694549069891e-07 | 63 | Ordinary 0.6872554507, sphere 0.687255316. Source rule groups 219/488, 40/68. Destination 223/506, 33/63. |
| Reverse Brier loss | fail | -9.07397635752094e-07 | 63 | Ordinary 0.2480146207, sphere 0.2480155281. Source rule groups 223/506, 33/63. Destination 219/488, 40/68. |
| Reverse log loss | fail | -1.81639111651588e-06 | 63 | Ordinary 0.6891687062, sphere 0.6891705226. Source rule groups 223/506, 33/63. Destination 219/488, 40/68. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20795

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.82299890616466e-06 | 119 | Ordinary 0.2400497825, sphere 0.2400479595. Source rule groups 257/437, 64/119. Destination 258/432, 87/137. |
| Forward log loss | pass | 3.69782105047456e-06 | 119 | Ordinary 0.6731427812, sphere 0.6731390834. Source rule groups 257/437, 64/119. Destination 258/432, 87/137. |
| Reverse Brier loss | fail | -1.8448822105277e-06 | 119 | Ordinary 0.2451851338, sphere 0.2451869787. Source rule groups 258/432, 87/137. Destination 257/437, 64/119. |
| Reverse log loss | fail | -3.91236463892497e-06 | 119 | Ordinary 0.6835724996, sphere 0.683576412. Source rule groups 258/432, 87/137. Destination 257/437, 64/119. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20800

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: [at least two earlier cone waters] with [positive mean water projection toward the chloride] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.05278425924227e-06 | 119 | Ordinary 0.2461288436, sphere 0.2461277908. Source rule groups 193/437, 66/119. Destination 183/432, 73/137. |
| Forward log loss | pass | 2.11660123450308e-06 | 119 | Ordinary 0.6853881181, sphere 0.6853860015. Source rule groups 193/437, 66/119. Destination 183/432, 73/137. |
| Reverse Brier loss | fail | -9.73852038649303e-07 | 119 | Ordinary 0.2475610271, sphere 0.2475620009. Source rule groups 183/432, 73/137. Destination 193/437, 66/119. |
| Reverse log loss | fail | -1.95354217080723e-06 | 119 | Ordinary 0.6882576101, sphere 0.6882595636. Source rule groups 183/432, 73/137. Destination 193/437, 66/119. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20805

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 8.34668721031162e-05 | 116 | Ordinary 0.2345729243, sphere 0.2344894575. Source rule groups 238/440, 83/116. Destination 253/451, 92/118. |
| Forward log loss | pass | 0.000182518670186704 | 116 | Ordinary 0.6616689445, sphere 0.6614864258. Source rule groups 238/440, 83/116. Destination 253/451, 92/118. |
| Reverse Brier loss | pass | 2.54017487608671e-05 | 116 | Ordinary 0.2405380661, sphere 0.2405126643. Source rule groups 253/451, 92/118. Destination 238/440, 83/116. |
| Reverse log loss | pass | 6.14933636813308e-05 | 116 | Ordinary 0.6736729573, sphere 0.673611464. Source rule groups 253/451, 92/118. Destination 238/440, 83/116. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20810

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: [at least two earlier cone waters] with [shell angular spread above the calibration median] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.24222053780876e-05 | 116 | Ordinary 0.2432241437, sphere 0.2432117215. Source rule groups 189/440, 70/116. Destination 184/451, 72/118. |
| Forward log loss | pass | 2.49898792866743e-05 | 116 | Ordinary 0.6795597259, sphere 0.679534736. Source rule groups 189/440, 70/116. Destination 184/451, 72/118. |
| Reverse Brier loss | pass | 1.17588666145307e-05 | 116 | Ordinary 0.244976366, sphere 0.2449646071. Source rule groups 184/451, 72/118. Destination 189/440, 70/116. |
| Reverse log loss | pass | 2.36000008798642e-05 | 116 | Ordinary 0.6830713575, sphere 0.6830477575. Source rule groups 184/451, 72/118. Destination 189/440, 70/116. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20815

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: [at least two current cone waters] with [six or more waters in the full shell] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.09567557171619e-06 | 59 | Ordinary 0.239566254, sphere 0.2395651583. Source rule groups 278/490, 43/66. Destination 308/510, 37/59. |
| Forward log loss | pass | 2.2963725938574e-06 | 59 | Ordinary 0.6721544214, sphere 0.672152125. Source rule groups 278/490, 43/66. Destination 308/510, 37/59. |
| Reverse Brier loss | pass | 1.63967105504259e-07 | 59 | Ordinary 0.244675838, sphere 0.244675674. Source rule groups 308/510, 37/59. Destination 278/490, 43/66. |
| Reverse log loss | pass | 3.46889822422369e-07 | 59 | Ordinary 0.6824983321, sphere 0.6824979852. Source rule groups 308/510, 37/59. Destination 278/490, 43/66. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20820

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: [at least two current cone waters] with [six or more waters in the full shell] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.00895825635994e-06 | 59 | Ordinary 0.2482732776, sphere 0.2482742866. Source rule groups 222/490, 37/66. Destination 231/510, 25/59. |
| Forward log loss | fail | -2.01878195549288e-06 | 59 | Ordinary 0.6896885241, sphere 0.6896905429. Source rule groups 222/490, 37/66. Destination 231/510, 25/59. |
| Reverse Brier loss | fail | -5.80835181257511e-07 | 59 | Ordinary 0.2494233627, sphere 0.2494239436. Source rule groups 231/510, 25/59. Destination 222/490, 37/66. |
| Reverse log loss | fail | -1.18010769500909e-06 | 59 | Ordinary 0.6920049987, sphere 0.6920061788. Source rule groups 231/510, 25/59. Destination 222/490, 37/66. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20825

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.79419859253272e-07 | 118 | Ordinary 0.2394963216, sphere 0.2394959422. Source rule groups 256/438, 65/118. Destination 275/451, 70/118. |
| Forward log loss | pass | 7.73361849226717e-07 | 118 | Ordinary 0.6720156957, sphere 0.6720149223. Source rule groups 256/438, 65/118. Destination 275/451, 70/118. |
| Reverse Brier loss | fail | -2.23267333787636e-07 | 118 | Ordinary 0.2447573458, sphere 0.2447575691. Source rule groups 275/451, 70/118. Destination 256/438, 65/118. |
| Reverse log loss | fail | -4.65232951496475e-07 | 118 | Ordinary 0.6826707579, sphere 0.6826712231. Source rule groups 275/451, 70/118. Destination 256/438, 65/118. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20830

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: [at least two current cone waters] with [positive mean water projection toward the chloride] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.81994967957122e-07 | 118 | Ordinary 0.2469144055, sphere 0.2469145875. Source rule groups 200/438, 59/118. Destination 191/451, 65/118. |
| Forward log loss | fail | -3.63461038044299e-07 | 118 | Ordinary 0.6869646736, sphere 0.6869650371. Source rule groups 200/438, 59/118. Destination 191/451, 65/118. |
| Reverse Brier loss | fail | -6.94286959090906e-07 | 118 | Ordinary 0.2488259944, sphere 0.2488266887. Source rule groups 191/451, 65/118. Destination 200/438, 59/118. |
| Reverse log loss | fail | -1.41109798657002e-06 | 118 | Ordinary 0.6908034932, sphere 0.6908049043. Source rule groups 191/451, 65/118. Destination 200/438, 59/118. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20835

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: [at least two current cone waters] with [shell angular spread above the calibration median] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.45842045204403e-06 | 167 | Ordinary 0.2392323073, sphere 0.2392308489. Source rule groups 214/380, 107/176. Destination 238/402, 107/167. |
| Forward log loss | pass | 3.01291774462698e-06 | 167 | Ordinary 0.6714704692, sphere 0.6714674563. Source rule groups 214/380, 107/176. Destination 238/402, 107/167. |
| Reverse Brier loss | fail | -1.23080517877572e-06 | 167 | Ordinary 0.2445332441, sphere 0.2445344749. Source rule groups 238/402, 107/167. Destination 214/380, 107/176. |
| Reverse log loss | fail | -2.59577555128399e-06 | 167 | Ordinary 0.6822045213, sphere 0.682207117. Source rule groups 238/402, 107/167. Destination 214/380, 107/176. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20840

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: [at least two current cone waters] with [shell angular spread above the calibration median] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.84635249495069e-06 | 167 | Ordinary 0.2445556063, sphere 0.2445527599. Source rule groups 163/380, 96/176. Destination 162/402, 94/167. |
| Forward log loss | pass | 5.74318286450382e-06 | 167 | Ordinary 0.6822267719, sphere 0.6822210287. Source rule groups 163/380, 96/176. Destination 162/402, 94/167. |
| Reverse Brier loss | pass | 7.23847251193899e-07 | 167 | Ordinary 0.2463858361, sphere 0.2463851122. Source rule groups 162/402, 94/167. Destination 163/380, 96/176. |
| Reverse log loss | pass | 1.43624083515093e-06 | 167 | Ordinary 0.685895581, sphere 0.6858941448. Source rule groups 162/402, 94/167. Destination 163/380, 96/176. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20845

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 5.56205672991306e-07 | 210 | Ordinary 0.2392668993, sphere 0.2392663431. Source rule groups 201/340, 120/216. Destination 223/359, 122/210. |
| Forward log loss | pass | 1.14083175983826e-06 | 210 | Ordinary 0.671545003, sphere 0.6715438622. Source rule groups 201/340, 120/216. Destination 223/359, 122/210. |
| Reverse Brier loss | fail | -1.282257066193e-06 | 210 | Ordinary 0.2445768191, sphere 0.2445781014. Source rule groups 223/359, 122/210. Destination 201/340, 120/216. |
| Reverse log loss | fail | -2.67000184506205e-06 | 210 | Ordinary 0.6822976555, sphere 0.6823003255. Source rule groups 223/359, 122/210. Destination 201/340, 120/216. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20850

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: [six or more waters in the full shell] with [positive mean water projection toward the chloride] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.71112546005059e-07 | 210 | Ordinary 0.2486436865, sphere 0.2486442576. Source rule groups 167/340, 92/216. Destination 156/359, 100/210. |
| Forward log loss | fail | -1.16327529631199e-06 | 210 | Ordinary 0.6904380898, sphere 0.6904392531. Source rule groups 167/340, 92/216. Destination 156/359, 100/210. |
| Reverse Brier loss | fail | -3.6279098336589e-08 | 210 | Ordinary 0.249816307, sphere 0.2498163433. Source rule groups 156/359, 100/210. Destination 167/340, 92/216. |
| Reverse log loss | fail | -7.94739041243275e-08 | 210 | Ordinary 0.6927966504, sphere 0.6927967298. Source rule groups 156/359, 100/210. Destination 167/340, 92/216. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20855

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.58295719987589e-06 | 249 | Ordinary 0.2395518401, sphere 0.2395492572. Source rule groups 158/290, 163/266. Destination 191/320, 154/249. |
| Forward log loss | pass | 5.29981019170567e-06 | 249 | Ordinary 0.6721199481, sphere 0.6721146483. Source rule groups 158/290, 163/266. Destination 191/320, 154/249. |
| Reverse Brier loss | fail | -2.79671710401441e-07 | 249 | Ordinary 0.2445335017, sphere 0.2445337813. Source rule groups 191/320, 154/249. Destination 158/290, 163/266. |
| Reverse log loss | fail | -5.83201699932978e-07 | 249 | Ordinary 0.6822021134, sphere 0.6822026966. Source rule groups 191/320, 154/249. Destination 158/290, 163/266. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20860

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: [six or more waters in the full shell] with [shell angular spread above the calibration median] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.47861691612849e-07 | 249 | Ordinary 0.2471118125, sphere 0.2471116646. Source rule groups 131/290, 128/266. Destination 131/320, 125/249. |
| Forward log loss | pass | 2.98361670147962e-07 | 249 | Ordinary 0.6873592378, sphere 0.6873589394. Source rule groups 131/290, 128/266. Destination 131/320, 125/249. |
| Reverse Brier loss | fail | -1.49670274920966e-06 | 249 | Ordinary 0.2488783874, sphere 0.2488798841. Source rule groups 131/320, 125/249. Destination 131/290, 128/266. |
| Reverse log loss | fail | -3.04780664361903e-06 | 249 | Ordinary 0.6909082289, sphere 0.6909112767. Source rule groups 131/320, 125/249. Destination 131/290, 128/266. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20865

Water exchange around an ion pair. Outcome: replacement of at least one water beyond net count change. Rule: [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.56363799769444e-06 | 124 | Ordinary 0.2387517631, sphere 0.2387481994. Source rule groups 241/427, 80/129. Destination 260/445, 85/124. |
| Forward log loss | pass | 7.40852914815626e-06 | 124 | Ordinary 0.6704783287, sphere 0.6704709202. Source rule groups 241/427, 80/129. Destination 260/445, 85/124. |
| Reverse Brier loss | fail | -6.76962119683377e-06 | 124 | Ordinary 0.2443331725, sphere 0.2443399422. Source rule groups 260/445, 85/124. Destination 241/427, 80/129. |
| Reverse log loss | fail | -1.46643071832209e-05 | 124 | Ordinary 0.6817964613, sphere 0.6818111256. Source rule groups 260/445, 85/124. Destination 241/427, 80/129. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? replacement of at least one water beyond net count change. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20870

Water exchange around an ion pair. Outcome: retention of at least one original water. Rule: [positive mean water projection toward the chloride] with [shell angular spread above the calibration median] absent. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.32568952543522e-07 | 124 | Ordinary 0.2470596379, sphere 0.2470593053. Source rule groups 189/427, 70/129. Destination 194/445, 62/124. |
| Forward log loss | pass | 6.71096233251234e-07 | 124 | Ordinary 0.687254564, sphere 0.6872538929. Source rule groups 189/427, 70/129. Destination 194/445, 62/124. |
| Reverse Brier loss | fail | -9.81694992796545e-07 | 124 | Ordinary 0.2481114477, sphere 0.2481124294. Source rule groups 194/445, 62/124. Destination 189/427, 70/129. |
| Reverse log loss | fail | -1.96823978859673e-06 | 124 | Ordinary 0.6893601115, sphere 0.6893620797. Source rule groups 194/445, 62/124. Destination 189/427, 70/129. |

**Who** supplied the observations? Water exchange around an ion pair. **What** was tested? retention of at least one original water. **Where** can the source be traced? `results/ion_shape/cases.tsv.gz`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? 3.2 Å shell. Frames ≤158 for calibration and ≥162 for evaluation. Repeated snapshots are dependent. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).
