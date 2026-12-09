# Salt-water partner contact · Spherical versus ordinary pooling

Every heading opens one four-test series. Score means ordinary loss minus spherical loss.

## Phase 20175

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.24237364937385e-07 | 78 | Ordinary 0.08414201142, sphere 0.08414213566. Source rule groups 7/78, 13/153. Destination 8/81, 15/167. |
| Forward log loss | fail | -7.46439682397515e-07 | 78 | Ordinary 0.3088433382, sphere 0.3088440846. Source rule groups 7/78, 13/153. Destination 8/81, 15/167. |
| Reverse Brier loss | pass | 3.32251432907937e-07 | 78 | Ordinary 0.07915412351, sphere 0.07915379126. Source rule groups 8/81, 15/167. Destination 7/78, 13/153. |
| Reverse log loss | pass | 1.87155511865988e-06 | 78 | Ordinary 0.2949693086, sphere 0.2949674371. Source rule groups 8/81, 15/167. Destination 7/78, 13/153. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20180

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.2790426563678e-05 | 78 | Ordinary 0.1613845758, sphere 0.1613517853. Source rule groups 20/78, 28/153. Destination 8/81, 41/167. |
| Forward log loss | pass | 8.81105036212304e-05 | 78 | Ordinary 0.5054196988, sphere 0.5053315883. Source rule groups 20/78, 28/153. Destination 8/81, 41/167. |
| Reverse Brier loss | fail | -0.000204105968996726 | 78 | Ordinary 0.168199923, sphere 0.1684040289. Source rule groups 8/81, 41/167. Destination 20/78, 28/153. |
| Reverse log loss | fail | -0.000827599943642676 | 78 | Ordinary 0.5231249724, sphere 0.5239525724. Source rule groups 8/81, 41/167. Destination 20/78, 28/153. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20185

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.96054084303332e-08 | 27 | Ordinary 0.08414872281, sphere 0.08414875242. Source rule groups 18/204, 2/27. Destination 21/214, 2/34. |
| Forward log loss | fail | -1.81881471716938e-07 | 27 | Ordinary 0.3088835764, sphere 0.3088837582. Source rule groups 18/204, 2/27. Destination 21/214, 2/34. |
| Reverse Brier loss | pass | 1.02058620052303e-06 | 27 | Ordinary 0.07914318085, sphere 0.07914216026. Source rule groups 21/214, 2/34. Destination 18/204, 2/27. |
| Reverse log loss | pass | 6.46978379698071e-06 | 27 | Ordinary 0.2948939157, sphere 0.2948874459. Source rule groups 21/214, 2/34. Destination 18/204, 2/27. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20190

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.56346422864329e-05 | 27 | Ordinary 0.159282211, sphere 0.1592665764. Source rule groups 41/204, 7/27. Destination 44/214, 5/34. |
| Forward log loss | pass | 4.30878935147594e-05 | 27 | Ordinary 0.4991791917, sphere 0.4991361038. Source rule groups 41/204, 7/27. Destination 44/214, 5/34. |
| Reverse Brier loss | fail | -9.08622848352914e-06 | 27 | Ordinary 0.1650396046, sphere 0.1650486908. Source rule groups 44/214, 5/34. Destination 41/204, 7/27. |
| Reverse log loss | fail | -3.11041039691151e-05 | 27 | Ordinary 0.5123965426, sphere 0.5124276467. Source rule groups 44/214, 5/34. Destination 41/204, 7/27. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20195

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -8.24719472852786e-08 | 59 | Ordinary 0.0841414152, sphere 0.08414149767. Source rule groups 5/59, 15/172. Destination 7/60, 16/188. |
| Forward log loss | fail | -5.0307520255144e-07 | 59 | Ordinary 0.3088388923, sphere 0.3088393954. Source rule groups 5/59, 15/172. Destination 7/60, 16/188. |
| Reverse Brier loss | pass | 5.18605263417904e-06 | 59 | Ordinary 0.07923875192, sphere 0.07923356587. Source rule groups 7/60, 16/188. Destination 5/59, 15/172. |
| Reverse log loss | pass | 2.69643462964542e-05 | 59 | Ordinary 0.2954151468, sphere 0.2953881825. Source rule groups 7/60, 16/188. Destination 5/59, 15/172. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20200

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.25673604017829e-06 | 59 | Ordinary 0.1585347771, sphere 0.1585335203. Source rule groups 11/59, 37/172. Destination 10/60, 39/188. |
| Forward log loss | pass | 3.90806280831102e-06 | 59 | Ordinary 0.4970043732, sphere 0.4970004651. Source rule groups 11/59, 37/172. Destination 10/60, 39/188. |
| Reverse Brier loss | fail | -4.98222224365463e-07 | 59 | Ordinary 0.1645522275, sphere 0.1645527257. Source rule groups 10/60, 39/188. Destination 11/59, 37/172. |
| Reverse log loss | fail | -1.55811434587871e-06 | 59 | Ordinary 0.510819135, sphere 0.5108206932. Source rule groups 10/60, 39/188. Destination 11/59, 37/172. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20205

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.05328472216437e-06 | 112 | Ordinary 0.08398897623, sphere 0.08399102952. Source rule groups 7/112, 13/119. Destination 9/114, 14/134. |
| Forward log loss | fail | -1.22408428652743e-05 | 112 | Ordinary 0.3079212524, sphere 0.3079334932. Source rule groups 7/112, 13/119. Destination 9/114, 14/134. |
| Reverse Brier loss | pass | 1.41636723835492e-06 | 112 | Ordinary 0.07890174549, sphere 0.07890032912. Source rule groups 9/114, 14/134. Destination 7/112, 13/119. |
| Reverse log loss | pass | 9.33954798026937e-06 | 112 | Ordinary 0.2934813285, sphere 0.293471989. Source rule groups 9/114, 14/134. Destination 7/112, 13/119. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20210

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.54950652045905e-07 | 112 | Ordinary 0.1586789381, sphere 0.1586782832. Source rule groups 22/112, 26/119. Destination 22/114, 27/134. |
| Forward log loss | pass | 1.96716260530971e-06 | 112 | Ordinary 0.4974443221, sphere 0.4974423549. Source rule groups 22/112, 26/119. Destination 22/114, 27/134. |
| Reverse Brier loss | fail | -9.76118884332688e-08 | 112 | Ordinary 0.1646464522, sphere 0.1646465498. Source rule groups 22/114, 27/134. Destination 22/112, 26/119. |
| Reverse log loss | fail | -3.03534242962478e-07 | 112 | Ordinary 0.5111145804, sphere 0.511114884. Source rule groups 22/114, 27/134. Destination 22/112, 26/119. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20215

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.12637202518973e-05 | 16 | Ordinary 0.08433169575, sphere 0.08432043203. Source rule groups 18/215, 2/16. Destination 22/232, 1/16. |
| Forward log loss | pass | 5.44502567011995e-05 | 16 | Ordinary 0.3098897045, sphere 0.3098352543. Source rule groups 18/215, 2/16. Destination 22/232, 1/16. |
| Reverse Brier loss | fail | -4.71253146921979e-08 | 16 | Ordinary 0.07918128277, sphere 0.0791813299. Source rule groups 22/232, 1/16. Destination 18/215, 2/16. |
| Reverse log loss | fail | -2.98569490575495e-07 | 16 | Ordinary 0.2951320784, sphere 0.295132377. Source rule groups 22/232, 1/16. Destination 18/215, 2/16. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20220

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.62299527167931e-06 | 16 | Ordinary 0.1587730357, sphere 0.1587694127. Source rule groups 44/215, 4/16. Destination 46/232, 3/16. |
| Forward log loss | pass | 1.00390539193307e-05 | 16 | Ordinary 0.4977131222, sphere 0.4977030831. Source rule groups 44/215, 4/16. Destination 46/232, 3/16. |
| Reverse Brier loss | fail | -7.79117493021619e-08 | 16 | Ordinary 0.1646671992, sphere 0.1646672771. Source rule groups 46/232, 3/16. Destination 44/215, 4/16. |
| Reverse log loss | fail | -2.41423614544267e-07 | 16 | Ordinary 0.5111795762, sphere 0.5111798177. Source rule groups 46/232, 3/16. Destination 44/215, 4/16. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20225

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.28662802259538e-07 | 72 | Ordinary 0.08412597753, sphere 0.08412610619. Source rule groups 6/78, 14/153. Destination 6/72, 17/176. |
| Forward log loss | fail | -7.65145506120835e-07 | 72 | Ordinary 0.3087438191, sphere 0.3087445842. Source rule groups 6/78, 14/153. Destination 6/72, 17/176. |
| Reverse Brier loss | pass | 2.53166630229118e-07 | 72 | Ordinary 0.07912762221, sphere 0.07912736904. Source rule groups 6/72, 17/176. Destination 6/78, 14/153. |
| Reverse log loss | pass | 1.4980739014292e-06 | 72 | Ordinary 0.2948147223, sphere 0.2948132242. Source rule groups 6/72, 17/176. Destination 6/78, 14/153. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20230

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.40231782868416e-05 | 72 | Ordinary 0.1605019381, sphere 0.1604779149. Source rule groups 20/78, 28/153. Destination 9/72, 40/176. |
| Forward log loss | pass | 6.48028014862412e-05 | 72 | Ordinary 0.5028086274, sphere 0.5027438246. Source rule groups 20/78, 28/153. Destination 9/72, 40/176. |
| Reverse Brier loss | fail | -8.34714139491821e-05 | 72 | Ordinary 0.1668923134, sphere 0.1669757848. Source rule groups 9/72, 40/176. Destination 20/78, 28/153. |
| Reverse log loss | fail | -0.000310089133290115 | 72 | Ordinary 0.5185577505, sphere 0.5188678396. Source rule groups 9/72, 40/176. Destination 20/78, 28/153. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20235

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.23568376106487e-06 | 104 | Ordinary 0.08388259499, sphere 0.08388483067. Source rule groups 9/127, 11/104. Destination 9/123, 14/125. |
| Forward log loss | fail | -1.13351195105138e-05 | 104 | Ordinary 0.3072691523, sphere 0.3072804874. Source rule groups 9/127, 11/104. Destination 9/123, 14/125. |
| Reverse Brier loss | pass | 3.11458240277729e-06 | 104 | Ordinary 0.07890058466, sphere 0.07889747007. Source rule groups 9/123, 14/125. Destination 9/127, 11/104. |
| Reverse log loss | pass | 2.01903844406215e-05 | 104 | Ordinary 0.2934557126, sphere 0.2934355222. Source rule groups 9/123, 14/125. Destination 9/127, 11/104. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20240

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.24856511799043e-07 | 104 | Ordinary 0.1588229995, sphere 0.1588227747. Source rule groups 27/127, 21/104. Destination 21/123, 28/125. |
| Forward log loss | pass | 6.69344135562078e-07 | 104 | Ordinary 0.4978824041, sphere 0.4978817348. Source rule groups 27/127, 21/104. Destination 21/123, 28/125. |
| Reverse Brier loss | fail | -3.37293644944725e-06 | 104 | Ordinary 0.1650229937, sphere 0.1650263667. Source rule groups 21/123, 28/125. Destination 27/127, 21/104. |
| Reverse log loss | fail | -1.16165242369792e-05 | 104 | Ordinary 0.5123149544, sphere 0.5123265709. Source rule groups 21/123, 28/125. Destination 27/127, 21/104. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20245

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 7.25511574913018e-06 | 30 | Ordinary 0.08443110868, sphere 0.08442385356. Source rule groups 17/201, 3/30. Destination 22/211, 1/37. |
| Forward log loss | pass | 4.00998939130148e-05 | 30 | Ordinary 0.3105460835, sphere 0.3105059836. Source rule groups 17/201, 3/30. Destination 22/211, 1/37. |
| Reverse Brier loss | fail | -2.24536335086539e-05 | 30 | Ordinary 0.07941303138, sphere 0.07943548501. Source rule groups 22/211, 1/37. Destination 17/201, 3/30. |
| Reverse log loss | fail | -0.000188811157878888 | 30 | Ordinary 0.296631777, sphere 0.2968205881. Source rule groups 22/211, 1/37. Destination 17/201, 3/30. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20250

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.46199554005245e-07 | 30 | Ordinary 0.1586368471, sphere 0.1586362009. Source rule groups 41/201, 7/30. Destination 41/211, 8/37. |
| Forward log loss | pass | 1.86207870866983e-06 | 30 | Ordinary 0.4973189423, sphere 0.4973170802. Source rule groups 41/201, 7/30. Destination 41/211, 8/37. |
| Reverse Brier loss | fail | -7.9912598546783e-07 | 30 | Ordinary 0.1646197542, sphere 0.1646205533. Source rule groups 41/211, 8/37. Destination 41/201, 7/30. |
| Reverse log loss | fail | -2.40266251938515e-06 | 30 | Ordinary 0.5110362843, sphere 0.511038687. Source rule groups 41/211, 8/37. Destination 41/201, 7/30. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20255

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.53495824991879e-05 | 20 | Ordinary 0.08475774827, sphere 0.08471239869. Source rule groups 17/211, 3/20. Destination 22/223, 1/25. |
| Forward log loss | pass | 0.000204634987589547 | 20 | Ordinary 0.312109864, sphere 0.3119052291. Source rule groups 17/211, 3/20. Destination 22/223, 1/25. |
| Reverse Brier loss | fail | -1.26585269797225e-05 | 20 | Ordinary 0.0794355329, sphere 0.07944819143. Source rule groups 22/223, 1/25. Destination 17/211, 3/20. |
| Reverse log loss | fail | -9.16152392895775e-05 | 20 | Ordinary 0.2967387288, sphere 0.296830344. Source rule groups 22/223, 1/25. Destination 17/211, 3/20. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20260

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.74170271538543e-08 | 20 | Ordinary 0.158688766, sphere 0.1586887486. Source rule groups 44/211, 4/20. Destination 44/223, 5/25. |
| Forward log loss | pass | 5.22696619320584e-08 | 20 | Ordinary 0.4974777517, sphere 0.4974776995. Source rule groups 44/211, 4/20. Destination 44/223, 5/25. |
| Reverse Brier loss | pass | 3.26522391624895e-08 | 20 | Ordinary 0.1646989382, sphere 0.1646989056. Source rule groups 44/223, 5/25. Destination 44/211, 4/20. |
| Reverse log loss | pass | 1.0011615625416e-07 | 20 | Ordinary 0.5112785815, sphere 0.5112784813. Source rule groups 44/223, 5/25. Destination 44/211, 4/20. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20265

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** All four checks failed the stated criterion on these records. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.03452080667393e-05 | 103 | Ordinary 0.08427176059, sphere 0.0842821058. Source rule groups 5/103, 15/128. Destination 9/103, 14/145. |
| Forward log loss | fail | -9.01630156233124e-05 | 103 | Ordinary 0.3097343381, sphere 0.3098245011. Source rule groups 5/103, 15/128. Destination 9/103, 14/145. |
| Reverse Brier loss | fail | -9.73963607819872e-08 | 103 | Ordinary 0.07902481829, sphere 0.07902491568. Source rule groups 9/103, 14/145. Destination 5/103, 15/128. |
| Reverse log loss | fail | -5.08771522078622e-07 | 103 | Ordinary 0.2942175754, sphere 0.2942180842. Source rule groups 9/103, 14/145. Destination 5/103, 15/128. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 0 and UAD sphere coordinates (0, 0, -1).

