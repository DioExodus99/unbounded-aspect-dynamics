# What gives a system a point of view? Phases 1455–2454

**A selected observer, a position, and oriented axes were sufficient to compute a spatial point of view in our task.** They let a program answer “to my left” and “behind me” for two different observers in the same world. In awake people, coordinating seen and felt touch also changed whether an artificial hand felt like theirs. The sleep data bring us closer to the harder question of *having any experience at all*. Fourteen awakenings included an affirmative experience report without recall of its content. The new EEG test did not find an interaction that reliably predicted both experience reports and detail across studies. The evidence identifies ingredients of spatial perspective and perceived bodily ownership. Which process generates a subject for whom anything feels like something remains open.

## What counted as one phase

| Phases | Unit and question | Where to inspect it |
| --- | --- | --- |
| 1455–1807 | 353 people, one timing contrast each. Does touch change while ownership stays fixed, or do they change together? | [Ownership outcomes](../results/pov/ownership.tsv) |
| 1808–2115 | 308 Zhang awakenings from 28 people. How well can EEG forecast an affirmative report and recalled content in a held-out person? | [Awakening forecasts](../results/pov/awakenings.tsv) |
| 2116–2361 | 246 Oudiette/Lacaux awakenings from 63 people, including 11 missing reports. Does the distinction transfer? | [All four EEG transfer and holdout comparisons](../results/pov/sleep_scores.tsv) |
| 2362–2425 | 64 crossed interventions on the public gpt-oss attention implementation. Which source can causally affect its output? | [Intervention results](../results/pov/attention.tsv) |
| 2426–2449 | 24 judgments by the current assistant on 12 new scenes, two observers per scene | [Frozen answers](../results/pov/session_answers.tsv) · [Scored comparisons](../results/pov/spatial.tsv) |
| 2450–2454 | Four mathematical or code controls and one cross-study synthesis | [Five closing phases](pov/phases_2450_2454.md) |

