# Phases 1354–1453 · What stays the same on the DNE sphere?

Someone catches a glimpse of a word. A later spoken clue helps them name it, while their memory of whether it was uppercase barely changes. If both readings occupy one point on a sphere, what relation can express that selective change?

**Holding the second reading at a value $k$ traces a circle given by $Y+kZ=k$.** Each value has its own circle. In two masked-word experiments, the median distance to a circle preserving the second reading was smaller than the median distance to a circle preserving spherical $Y$. The same ordering reversed in two bar-memory experiments. A different hypothesis proposed one shared rotation to explain how everyone responded to a cue. Letting that rotation choose its axis still gave larger held-out prediction errors than a conventional flat rigid transformation in all four transfers. [All 100 numbered reports](sphere_relations/) · [Protocol recorded before the new fits](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/9c19e8944c2065e2d254722c19d08069422ff4e3)

## The equation is the answer

Joe Lewis's premise lets us write down a relation without requiring an input, an output or a final state. In the [Phase 1353 chart](PHASE_1353_SPHERICAL_DNE.md), the sphere satisfies $X^2+Y^2+Z^2=1$, the measured readings satisfy $(X,Y)=(1-Z)(a,b)$ in normalized units, and $Z<1$. Holding the original second reading constant gives

$$
\boxed{Y+kZ=k,\qquad X^2+Y^2+Z^2=1,\qquad Z<1.}
$$

The plane in this equation cuts the sphere in a circle. Travel in either direction along the curve and the first reading can change while the second stays exactly $k$. The complete circles share the north pole, which corresponds to no finite DNE pair. This geometry explains how a simple flat change can trace a curved path on the sphere. A shared rigid rotation, which has to preserve all angles between observers' points, is a stronger claim. [Derivation, transported shift and positive controls](sphere_relations/PHASE_1452.md) · [Stereographic projection](https://people.math.wisc.edu/~jwrobbin/Do_Carmo/stereo.pdf)

![Three constant-reading circles, followed by the errors of spherical and planar rigid fits transferred between four experiments](../results/sphere_relations/circles_and_transfer.png)

## What transferred to another experiment?

We used **98 observer records and 31,852 original trials** from four previously published experiments. The two word experiments compared unrelated and related spoken clues. The readings were exact word identification and accuracy for position or letter case. The two bar experiments compared a neutral cue with a switch between the feature first prioritized and the feature eventually tested. Their readings measured how often the reported color or tilt was closest to the correct bar. Each observer supplies two condition means from distinct trials. The study teams collected the human data. These 100 UAD phases consist of 98 new observer analyses, one mathematical control and one measurement-noise analysis. [Word study](https://doi.org/10.1038/s44271-026-00478-9) · [Bar study](https://doi.org/10.3389/fpsyg.2024.1433405) · [Earlier UAD analyses of the source data](AFTER_DISPLAY_1253_1352.md)

For each transfer we estimated the rules in the other experiment from the same family. A test observer contributed their baseline readings to the prediction, and their cued readings were used only for scoring. The sphere could rotate around any axis. The flat model could rotate and translate the two direct readings. Both models had three parameters, fit by minimizing prediction errors in the original rate units. The table shows root mean squared error in percentage points, averaged equally over people and readings before taking the square root. Lower is better.

| Held-out experiment | Records | Unchanged | Flat rigid | Sphere rotation | Sphere minus flat, with 95% interval | Best of six tested rules |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| Word position | 18 | 17.17 | 7.92 | 8.31 | +0.38 [−0.12, +0.79] | Scaled baseline difference, 7.68 |
| Word letter case | 18 | 14.79 | 7.34 | 8.07 | +0.73 [+0.18, +1.29] | Scaled baseline difference, 6.01 |
| Bars, experiment 2 | 31 | 8.93 | 8.14 | 8.56 | +0.42 [+0.12, +0.72] | Translation, 8.11 |
| Bars, experiment 3 | 31 | 10.59 | 10.48 | 10.86 | +0.38 [+0.09, +0.62] | Scaled baseline difference, 9.31 |

Intervals resample target observers in pairs of model errors and condition on the source fit. The word experiments change the second question from position to case. Each pair of studies is reused in both transfer directions. The scaled-baseline rule predicts the source outcome mean plus a fitted multiple of the difference between the person's baseline and the source baseline mean. This accounts for how far an individual started from the group average. At spherical chart scales of 0.5 and 2 the spherical errors changed, with the largest tested scale bringing them closer to the flat comparator. The flat rigid model retained the lower error in each cohort at all three tested scales. [Scores for all models and scales](../results/sphere_relations/scores.tsv) · [Paired intervals](../results/sphere_relations/paired.tsv)

One observer illustrates the difference. A related clue raised exact word identification from 36.89% to 56.71%, while letter-case accuracy fell from 80.73% to 76.34%. The transferred sphere predicted 59.56% word accuracy and 87.00% case accuracy. It captured much of the change in word identification while predicting the wrong direction for the second reading. The flat rigid fit also missed the direction of the case change for this person. [Phase 1372](sphere_relations/PHASE_1372.md)

## What could we learn without predicting an endpoint?

A common rotation preserves the angular separation of any two observers. We divided the original trials into halves 256 times per cohort and asked how much these pairwise angles changed between cues compared with how much they varied within the same cue. All comparisons use the unit-scale sphere. Separately, after examining the primary fits, we measured each person's distance from each of two candidate circles.

| Experiment | Angle change across cues, half samples | Variation within cue, half samples | Median distance to constant-reading circle | Median distance to constant-$Y$ circle |
| --- | ---: | ---: | ---: | ---: |
| Word position | 6.57° | 4.35° | 1.70° | 6.20° |
| Word letter case | 5.38° | 4.40° | 2.25° | 7.37° |
| Bars, experiment 2 | 6.20° | 5.46° | 4.39° | 3.36° |
| Bars, experiment 3 | 8.85° | 7.78° | 5.47° | 5.22° |

In the first two columns, average changes across cues exceeded within-cue variation by 0.74° to 2.22°. Much of the observed distortion also occurred when comparing different trials under the same cue. Repeated splits share data and paired angles share observers. This is a measure of noise, with no formal significance test. The last two columns measure a different quantity, the shortest distance from the observed cued point to a circle through that observer's baseline. That exploratory comparison uses full-data rates. [Noise audit](sphere_relations/PHASE_1453.md) · [All circle distances](../results/sphere_relations/observers.tsv)

The computational controls recovered a known rigid rotation and a known planar motion on held-out synthetic points to numerical precision. The contrast in human performance therefore has a specific interpretation. The equation exactly preserves the two readings, and the data can distinguish proposed constraints on them. The word tasks favored a relation that lets word identification change largely independently of the visual detail. The bar tasks provide a counterexample to extending that description to every cue and feature pair. None of these trials measured a person's neural trajectory or established a criterion for the presence of consciousness.

[Reproduction instructions](../reproducibility/sphere_relations/README.md) · [Fitted transformations](../results/sphere_relations/parameters.json) · [All scored predictions](../results/sphere_relations/forecasts.tsv) · [Phase index](../PHASE_INDEX.md)