## Phase 20270

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: both [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 7.39842664271295e-07 | 103 | Ordinary 0.1587946784, sphere 0.1587939385. Source rule groups 20/103, 28/128. Destination 21/103, 28/145. |
| Forward log loss | pass | 2.18916697952709e-06 | 103 | Ordinary 0.4977936522, sphere 0.497791463. Source rule groups 20/103, 28/128. Destination 21/103, 28/145. |
| Reverse Brier loss | pass | 3.64030337263177e-08 | 103 | Ordinary 0.1647603984, sphere 0.164760362. Source rule groups 21/103, 28/145. Destination 20/103, 28/128. |
| Reverse log loss | pass | 1.07575961139084e-07 | 103 | Ordinary 0.5114714958, sphere 0.5114713883. Source rule groups 21/103, 28/145. Destination 20/103, 28/128. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20275

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.16625557955441e-06 | 14 | Ordinary 0.08419698957, sphere 0.08419582332. Source rule groups 2/21, 18/210. Destination 1/14, 22/234. |
| Forward log loss | pass | 6.42975085385356e-06 | 14 | Ordinary 0.3091696346, sphere 0.3091632048. Source rule groups 2/21, 18/210. Destination 1/14, 22/234. |
| Reverse Brier loss | pass | 2.50952737756993e-08 | 14 | Ordinary 0.07915624577, sphere 0.07915622067. Source rule groups 1/14, 22/234. Destination 2/21, 18/210. |
| Reverse log loss | pass | 1.45135594986634e-07 | 14 | Ordinary 0.2949848464, sphere 0.2949847013. Source rule groups 1/14, 22/234. Destination 2/21, 18/210. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20280

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.50439140311764e-08 | 14 | Ordinary 0.1586982971, sphere 0.1586982821. Source rule groups 4/21, 44/210. Destination 3/14, 46/234. |
| Forward log loss | pass | 4.52134285011674e-08 | 14 | Ordinary 0.4975065812, sphere 0.497506536. Source rule groups 4/21, 44/210. Destination 3/14, 46/234. |
| Reverse Brier loss | pass | 1.15559727059678e-06 | 14 | Ordinary 0.1647579782, sphere 0.1647568226. Source rule groups 3/14, 46/234. Destination 4/21, 44/210. |
| Reverse log loss | pass | 3.41189083796767e-06 | 14 | Ordinary 0.5114580876, sphere 0.5114546758. Source rule groups 3/14, 46/234. Destination 4/21, 44/210. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20285

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.17603940211708e-10 | 33 | Ordinary 0.08415666308, sphere 0.08415666246. Source rule groups 3/38, 17/193. Destination 5/33, 18/215. |
| Forward log loss | pass | 3.50892215283949e-09 | 33 | Ordinary 0.3089324841, sphere 0.3089324805. Source rule groups 3/38, 17/193. Destination 5/33, 18/215. |
| Reverse Brier loss | pass | 3.07345047816654e-05 | 33 | Ordinary 0.07947258358, sphere 0.07944184908. Source rule groups 5/33, 18/215. Destination 3/38, 17/193. |
| Reverse log loss | pass | 0.000138745345897362 | 33 | Ordinary 0.2965193989, sphere 0.2963806536. Source rule groups 5/33, 18/215. Destination 3/38, 17/193. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20290

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 5.50658090042733e-07 | 33 | Ordinary 0.1588178642, sphere 0.1588173136. Source rule groups 8/38, 40/193. Destination 3/33, 46/215. |
| Forward log loss | pass | 1.63970444905237e-06 | 33 | Ordinary 0.4978648913, sphere 0.4978632515. Source rule groups 8/38, 40/193. Destination 3/33, 46/215. |
| Reverse Brier loss | fail | -6.51532734094185e-05 | 33 | Ordinary 0.1651986524, sphere 0.1652638057. Source rule groups 3/33, 46/215. Destination 8/38, 40/193. |
| Reverse log loss | fail | -0.000256562867281263 | 33 | Ordinary 0.513091211, sphere 0.5133477739. Source rule groups 3/33, 46/215. Destination 8/38, 40/193. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20295

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 3 | Source rule groups 0/7, 20/224. Destination 2/3, 21/245. |
| Forward log loss | insufficient | — | 3 | Source rule groups 0/7, 20/224. Destination 2/3, 21/245. |
| Reverse Brier loss | insufficient | — | 3 | Source rule groups 2/3, 21/245. Destination 0/7, 20/224. |
| Reverse log loss | insufficient | — | 3 | Source rule groups 2/3, 21/245. Destination 0/7, 20/224. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 20300

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Too little support — Forward Brier loss, Forward log loss, Reverse Brier loss, Reverse log loss. Compound answer **undetermined**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | insufficient | — | 3 | Source rule groups 2/7, 46/224. Destination 0/3, 49/245. |
| Forward log loss | insufficient | — | 3 | Source rule groups 2/7, 46/224. Destination 0/3, 49/245. |
| Reverse Brier loss | insufficient | — | 3 | Source rule groups 0/3, 49/245. Destination 2/7, 46/224. |
| Reverse log loss | insufficient | — | 3 | Source rule groups 0/3, 49/245. Destination 2/7, 46/224. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Undetermined.

The ordered check results have ordinary code 80 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, 0.333333333333333).