The 1,000 numbered records reuse four kinds of evidence. The study teams collected the human data. Awakenings repeat within people and the code cases share one function. The protocol was posted before the new fits, attention measurements or scoring. Prior UAD analyses of the human source material were known. [All 1,000 linked records](../PHASE_INDEX.md#research-phase-index) · [Machine-readable phase manifest](../results/pov/phase_manifest.tsv) · [Frozen protocol](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/f44005a52291c1e7e8560f7601edef8a79e3d416)

## The equation describes what stays true

In Joe Lewis's spherical Dual Numerical Equivalency, one point carries two declared readings. Let $(X,Y,Z)$ be a unit vector with $Z<1$ and $(X,Y)=(1-Z)(a,b)$. Substitution gives the exact relation

$$
\boxed{ua+vb=k\quad\Longleftrightarrow\quad uX+vY+kZ=k.}
$$

For $(u,v)\ne(0,0)$ the right-hand plane cuts the sphere in a circle. Each point on the curve expresses the same relationship without choosing a destination. If ownership and touch rise equally, $b-a=k$ stays fixed. If $a$ is the probability of reporting experience and $b$ the probability of reporting specific content, $a-b$ is the probability assigned to experience without recalled content. These two uses share geometry; the units and interpretations come from the particular experiment. A sphere position alone cannot be read as a level of consciousness. [Derivation and domain boundaries](pov/phases_2450_2454.md#phase-2450) · [Original DNE chart](PHASE_1353_SPHERICAL_DNE.md)

## A felt body and a chosen spatial frame

In the rubber-hand data, synchronized versus asynchronous stroking raised agreement that touch was located at the artificial hand by **1.58 rating points** and ownership by **1.67 points**, on a −3 to +3 scale. Of 353 observers, 195 increased on both items and 19 changed in opposite directions. After mapping the rating steps evenly to [0,1], the median distance from the endpoint to the circle preserving the difference between the two readings was **5.63°**. For the circle preserving ownership alone it was **14.01°**. Angular magnitudes depend on that scale choice. [Original study and data](https://doi.org/10.1038/s41467-020-18591-6) · [Alternative interpretation of expectancy](https://doi.org/10.3389/fnhum.2022.834492)

We learned a change from two instruction groups and tested it on the third, rotating the held-out group. Prediction error was **1.791 rating points** for a common shift, **1.796** for separate touch and ownership shifts, **2.190** for a shift in touch alone, and **2.526** for unchanged ratings. The common and separate shifts were close. The visual-change control item also increased, by 0.94 points among 352 respondents. Expectation and response criteria remain possible contributors. All of these people were already awake. This experiment changed *whose hand the observer felt it was*; it cannot isolate what made anyone capable of feeling it. [Model results, instruction groups and session order](../results/pov/ownership_summary.tsv)

In the assistant task, “left” and “ahead” were computed relative to the specified observer. In scene 1 both observers stood at the same location. Facing east put the target to A's left and ahead. Facing west put it to B's right and behind. This assistant and a deterministic coordinate program answered both components correctly on **24/24** original queries. Giving the program A's frame for every query reduced its joint score to **13/24**. Giving it the correct observer but replacing every heading with north gave **4/24**. A table of the saved answers matched all familiar responses. On 24 unlisted queries the coordinate rule scored 24/24 and the lookup table abstained on all 24. The new queries were tested only on the programs. An explicit change of reference frame can explain the task performance without requiring a claim about felt selfhood. [Frozen session](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/24b101760bf6209abb72b8c0bf21101d9c63478d) · [World coordinates](../results/pov/scenes.tsv) · [Previously unlisted queries](../results/pov/new_scenes.tsv)

## Where experience and recall separate

The [Later coding audit](DREAM_CODING_14059_14158.md) distinguishes the 70 open reports without recalled content from the Oudiette/Lacaux category for no reported experience. The historical forecast scores below refer to the source codes.

| Awakening source | Negative category | Experience without detail | With content | Missing |
| --- | ---: | ---: | ---: | ---: |
| Zhang and Wamsley | 70 without recalled content | Unmeasured | 238 | 0 |
| Oudiette/Lacaux | 7 | 14 | 214 | 11 |

For each held-out person, we fitted a model to other people that predicted the source-coded report from stage and pre-awakening EEG power. We evaluated both $a=P(\text{affirmative report})$ and $b=P(\text{report with content})$. The Zhang training set has no separate positive-without-content observations, so its predictions lie on $a=b$ by construction. That line in the figure reflects class coverage in the dataset. It is no evidence that experience and recall are identical in Zhang participants. Eleven missing source reports in Oudiette/Lacaux have forecasts but contribute zero scoring weight. [Source classification](https://doi.org/10.1038/s41467-025-61945-1) · [Zhang archive](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux archive](https://doi.org/10.6084/m9.figshare.22210684.v1)

The simple model used stage and eye-channel power. The additive model also included slow and alpha power at posterior O1 and central C3. The joint model added two products of standardized powers. We scored errors in the original probabilities, averaging equally across the two readings and across people. Lower Brier error is better; a positive gain favors adding the products.

| Scored cohort and training source | Simple | Additive | Joint | Additive minus joint, 95% interval |
| --- | ---: | ---: | ---: | --- |
| Zhang, other people in Zhang | .17356 | .17617 | .17403 | +.00214 [−.00220, +.00677] |
| Oudiette/Lacaux, other people in Oudiette/Lacaux | .05586 | .05702 | .06009 | −.00307 [−.00578, −.00098] |
| Zhang, trained in Oudiette/Lacaux | .20606 | .20290 | .20654 | −.00364 [−.01961, +.00573] |
| Oudiette/Lacaux, trained in Zhang | .07069 | .08795 | .07565 | +.01231 [+.00334, +.02149] |

The simple model had the lowest within-cohort error in both studies. The cross-study comparison that favored the products still gave higher error than the simple baseline for that target. Restricting the cross-study comparison to N2 even reversed the direction of both product gains. The intervals describe variation over scored people with fitted predictions fixed. Stage distributions, report protocols, and the small negative class all limit transfer. The power product is a specific candidate interaction. It does not measure phase synchronization or establish a cause. [All scores, including spherical forecast errors](../results/pov/sleep_scores.tsv) · [N2 and all-stage intervals](../results/pov/sleep_intervals.tsv)

![Spherical positions of the two report forecasts and measured sensitivity to two earlier token values](../results/pov/report_and_attention.png)

The limits of inference can be stated without fitting an EEG model. Of 543 scored awakenings, 466 affirmed some experience. **If every affirmative report is accurate about the period before waking**, those data permit between **85.82% and 100%** experienced episodes in this particular scored sample. All negative reports could describe actual absences, or they could include forgotten experiences. Allow unrestricted false positives too and the bound expands to 0–100%. These logical bounds concern this sample and do not estimate population prevalence. [Identification proof](pov/phases_2450_2454.md#phase-2451)

## What we tested in OpenAI code

We ran the unmodified, hash-verified PyTorch body of the public gpt-oss attention function on CPU. We supplied controlled query, key and value tensors rather than loading trained weights. We varied which anchor was requested, the lags of two possible source values, the attention window, query strength, and whether the keys were distinguishable. Adding one unit separately to A and B gave two causal readings $(\Delta_A,\Delta_B)$ at the query output. These are sensitivities in the code. They do not denote human report probabilities. [Pinned OpenAI function](https://github.com/openai/gpt-oss/blob/277020131d524f06bed5f66b694a92ed7f6e5224/gpt_oss/torch/model.py#L153-L173) · [Executable interventions](../reproducibility/pov/analyze_code.py)

With distinct keys and both anchors visible, switching the query from A to B reversed the readings from **(0.590, 0.011)** to **(0.011, 0.590)**. With a two-position window and A three positions back, A's sensitivity was exactly zero even when A was requested. When the two keys were identical and both visible, their sensitivities were equal. Changing a future token had zero effect in all 64 cases. All measurements matched an independent masked-weight calculation to within $3.4\times10^{-16}$. The reference function implements selective access under explicit constraints. We measured this session's answers separately. The deployed code, weights and activations of the assistant in this conversation were unavailable. [All 64 interventions](../results/pov/attention.tsv) · [Current assistant comparison](../results/pov/spatial.tsv)

## What remains open about a subject in the first place?

The code experiments tell us what makes information available *relative to a selected frame*. The human ownership results show that reports about what belongs to the self are sensitive to coordinated signals. Neither experiment varies whether a subject exists. The awakenings approach that question more directly, but later reports confound absence with forgetting. An independent line of experimental evidence found different brain responses to perturbation under different anesthetics despite comparable behavioral unresponsiveness, with vivid experiences later reported under ketamine. This motivates testing capacity and immediate behavior separately. It still leaves open which properties of brain activity are indispensable for experience. [Sarasso et al., original study](https://pubmed.ncbi.nlm.nih.gov/26752078/)

A more discriminating hypothesis would name a specific interaction and say what it enables: for example, maintaining a self-relative representation after the stimulus ends. Compare conditions that selectively disrupt that interaction while preserving detection, memory opportunity and response options. Measure localization, ownership and immediate experience reports separately, with delayed recall as an additional outcome. In an accessible model, intervene on the corresponding proposed pathway while keeping the prompt fixed, and test unfamiliar reference frames. Preserved performance after a selective disruption would weaken a necessity claim for that function. A change in function would still need an independently justified link to subjective experience.

[Reproduction instructions and checks](../reproducibility/pov/README.md) · [Complete numerical results](../results/pov/) · [Phase index](../PHASE_INDEX.md)
