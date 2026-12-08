# Phase 7055 · Where does the parent material go?

A cluster can grow back to the same size after its material has dispersed. Joe Lewis proposed using the UAD sphere to follow what happens in between. We tested whether a path on the sphere reconstructs measured changes in a mineralizing cell and whether the same mathematics can identify the history of material whose true location we control in a simulation.

**Result.** The probability sphere tracked a labeled population through a simulated release and recapture. Allowing for differences in the strength and timing of release raised its accuracy from 61.70% to 95.84% on fresh simulated paths. A conventional likelihood calculation reached 97.73% with fewer false alarms. Giving either tracker only the beginning and end erased all distinctions between our five histories. A separate counterexample shows exactly how two histories of individual ions can remain indistinguishable even with a perfect record of the population at every tick.

[Original specification](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/5a6e81490981ed74d563bf1956b223d5bed3a025) · [Follow-up specification](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/58dace8818083f31400763a5facad141e5461b77) · [Reproduce the work](../reproducibility/material_tracking/README.md) · [Results and observations](../results/material_tracking/)

## A measured tracer in a living cell

Gal and colleagues exposed a calcifying marine alga, *Emiliania huxleyi*, to a pulse of strontium and followed changes in its chemical surroundings. The crystalline fractions printed beside the experimental spectra were 3% before the pulse, 13% at 0.5 hours, 7% at one hour, then 39%, 43%, 55% and 78% at the displayed chase times of 2, 4, 8 and 30 hours. These percentages come from the authors’ fits of X-ray spectra to reference materials. They report a population’s chemical environment. They do not mark a single ion’s route or establish a lineage from one cluster to another. [Original investigation, Figure 1E](https://doi.org/10.1002/advs.201700088) · [Transcribed fractions and calculated angles](../results/material_tracking/measured_path.tsv)

On the unit circle the state for a crystalline fraction p is (√(1−p), √p). Its angle from the amorphous endpoint is arcsin(√p). The baseline-to-final displacement was **52.05°**. At the end of the pulse the angle briefly moved backward by **5.79°**, preserving the observed dip. Given both neighbors, how accurately can one reconstruct a missing reading?

| Withheld chase time | Authors’ fitted fraction | Linear fraction | Sphere arc | Normalized sphere chord |
|---|---:|---:|---:|---:|
| 4 h | 43% | 44.33% | 44.29% | 44.28% |
| 8 h | 55% | 48.38% | 48.63% | 48.56% |
| Mean absolute error | | 3.97 points | 3.83 points | 3.86 points |

Using only the preceding reading gave 8.00 points of mean error. The arc's 0.15-point improvement on the linear rule is smaller than the one-percentage-point reporting resolution. Two overlapping interpolation tests on one published series cannot establish a biological performance advantage. [Reconstructions, including persistence](../results/material_tracking/measured_reconstruction.tsv)

## A path on the sphere

At each tick let c, s and f be the fractions of the parent material in the cluster core, its surface and the surrounding fluid. We retain the ordinary composition and the two UAD representations:

$$
c+s+f=1,\qquad
D(c,s)=\frac{(2c,2s,c^2+s^2-1)}{1+c^2+s^2},\qquad
H(c,s,f)=(\sqrt c,\sqrt s,\sqrt f).
$$

The ordered sequence of H states traces the redistribution. To compare an observed trajectory with a candidate, the probability-sphere tracker sums squared angular discrepancies over the observations received so far. Each discrepancy is the arccosine of the dot product between two unit vectors. The DNE tracker uses the same procedure on D. The ordinary controls minimize squared differences in proportions or maximize the multinomial likelihood of the observed counts. All methods see the same samples and know the sensor calibration.

Five candidate histories either retained the original distribution or released material at one of four onset times. Every history had the same amount of parent material and the same initial and final fractions. Only the intervening samples could distinguish them. A history was correct only if its type and onset matched. The second score measures the mean fraction of parent material that would need to be reassigned across compartments to correct the online estimate at each tick. [Candidate trajectories](../results/material_tracking/truth.tsv) · [All primary scores](../results/material_tracking/tracking.tsv)

![Simulated parent material moving across compartments and how sampling frequency affects history recovery](../results/material_tracking/tracking.png)

## What broke the tracker?

At 16 accurate compartment readings per tick, all four rules identified all **640/640** simulated histories when actual paths followed the specified templates. The probability sphere's mean online redistribution error was 0.107%, compared with 0.124% for likelihood. When the release was half as strong and reassembly took an extra tick, accuracy fell to **44.84% for original DNE, 63.98% for ordinary Euclidean distance, 64.53% for the probability sphere and 77.03% for likelihood**. The probability sphere trailed likelihood by 12.50 percentage points in this setting (paired, history-stratified simulation bootstrap interval: 10.00–15.00 points behind). The original requirement for a tracking advantage over likelihood was not met. [Paired results](../results/material_tracking/paired.tsv) · [Online error by tick](../results/material_tracking/online.tsv)

With every sixth tick the probability sphere recovered 83.91% of matched histories. First and final only gave every method exactly **20%**, chance among five equally probable histories. Perfect spatial measurements at those two times cannot reveal an event that left identical endpoints. With a badly specified template, skipping some frames can even raise accuracy by skipping the frames where the model is most wrong. Its online error still increases in the every-third-tick example. A sensor that reports random locations also gives chance performance. [Confusion by history and sampling condition](../results/material_tracking/confusion.tsv)

## What happened when the equation allowed a variable release?

In a follow-up specified after seeing the original results, each candidate onset could take eight combinations of release strength and duration. We then generated **5,120 fresh histories** using release strengths between the allowed values, with 16 observations per tick. Each of four changing histories and one persistent history had equal weight. The false-alarm column counts how often an undisturbed population was classified as having dispersed.

| Tracker | Fixed history templates | Variable history templates | False alarms with variable templates |
|---|---:|---:|---:|
| Ordinary Euclidean distance | 60.16% | 93.96% | 27.25% |
| Original DNE sphere | 52.75% | 88.95% | 46.39% |
| UAD probability sphere | 61.70% | 95.84% | 17.97% |
| Likelihood, best-fitting variant | 65.59% | 93.93% | 28.52% |
| Likelihood, average over variants | — | 97.73% | 7.52% |

The fixed rules had zero false alarms in these samples and missed many weaker events. Giving a tracker more ways to declare a change helped recovery but also gave it more ways to mistake noise for dispersal. The last row is an additional post-hoc conventional control using the same fresh draws. It averages the eight likelihoods with equal weight within each onset, then compares the five histories with equal prior probabilities. This accounts for the opportunity to find an unusually good fit by chance. Results depend on the specified family and priors. [All fresh test conditions](../results/material_tracking/adaptation.tsv)

## A limit even perfect measurements cannot cross

Consider six distinct parent ions, with two in each compartment. In one history every ion stays put. In another every ion switches compartment at the middle tick and then returns. The two histories have exactly the same regional counts at every measured time. Ordinary fractions, original DNE coordinates and square-root sphere coordinates are identical throughout. The same result holds if we add untagged background material with identical measurements in the two worlds. A group tag can locate parent material. An additional distinguishing tag or a spatially and temporally resolved trajectory is needed for an individual-ion claim. The simulated populations and algal measurements provide no observation of such a trajectory in a brain. [Explicit identities, counts and sphere coordinates](../results/material_tracking/identity_control.tsv)

| Question | Phase 7055 perspective |
|---|---|
| Who | Whose material is tracked: a labeled population, one identifiable ion, or an inferred signal? |
| What | What does each reading measure about location, chemical environment or identity? |
| Where | Where does parent material go between its disappearance from the core and its return? |
| Why | Why could a surviving core, a newly formed core and a missed intermediate event produce the same endpoint? |
| When | When must a sample be taken to catch the release or the surface recapture? |
| How | How often does each tracker find a genuine change and how often does it invent one? |
| If | If two material histories give the same entire measured path, what independent observation could separate them? |