## Phase 20305

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.18810056985719e-06 | 13 | Ordinary 0.0840996729, sphere 0.084100861. Source rule groups 1/13, 19/218. Destination 2/13, 21/235. |
| Forward log loss | fail | -6.74189239996403e-06 | 13 | Ordinary 0.3085949726, sphere 0.3086017145. Source rule groups 1/13, 19/218. Destination 2/13, 21/235. |
| Reverse Brier loss | pass | 1.84847853689357e-05 | 13 | Ordinary 0.07930741559, sphere 0.0792889308. Source rule groups 2/13, 21/235. Destination 1/13, 19/218. |
| Reverse log loss | pass | 7.92242761107897e-05 | 13 | Ordinary 0.2956773258, sphere 0.2955981016. Source rule groups 2/13, 21/235. Destination 1/13, 19/218. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20310

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.5509001288504e-06 | 13 | Ordinary 0.1588039271, sphere 0.1588013762. Source rule groups 3/13, 45/218. Destination 2/13, 47/235. |
| Forward log loss | pass | 7.21702888273335e-06 | 13 | Ordinary 0.4978110505, sphere 0.4978038335. Source rule groups 3/13, 45/218. Destination 2/13, 47/235. |
| Reverse Brier loss | fail | -5.10894293870301e-07 | 13 | Ordinary 0.1647213228, sphere 0.1647218337. Source rule groups 2/13, 47/235. Destination 3/13, 45/218. |
| Reverse log loss | fail | -1.66658398681463e-06 | 13 | Ordinary 0.5113518389, sphere 0.5113535055. Source rule groups 2/13, 47/235. Destination 3/13, 45/218. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20315

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.15760340202442e-07 | 30 | Ordinary 0.08414961385, sphere 0.08414972961. Source rule groups 4/44, 16/187. Destination 3/30, 20/218. |
| Forward log loss | fail | -6.79256713098653e-07 | 30 | Ordinary 0.308890676, sphere 0.3088913552. Source rule groups 4/44, 16/187. Destination 3/30, 20/218. |
| Reverse Brier loss | pass | 8.88154728970192e-07 | 30 | Ordinary 0.07916798028, sphere 0.07916709213. Source rule groups 3/30, 20/218. Destination 4/44, 16/187. |
| Reverse log loss | pass | 4.78629237071759e-06 | 30 | Ordinary 0.2950455197, sphere 0.2950407334. Source rule groups 3/30, 20/218. Destination 4/44, 16/187. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20320

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 7.87264589554304e-05 | 30 | Ordinary 0.1615934954, sphere 0.161514769. Source rule groups 13/44, 35/187. Destination 0/30, 49/218. |
| Forward log loss | pass | 0.000205629638371674 | 30 | Ordinary 0.5057352828, sphere 0.5055296532. Source rule groups 13/44, 35/187. Destination 0/30, 49/218. |
| Reverse Brier loss | fail | -0.00174753834415059 | 30 | Ordinary 0.1700540325, sphere 0.1718015708. Source rule groups 0/30, 49/218. Destination 13/44, 35/187. |
| Reverse log loss | fail | -0.0101591643306651 | 30 | Ordinary 0.532639932, sphere 0.5427990963. Source rule groups 0/30, 49/218. Destination 13/44, 35/187. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20325

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.87890317693284e-07 | 5 | Ordinary 0.08419394376, sphere 0.08419413165. Source rule groups 0/5, 20/226. Destination 2/6, 21/242. |
| Forward log loss | fail | -1.19988958718897e-06 | 5 | Ordinary 0.3091661882, sphere 0.3091673881. Source rule groups 0/5, 20/226. Destination 2/6, 21/242. |
| Reverse Brier loss | pass | 0.000146127728531453 | 5 | Ordinary 0.08002973789, sphere 0.07988361017. Source rule groups 2/6, 21/242. Destination 0/5, 20/226. |
| Reverse log loss | pass | 0.000428942991639591 | 5 | Ordinary 0.2981599525, sphere 0.2977310095. Source rule groups 2/6, 21/242. Destination 0/5, 20/226. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20330

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 3.56770814061158e-06 | 5 | Ordinary 0.1588926538, sphere 0.1588890861. Source rule groups 1/5, 47/226. Destination 0/6, 49/242. |
| Forward log loss | pass | 1.00921622403494e-05 | 5 | Ordinary 0.4980719685, sphere 0.4980618763. Source rule groups 1/5, 47/226. Destination 0/6, 49/242. |
| Reverse Brier loss | fail | -2.01785382823172e-05 | 5 | Ordinary 0.1647485158, sphere 0.1647686944. Source rule groups 0/6, 49/242. Destination 1/5, 47/226. |
| Reverse log loss | fail | -8.8177208663609e-05 | 5 | Ordinary 0.5114962157, sphere 0.5115843929. Source rule groups 0/6, 49/242. Destination 1/5, 47/226. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20335

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.66125349088209e-06 | 15 | Ordinary 0.08403132645, sphere 0.0840286652. Source rule groups 0/15, 20/216. Destination 1/19, 22/229. |
| Forward log loss | pass | 2.48633458334591e-05 | 15 | Ordinary 0.3080754788, sphere 0.3080506155. Source rule groups 0/15, 20/216. Destination 1/19, 22/229. |
| Reverse Brier loss | pass | 2.81701156884528e-06 | 15 | Ordinary 0.07904065309, sphere 0.07903783608. Source rule groups 1/19, 22/229. Destination 0/15, 20/216. |
| Reverse log loss | pass | 1.81631379708724e-05 | 15 | Ordinary 0.2942764689, sphere 0.2942583057. Source rule groups 1/19, 22/229. Destination 0/15, 20/216. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20340

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 0.00014038495552593 | 15 | Ordinary 0.1609807275, sphere 0.1608403425. Source rule groups 6/15, 42/216. Destination 2/19, 47/229. |
| Forward log loss | pass | 0.000330763219043129 | 15 | Ordinary 0.5034256489, sphere 0.5030948857. Source rule groups 6/15, 42/216. Destination 2/19, 47/229. |
| Reverse Brier loss | fail | -5.3293477188826e-05 | 15 | Ordinary 0.1657934988, sphere 0.1658467923. Source rule groups 2/19, 47/229. Destination 6/15, 42/216. |
| Reverse log loss | fail | -0.000197363068652923 | 15 | Ordinary 0.5149880174, sphere 0.5151853804. Source rule groups 2/19, 47/229. Destination 6/15, 42/216. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20345

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -9.6522788746306e-06 | 19 | Ordinary 0.0843548572, sphere 0.08436450948. Source rule groups 1/25, 19/206. Destination 3/19, 20/229. |
| Forward log loss | fail | -7.18464563407295e-05 | 19 | Ordinary 0.3102648491, sphere 0.3103366956. Source rule groups 1/25, 19/206. Destination 3/19, 20/229. |
| Reverse Brier loss | pass | 5.28849684398452e-05 | 19 | Ordinary 0.07979120821, sphere 0.07973832324. Source rule groups 3/19, 20/229. Destination 1/25, 19/206. |
| Reverse log loss | pass | 0.000228734194202773 | 19 | Ordinary 0.2980861258, sphere 0.2978573916. Source rule groups 3/19, 20/229. Destination 1/25, 19/206. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20350

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.2832621050557e-09 | 19 | Ordinary 0.1586868966, sphere 0.1586868903. Source rule groups 5/25, 43/206. Destination 4/19, 45/229. |
| Forward log loss | pass | 1.89639050018897e-08 | 19 | Ordinary 0.4974721612, sphere 0.4974721423. Source rule groups 5/25, 43/206. Destination 4/19, 45/229. |
| Reverse Brier loss | pass | 3.75320887702202e-07 | 19 | Ordinary 0.1647195171, sphere 0.1647191418. Source rule groups 4/19, 45/229. Destination 5/25, 43/206. |
| Reverse log loss | pass | 1.12340034386094e-06 | 19 | Ordinary 0.5113417564, sphere 0.511340633. Source rule groups 4/19, 45/229. Destination 5/25, 43/206. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20355

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 9.24019357001482e-08 | 71 | Ordinary 0.08396512618, sphere 0.08396503378. Source rule groups 4/74, 16/157. Destination 5/71, 18/177. |
| Forward log loss | pass | 2.47250891732831e-06 | 71 | Ordinary 0.3077314586, sphere 0.3077289861. Source rule groups 4/74, 16/157. Destination 5/71, 18/177. |
| Reverse Brier loss | pass | 4.11524779672656e-06 | 71 | Ordinary 0.07890491334, sphere 0.07890079809. Source rule groups 5/71, 18/177. Destination 4/74, 16/157. |
| Reverse log loss | pass | 2.6535700355268e-05 | 71 | Ordinary 0.2934657048, sphere 0.2934391691. Source rule groups 5/71, 18/177. Destination 4/74, 16/157. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20360

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.36094155031674e-07 | 71 | Ordinary 0.158829829, sphere 0.1588295929. Source rule groups 14/74, 34/157. Destination 15/71, 34/177. |
| Forward log loss | pass | 6.57417808802574e-07 | 71 | Ordinary 0.4979026155, sphere 0.4979019581. Source rule groups 14/74, 34/157. Destination 15/71, 34/177. |
| Reverse Brier loss | pass | 5.28151690715184e-07 | 71 | Ordinary 0.1648323056, sphere 0.1648317774. Source rule groups 15/71, 34/177. Destination 14/74, 34/157. |
| Reverse log loss | pass | 1.58848703502024e-06 | 71 | Ordinary 0.5116945692, sphere 0.5116929807. Source rule groups 15/71, 34/177. Destination 14/74, 34/157. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20365

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -7.43284218548967e-07 | 6 | Ordinary 0.08418279271, sphere 0.08418353599. Source rule groups 0/6, 20/225. Destination 1/7, 22/241. |
| Forward log loss | fail | -5.05349835927538e-06 | 6 | Ordinary 0.3091031065, sphere 0.30910816. Source rule groups 0/6, 20/225. Destination 1/7, 22/241. |
| Reverse Brier loss | pass | 2.40696213947289e-05 | 6 | Ordinary 0.07942234453, sphere 0.07939827491. Source rule groups 1/7, 22/241. Destination 0/6, 20/225. |
| Reverse log loss | pass | 0.000100410889614433 | 6 | Ordinary 0.2962477766, sphere 0.2961473657. Source rule groups 1/7, 22/241. Destination 0/6, 20/225. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20370

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: at least one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.36159060216512e-05 | 6 | Ordinary 0.1590765279, sphere 0.159052912. Source rule groups 2/6, 46/225. Destination 1/7, 48/241. |
| Forward log loss | pass | 5.83909358529699e-05 | 6 | Ordinary 0.498500927, sphere 0.498442536. Source rule groups 2/6, 46/225. Destination 1/7, 48/241. |
| Reverse Brier loss | fail | -2.34564813267335e-07 | 6 | Ordinary 0.1647275863, sphere 0.1647278209. Source rule groups 1/7, 48/241. Destination 2/6, 46/225. |
| Reverse log loss | fail | -7.52163010764306e-07 | 6 | Ordinary 0.5113700644, sphere 0.5113708166. Source rule groups 1/7, 48/241. Destination 2/6, 46/225. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20375

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.78770495656844e-07 | 57 | Ordinary 0.0841347285, sphere 0.08413490727. Source rule groups 15/174, 5/57. Destination 16/181, 7/67. |
| Forward log loss | fail | -1.07440940744219e-06 | 57 | Ordinary 0.3087987704, sphere 0.3087998448. Source rule groups 15/174, 5/57. Destination 16/181, 7/67. |
| Reverse Brier loss | pass | 1.06557212962988e-06 | 57 | Ordinary 0.07916627292, sphere 0.07916520734. Source rule groups 16/181, 7/67. Destination 15/174, 5/57. |
| Reverse log loss | pass | 5.84382592588861e-06 | 57 | Ordinary 0.2950329473, sphere 0.2950271035. Source rule groups 16/181, 7/67. Destination 15/174, 5/57. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20380

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [nearest chloride within 5 Å] and [decreasing distance to the named partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 8.19330504943649e-05 | 57 | Ordinary 0.1624769964, sphere 0.1623950633. Source rule groups 32/174, 16/57. Destination 44/181, 5/67. |
| Forward log loss | pass | 0.000216664108414255 | 57 | Ordinary 0.5084040912, sphere 0.5081874271. Source rule groups 32/174, 16/57. Destination 44/181, 5/67. |
| Reverse Brier loss | fail | -0.000366357814004042 | 57 | Ordinary 0.1688423801, sphere 0.1692087379. Source rule groups 44/181, 5/67. Destination 32/174, 16/57. |
| Reverse log loss | fail | -0.00158061025075251 | 57 | Ordinary 0.5257467839, sphere 0.5273273942. Source rule groups 44/181, 5/67. Destination 32/174, 16/57. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20385

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.28767250862083e-07 | 65 | Ordinary 0.084187155, sphere 0.08418728377. Source rule groups 5/65, 15/166. Destination 7/67, 16/181. |
| Forward log loss | fail | -8.32341066570041e-07 | 65 | Ordinary 0.30912338, sphere 0.3091242124. Source rule groups 5/65, 15/166. Destination 7/67, 16/181. |
| Reverse Brier loss | pass | 1.98450646073101e-06 | 65 | Ordinary 0.0792325226, sphere 0.0792305381. Source rule groups 7/67, 16/181. Destination 5/65, 15/166. |
| Reverse log loss | pass | 1.08210650860974e-05 | 65 | Ordinary 0.2954096476, sphere 0.2953988265. Source rule groups 7/67, 16/181. Destination 5/65, 15/166. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20390

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [nearest chloride within 5 Å] and [partner ranked nearest in at least two previous snapshots]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.91213169839999e-06 | 65 | Ordinary 0.1594646529, sphere 0.1594577408. Source rule groups 15/65, 33/166. Destination 8/67, 41/181. |
| Forward log loss | pass | 1.99284261924726e-05 | 65 | Ordinary 0.4997819714, sphere 0.499762043. Source rule groups 15/65, 33/166. Destination 8/67, 41/181. |
| Reverse Brier loss | fail | -6.38472831328563e-05 | 65 | Ordinary 0.1658960381, sphere 0.1659598854. Source rule groups 8/67, 41/181. Destination 15/65, 33/166. |
| Reverse log loss | fail | -0.000239046420403177 | 65 | Ordinary 0.5153195765, sphere 0.5155586229. Source rule groups 8/67, 41/181. Destination 15/65, 33/166. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20395

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 4.91104249530916e-07 | 52 | Ordinary 0.08418714344, sphere 0.08418665234. Source rule groups 15/179, 5/52. Destination 18/191, 5/57. |
| Forward log loss | pass | 2.81114279815364e-06 | 52 | Ordinary 0.3091173839, sphere 0.3091145727. Source rule groups 15/179, 5/52. Destination 18/191, 5/57. |
| Reverse Brier loss | pass | 4.09772771686745e-08 | 52 | Ordinary 0.07916156657, sphere 0.07916152559. Source rule groups 18/191, 5/57. Destination 15/179, 5/52. |
| Reverse log loss | pass | 2.37490126009376e-07 | 52 | Ordinary 0.2950157586, sphere 0.2950155211. Source rule groups 18/191, 5/57. Destination 15/179, 5/52. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20400

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [nearest chloride within 5 Å] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.21461158400604e-06 | 52 | Ordinary 0.1585546172, sphere 0.1585524026. Source rule groups 39/179, 9/52. Destination 39/191, 10/57. |
| Forward log loss | pass | 6.99996108538548e-06 | 52 | Ordinary 0.4970568586, sphere 0.4970498586. Source rule groups 39/179, 9/52. Destination 39/191, 10/57. |
| Reverse Brier loss | pass | 3.32966471755514e-07 | 52 | Ordinary 0.1645172666, sphere 0.1645169337. Source rule groups 39/191, 10/57. Destination 39/179, 9/52. |
| Reverse log loss | pass | 1.12301797472458e-06 | 52 | Ordinary 0.5107059243, sphere 0.5107048013. Source rule groups 39/191, 10/57. Destination 39/179, 9/52. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20405

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward log loss, Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -5.43297919569641e-07 | 99 | Ordinary 0.0838467539, sphere 0.0838472972. Source rule groups 14/132, 6/99. Destination 16/147, 7/101. |
| Forward log loss | pass | 4.23583049580234e-07 | 99 | Ordinary 0.3070164191, sphere 0.3070159955. Source rule groups 14/132, 6/99. Destination 16/147, 7/101. |
| Reverse Brier loss | pass | 5.29184005064465e-06 | 99 | Ordinary 0.07881719568, sphere 0.07881190384. Source rule groups 16/147, 7/101. Destination 14/132, 6/99. |
| Reverse log loss | pass | 3.5091644457752e-05 | 99 | Ordinary 0.2929400439, sphere 0.2929049523. Source rule groups 16/147, 7/101. Destination 14/132, 6/99. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 13 and UAD sphere coordinates (0.197530864197531, 0.790123456790123, -0.580246913580247).

## Phase 20410

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [nearest chloride within 5 Å] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 8.84019210084519e-07 | 99 | Ordinary 0.1587441826, sphere 0.1587432986. Source rule groups 29/132, 19/99. Destination 29/147, 20/101. |
| Forward log loss | pass | 2.63652732074293e-06 | 99 | Ordinary 0.4976400197, sphere 0.4976373832. Source rule groups 29/132, 19/99. Destination 29/147, 20/101. |
| Reverse Brier loss | pass | 6.09172703947003e-09 | 99 | Ordinary 0.1646962238, sphere 0.1646962177. Source rule groups 29/147, 20/101. Destination 29/132, 19/99. |
| Reverse log loss | pass | 1.9029506304058e-08 | 99 | Ordinary 0.5112701471, sphere 0.5112701281. Source rule groups 29/147, 20/101. Destination 29/132, 19/99. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20415

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 5.96914467299037e-07 | 46 | Ordinary 0.0842023434, sphere 0.08420174649. Source rule groups 6/60, 14/171. Destination 4/46, 19/202. |
| Forward log loss | pass | 3.30752411092927e-06 | 46 | Ordinary 0.3092107785, sphere 0.309207471. Source rule groups 6/60, 14/171. Destination 4/46, 19/202. |
| Reverse Brier loss | pass | 2.99944077769565e-08 | 46 | Ordinary 0.07915899106, sphere 0.07915896107. Source rule groups 4/46, 19/202. Destination 6/60, 14/171. |
| Reverse log loss | pass | 1.74056016655211e-07 | 46 | Ordinary 0.2950008171, sphere 0.2950006431. Source rule groups 4/46, 19/202. Destination 6/60, 14/171. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20420

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [decreasing distance to the named partner] and [partner ranked nearest in at least two previous snapshots]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.14395816379287e-05 | 46 | Ordinary 0.1615623482, sphere 0.1615009086. Source rule groups 17/60, 31/171. Destination 3/46, 46/202. |
| Forward log loss | pass | 0.000160883279652912 | 46 | Ordinary 0.5057632977, sphere 0.5056024144. Source rule groups 17/60, 31/171. Destination 3/46, 46/202. |
| Reverse Brier loss | fail | -0.000485771837875904 | 46 | Ordinary 0.1689911082, sphere 0.16947688. Source rule groups 3/46, 46/202. Destination 17/60, 31/171. |
| Reverse log loss | fail | -0.00211366589011808 | 46 | Ordinary 0.5266659601, sphere 0.528779626. Source rule groups 3/46, 46/202. Destination 17/60, 31/171. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20425

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -1.05487958257378e-07 | 66 | Ordinary 0.08412433702, sphere 0.08412444251. Source rule groups 14/158, 6/73. Destination 19/182, 4/66. |
| Forward log loss | fail | -6.45182100023067e-07 | 66 | Ordinary 0.3087331914, sphere 0.3087338366. Source rule groups 14/158, 6/73. Destination 19/182, 4/66. |
| Reverse Brier loss | pass | 7.65965843183003e-07 | 66 | Ordinary 0.07917192219, sphere 0.07917115623. Source rule groups 19/182, 4/66. Destination 14/158, 6/73. |
| Reverse log loss | pass | 3.5546067450043e-06 | 66 | Ordinary 0.2950527729, sphere 0.2950492183. Source rule groups 19/182, 4/66. Destination 14/158, 6/73. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20430

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [decreasing distance to the named partner] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.44936178711574e-05 | 66 | Ordinary 0.1602116171, sphere 0.1601871235. Source rule groups 29/158, 19/73. Destination 40/182, 9/66. |
| Forward log loss | pass | 6.62350967192138e-05 | 66 | Ordinary 0.5019299547, sphere 0.5018637196. Source rule groups 29/158, 19/73. Destination 40/182, 9/66. |
| Reverse Brier loss | fail | -5.06593090917051e-05 | 66 | Ordinary 0.166381339, sphere 0.1664319983. Source rule groups 40/182, 9/66. Destination 29/158, 19/73. |
| Reverse log loss | fail | -0.0001818093761774 | 66 | Ordinary 0.5168122499, sphere 0.5169940593. Source rule groups 40/182, 9/66. Destination 29/158, 19/73. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20435

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -3.83767928407996e-07 | 104 | Ordinary 0.08408093761, sphere 0.08408132137. Source rule groups 11/119, 9/112. Destination 15/144, 8/104. |
| Forward log loss | fail | -2.26072050074633e-06 | 104 | Ordinary 0.3084678622, sphere 0.3084701229. Source rule groups 11/119, 9/112. Destination 15/144, 8/104. |
| Reverse Brier loss | pass | 1.5451017128798e-06 | 104 | Ordinary 0.0791080602, sphere 0.0791065151. Source rule groups 15/144, 8/104. Destination 11/119, 9/112. |
| Reverse log loss | pass | 9.13500326393812e-06 | 104 | Ordinary 0.2946845497, sphere 0.2946754147. Source rule groups 15/144, 8/104. Destination 11/119, 9/112. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20440

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [decreasing distance to the named partner] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 2.21362011348925e-06 | 104 | Ordinary 0.1585705817, sphere 0.1585683681. Source rule groups 27/119, 21/112. Destination 30/144, 19/104. |
| Forward log loss | pass | 6.71328174789432e-06 | 104 | Ordinary 0.4971078372, sphere 0.4971011239. Source rule groups 27/119, 21/112. Destination 30/144, 19/104. |
| Reverse Brier loss | fail | -5.02222944120945e-07 | 104 | Ordinary 0.1644946724, sphere 0.1644951746. Source rule groups 30/144, 19/104. Destination 27/119, 21/112. |
| Reverse log loss | fail | -1.51465974973508e-06 | 104 | Ordinary 0.5106405709, sphere 0.5106420856. Source rule groups 30/144, 19/104. Destination 27/119, 21/112. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20445

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.62809296753109e-08 | 55 | Ordinary 0.08409777427, sphere 0.08409770798. Source rule groups 4/55, 16/176. Destination 4/56, 19/192. |
| Forward log loss | pass | 5.06362525576343e-07 | 55 | Ordinary 0.3085661349, sphere 0.3085656286. Source rule groups 4/55, 16/176. Destination 4/56, 19/192. |
| Reverse Brier loss | pass | 1.28936515204903e-06 | 55 | Ordinary 0.07910544941, sphere 0.07910416005. Source rule groups 4/56, 19/192. Destination 4/55, 16/176. |
| Reverse log loss | pass | 7.9814719457505e-06 | 55 | Ordinary 0.294671618, sphere 0.2946636365. Source rule groups 4/56, 19/192. Destination 4/55, 16/176. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20450

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [partner ranked nearest in at least two previous snapshots] and [another nearby sodium competing for the partner]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Forward Brier loss, Forward log loss. Failed — Reverse Brier loss, Reverse log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 7.59763063296059e-08 | 55 | Ordinary 0.1586343651, sphere 0.1586342891. Source rule groups 12/55, 36/176. Destination 12/56, 37/192. |
| Forward log loss | pass | 2.27862919977007e-07 | 55 | Ordinary 0.4973131536, sphere 0.4973129257. Source rule groups 12/55, 36/176. Destination 12/56, 37/192. |
| Reverse Brier loss | fail | -4.63745795653558e-07 | 55 | Ordinary 0.1646494755, sphere 0.1646499392. Source rule groups 12/56, 37/192. Destination 12/55, 36/176. |
| Reverse log loss | fail | -1.41096544903352e-06 | 55 | Ordinary 0.5111273689, sphere 0.5111287799. Source rule groups 12/56, 37/192. Destination 12/55, 36/176. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 36 and UAD sphere coordinates (0.8, 0, -0.6).

## Phase 20455

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -2.57739094386422e-07 | 94 | Ordinary 0.08395190561, sphere 0.08395216335. Source rule groups 7/94, 13/137. Destination 6/96, 17/152. |
| Forward log loss | fail | -9.34843344790881e-07 | 94 | Ordinary 0.3076658215, sphere 0.3076667563. Source rule groups 7/94, 13/137. Destination 6/96, 17/152. |
| Reverse Brier loss | pass | 4.94814095322593e-06 | 94 | Ordinary 0.0790524795, sphere 0.07904753136. Source rule groups 6/96, 17/152. Destination 7/94, 13/137. |
| Reverse log loss | pass | 3.0128644756322e-05 | 94 | Ordinary 0.2943092352, sphere 0.2942791066. Source rule groups 6/96, 17/152. Destination 7/94, 13/137. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20460

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [partner ranked nearest in at least two previous snapshots] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 6.59965377819427e-07 | 94 | Ordinary 0.1588457962, sphere 0.1588451363. Source rule groups 18/94, 30/137. Destination 20/96, 29/152. |
| Forward log loss | pass | 1.92160945644559e-06 | 94 | Ordinary 0.4979484929, sphere 0.4979465713. Source rule groups 18/94, 30/137. Destination 20/96, 29/152. |
| Reverse Brier loss | pass | 1.5510031245447e-07 | 94 | Ordinary 0.1648258058, sphere 0.1648256507. Source rule groups 20/96, 29/152. Destination 18/94, 30/137. |
| Reverse log loss | pass | 4.500751523695e-07 | 94 | Ordinary 0.5116762498, sphere 0.5116757998. Source rule groups 20/96, 29/152. Destination 18/94, 30/137. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).

