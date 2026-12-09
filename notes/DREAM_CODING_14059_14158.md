# What can an EEG forecast when a sleeper recalls nothing?

**Phases 14059–14158.** The Zhang/Wamsley study recorded 238 reports with recalled content and 70 without it. Its protocol left open whether the participants had experienced something on those 70 occasions and then forgotten it. In 40 of 50 model comparisons, allowing both answers reversed which forecast could score better. For the directly recorded outcome of recalled content, a simple model using sleep stage and eye activity had the lowest error in both primary comparisons.

These are 100 overlapping secondary analyses of 554 existing recordings from 91 participants in two DREAM cohorts. There were 543 scoreable reports from 90 participants. We fixed the comparison grid before calculating these results. The source records and several overall scores were already public. [Protocol commit](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/d9d92a0a05a84c2d30ce382979093b80bd29f378) · [700 questions and answers](../results/dream_coding/questions.tsv) · [Reproduce the analysis](../reproducibility/dream_coding/README.md)

## What each study measured

| Report category | Zhang/Wamsley | Oudiette/Lacaux |
|---|---:|---:|
| Recalled content | 238 | 214 |
| Experience without recalled content | Unmeasured as a distinct category | 14 |
| Coded absence of experience, separately from forgotten content | Unmeasured as a distinct category | 7 |
| No content, with the two possibilities unresolved | 70 | — |
| Missing report code | 0 | 11 |

In Zhang/Wamsley, two judges examined open descriptions for recalled mental content. The study did not separately elicit whether a participant felt they had dreamed despite forgetting the content. Its stored code 0 is valid for scoring absence of reported content. Oudiette/Lacaux used a three-way classification after a daytime probe. Both archives contain probes from wake as well as sleep. These distinctions apply to the coding procedure even when numerical labels in a shared database look alike. We verified the counts against both original version 1 archives. A later independent audit also identified this measurement difference. [Zhang/Wamsley archive](https://doi.org/10.6084/m9.figshare.22226692.v1) · [Oudiette/Lacaux archive](https://doi.org/10.6084/m9.figshare.22210684.v1) · [DREAM classification guidance, Table 2](https://doi.org/10.1038/s41467-025-61945-1) · [Zhao, supplementary material, Tables B4–B6](https://assets-eu.researchsquare.com/files/rs-11519432/v1/9bc35967811e084986cca6ae.pdf)

## Phases 14059–14108 · Can EEG predict recalled content across studies?

Each model trained on one study and forecast the other. The two EEG models use the same scalp spectral fractions. The ordinary model uses the fractions directly. The sphere model takes their square roots, placing each three-band composition on the unit sphere. Both include the baseline sleep-stage and eye-channel predictors. The primary comparison uses the mean and signed change across 50–30 and 30–10 seconds before the probe. A lower Brier score means a smaller average squared probability error. Each scored person has equal total weight.

| Target cohort | Reports / people | Ordinary | Sphere | Stage and eye only | Sphere minus ordinary, paired 95% interval |
|---|---:|---:|---:|---:|---:|
| Zhang/Wamsley | 308 / 28 | 0.21822 | 0.21427 | **0.19358** | −0.00394 [−0.00927, +0.00120] |
| Oudiette/Lacaux | 235 / 62 | 0.09262 | 0.09369 | **0.08141** | +0.00107 [−0.00183, +0.00429] |

The geometry ranking changed across cohorts. Both participant bootstrap intervals include zero. The baseline also beat both geometries under all five all-stage feature configurations in each cohort. These estimates reuse frozen forecasts, so their intervals describe variation across target participants conditional on the fitted models. Some stage-specific subsets are small. [50 recall comparisons](../results/dream_coding/content_scores.tsv)

## Phases 14109–14158 · Could the missing distinction change the winner?

We used any-report forecasts trained only on the three-category Oudiette/Lacaux cohort and tested the full range of answers allowed by the Zhang/Wamsley codes. Each of the 70 unresolved reports can receive 0 or 1 for a hypothetical experience question. Both competing models must receive the same label for each record. In each of 50 comparisons we calculated the best and worst possible paired score difference. Each endpoint is attainable under a specified assignment. Different comparisons can attain their extremes at different assignments.

- **40 comparisons** permitted a strict win for either model, including all ten all-stage comparisons.
- **3 comparisons** favored the sphere under every permitted assignment. **7** favored its comparator throughout.
- With all stages and signed change, the sphere-minus-ordinary difference ranged from **−0.00850 to +0.00325**. For signed change within wake alone the range was **−0.00321 to −0.00109**. The latter ranking holds for those 96 records under this uncertainty, with no claim of generalization to new participants.

These are bounds conditional on the released codes. Separate, prospectively asked questions could narrow them. This analysis made no individual inference from report transcripts. The reanalysis concerns the measurement of experience reports. The data contain no observation that establishes the presence or absence of subjective experience in an unresolved case. [50 paired bounds](../results/dream_coding/experience_bounds.tsv)

![Paired forecast errors for recalled content in each cohort, and model-ranking bounds for a hypothetical experience question across stages](../results/dream_coding/signed_comparisons.png)

## The two readings on the UAD sphere

Let the first direct DNE reading be the fraction with recalled content, and the second the fraction with an affirmative answer about any experience, among records with observed codes. We use episode weighting for these descriptive fractions. For Zhang/Wamsley, the first is 238/308. The second can range from 238/308 to 308/308 under the stated binary assignments. More precisely, its admissible values occur at increments of 1/308. This geometry represents the ambiguity explicitly.

Using one probability unit per chart unit, the project's stereographic map sends the two extreme pairs to points **10.93° apart**. With the Oudiette/Lacaux codes the pair is (214/235, 228/235). Both readings are measured there, giving one point. A point can still have sampling uncertainty. The angles depend on the chosen chart and scale. The two coordinates round-trip to the ordinary fractions. The first and second axes here exchange the order used in the earlier dream illustration. [Original UAD sphere equation](PHASE_1353_SPHERICAL_DNE.md) · [Both endpoint coordinates in ten cohort/subset combinations](../results/dream_coding/coding_and_dne.tsv)

The next measurement that could narrow the ambiguity is a paired probe at the same awakening. Record the open content description and separately record whether the participant retained an impression of experience. Preserve unclear or declined answers and counterbalance question order to test whether one prompt affects the other. This would measure whether two reports come apart, while allowing the validity of retrospective judgments to be studied in its own right.
