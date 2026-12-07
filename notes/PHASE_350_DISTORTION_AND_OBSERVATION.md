# Phase 350 — How much of a glimpse can our equations lose?

Joe Lewis used a briefly visible string of symbols as an example of observation. Someone might notice the marks while being unable to tell what they read. This phase takes “dimensional distortion” in two measurable senses. Viewing geometry changes the image that reaches the observer. Reducing a detailed report to one binary answer changes what an analyst can recover.

## Calibrating the image

For a front-facing, centered mark of width $w$ at viewing distance $d$, its angular width in radians is

$$
\theta=2\arctan\!\left(\frac{w}{2d}\right).
$$

The two lengths must be in the same units. A hypothetical 10 mm mark spans 1.146° at 500 mm and 0.573° at 1,000 mm. Converting both lengths to centimeters reproduces those angles. Moving the mark changes the angle. For comparisons across displays or distances, match visual angle or include it as a measured predictor. For a target viewed face-on this equation handles distance and size. Tilt, eccentric position and optical blur require their own geometry or calibration.

Kiefer, Frühauf and Kammer presented masked words at a reported height of 0.38° and a viewing distance of 1.5 m. Their data allow the reporting calculation below. With one nominal viewing distance, they cannot estimate how changing distance affects perception. [Study, apparatus and stimuli](https://doi.org/10.1371/journal.pone.0292438)

## How much information does a binary answer discard?

Twenty participants judged either which interval contained a word or which interval contained an uppercase word. They also rated their impression on a four-point scale. Let $S$ be that subjective rating. A rating of 1 meant no impression, 2 meant a glimpse without identifiable detail, and 3 and 4 indicated progressively clearer impressions. The distinction concerns the person's report. The experiment also scored interval choices. Recognizing the identity of a particular word would require a different task. [Methods and original data](https://osf.io/bgezw/)

Using the project's [dual numerical equivalency](PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md), keep two yes-or-no readings for the same trial:

$$
[D\mid I]=[\mathbf{1}(S\geq 2)\mid\mathbf{1}(S\geq 3)].
$$

Here $D$ means at least a reported glimpse and $I$ means at least some subjectively identifiable detail. A glimpse alone gives $[1\mid0]$. If only $I$ is retained, both a glimpse and no impression produce zero. If only $D$ is retained, a glimpse and a clear impression both produce one. Even the pair merges ratings 3 and 4, so the original rating should be kept. The mean difference between the coordinates equals the fraction of glimpse-only reports by definition.

| Task | Rated trials | Glimpse only | At least a glimpse | At least some identifiable detail | Gap |
|---|---:|---:|---:|---:|---:|
| Word present in which interval? | 3,040 | 895 | 69.0% | 39.6% | 29.4 points |
| Uppercase word in which interval? | 3,039 | 783 | 86.0% | 60.2% | 25.8 points |
| Both tasks | 6,079 | 1,678 | 77.5% | 49.9% | 27.6 points |

Counts are pooled. Percentages give each observer equal weight. The same scored, rated trials contributed to both columns within each row. All 20 participants used the glimpse category in each task. The target-to-mask interval was adapted to performance, so these percentages describe the sampled trials. Between-task differences combine changes in stimuli, instructions and sampling. The 27.6-point gap arises from changing the reporting rule applied to the same observations.

## What the equations leave open

Joe Lewis’s position is that mathematics cannot explain what consciousness is. In the flash example, the equations describe how often people reported a glimpse. Why there was something it felt like to see the flash is a separate question.

Lewis proposes that neurology and research on the brain’s networks can explain consciousness by identifying the biological processes that give rise to experience. One testable part concerns what someone sees. When Schalk and colleagues stimulated color-responsive sites in one awake patient, he reported added colors while the object he viewed stayed the same. This implicates those sites in the color he experienced. How neural activity makes experience possible at all remains a further question. [Human stimulation study](https://doi.org/10.1073/pnas.1713447114) · [Phase 146 analysis](PHASE_146_CAUSAL_COLOR.md)

The calculation establishes one specific limit. Once a binary score merges “no impression” and “glimpse,” that score alone cannot recover which one the observer reported. This experiment leaves the broader philosophical claim untested.

For future flash comparisons, record the geometry and original response categories, then show how the conclusion changes under each plausible way of scoring a glimpse. To test the proposed link to energy timing, the same trials would also need temporally aligned electrical and metabolic measurements at a resolution appropriate for the comparison. This dataset supplies behavioral reports.

## Reproduce

Download the [trial logs](https://osf.io/download/3uxhz/) and [retained-participant table](https://osf.io/download/n68vu/) into the same directory, keeping the published filenames. From the repository root with Python 3.11+, NumPy and pandas installed, run:

```sh
python reproducibility/phase350_distortion_and_observation.py /path/to/data
```

The script verifies the input hashes, checks the identity relating the two thresholds and tests invariance under a change of length units. [Calculation](../reproducibility/phase350_distortion_and_observation.py) · [Aggregate results](../results/phase350_distortion_and_observation.json)