## Phase 20465

Salt-water partner contact. Outcome: contact with the named chloride within two snapshots. Rule: exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Passed — Reverse Brier loss, Reverse log loss. Failed — Forward Brier loss, Forward log loss. Compound answer **no**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | fail | -6.21656525211234e-06 | 96 | Ordinary 0.08413774748, sphere 0.08414396404. Source rule groups 15/134, 5/97. Destination 15/152, 8/96. |
| Forward log loss | fail | -4.91985802564265e-05 | 96 | Ordinary 0.3088680314, sphere 0.30891723. Source rule groups 15/134, 5/97. Destination 15/152, 8/96. |
| Reverse Brier loss | pass | 4.8485780353158e-07 | 96 | Ordinary 0.07896454421, sphere 0.07896405936. Source rule groups 15/152, 8/96. Destination 15/134, 5/97. |
| Reverse log loss | pass | 3.10127543007299e-06 | 96 | Ordinary 0.2938583698, sphere 0.2938552685. Source rule groups 15/152, 8/96. Destination 15/134, 5/97. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact with the named chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? No.

The ordered check results have ordinary code 4 and UAD sphere coordinates (0, 0.8, -0.6).

## Phase 20470

Salt-water partner contact. Outcome: contact exclusively with a different chloride within two snapshots. Rule: exactly one of [another nearby sodium competing for the partner] and [at least 90° separating the two nearest chloride directions]. Did spherical pooling of the rule-specific and overall rates beat ordinary pooling in both transfer directions under both losses?

**Conclusion.** Spherical pooling improved on the ordinary midpoint across both losses and directions on these records. All four checks passed. Compound answer **yes**.

| Check | Result | Score | Support | Observation |
| --- | --- | ---: | ---: | --- |
| Forward Brier loss | pass | 1.22013857997705e-06 | 96 | Ordinary 0.1589407693, sphere 0.1589395492. Source rule groups 30/134, 18/97. Destination 29/152, 20/96. |
| Forward log loss | pass | 3.44244983369046e-06 | 96 | Ordinary 0.4982317861, sphere 0.4982283437. Source rule groups 30/134, 18/97. Destination 29/152, 20/96. |
| Reverse Brier loss | pass | 3.00729189856019e-07 | 96 | Ordinary 0.1648740398, sphere 0.1648737391. Source rule groups 29/152, 20/96. Destination 30/134, 18/97. |
| Reverse log loss | pass | 8.92027345544832e-07 | 96 | Ordinary 0.5118267372, sphere 0.5118258452. Source rule groups 29/152, 20/96. Destination 30/134, 18/97. |

**Who** supplied the observations? Salt-water partner contact. **What** was tested? contact exclusively with a different chloride within two snapshots. **Where** can the source be traced? `results/focal_view/phases.tsv`. **Why** was this the decision? The four checks above use the registered criterion for ordinary loss minus spherical loss. **When** were the records split? Checkpoint frames ≤158 for calibration and ≥162 for evaluation. Repeated ions share one trajectory. **How** are the forecasts compared? Use the same two rate estimates and evaluate each midpoint with Brier and log loss. **If** the transfer direction is reversed? The last two checks reverse which split supplies the estimates. **Can** all four criteria be affirmed? Yes.

The ordered check results have ordinary code 40 and UAD sphere coordinates (0.666666666666667, 0.666666666666667, -0.333333333333333).
