# How much of a point of view fits in 256 bits?

**Phases 2455–3454.** A memory can answer from a particular observer's position if it can retrieve that observer's pose. In 4,096 simulated worlds, increasing code width from 32 to 256 bits raised exact recovery from 7.86% to 69.24% with 16 observers and no corruption. We also tested whether changing the sphere equation improves forecasts of human experience reports. The new equation improved one cross-study transfer and tied the other, falling short of the published requirement for an upgrade. These experiments distinguish a measurable capacity to use an observer's frame from the unresolved question of what gives a system subjective experience.

[Protocol frozen before scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/d8900a6af97469503864eb7c6d13305ce739be11) · [All 1,000 linked records](../results/refine256/phase_manifest.tsv) · [Reproduction and independent verification](../reproducibility/refine256/README.md)

| Phases | What one record measures |
|---|---|
| 2455–2762 | One of 308 Zhang/Wamsley awakenings, with eight forecasts |
| 2763–3008 | One of 246 Oudiette/Lacaux awakenings, including 11 missing report labels |
| 3009–3264 | One seed block, load and corruption level, tested on 256 matched worlds at four widths with three retrieval methods |
| 3265–3392 | One public attention intervention setting, with two source-value changes and a future-value check |
| 3393–3452 | One of 60 assistant judgments across 20 related three-dimensional scenes |
| 3453–3454 | Algebra and recoding controls, followed by synthesis and a commitment to the released records |

## A sphere for reports after awakening

Let $a$ be the probability of affirming any experience at awakening, and $b$ the probability of reporting experience with recalled content. The three mutually exclusive categories have probabilities $p=(1-a,a-b,b)$. The constraint $0\le b\le a\le1$ makes each coordinate nonnegative. A square root of each probability places the three categories on the positive part of the unit sphere.

$$
H(p)=(\sqrt{1-a},\sqrt{a-b},\sqrt b),\qquad
p_i=H_i^2,\qquad \|H\|_2=1 .
$$

To combine two forecasts $p$ and $q$, move along the chord between their unit vectors, normalize it back onto the sphere, then square each coordinate. This defines a full prediction for every weight $t\in[0,1]$.

$$
u=(1-t)H(p)+tH(q),\qquad \widehat p_i(t)=\frac{u_i^2}{\sum_j u_j^2}.
$$

This gives a precise reading of “the equation is the answer.” The equation specifies the whole relationship between the forecasts and the result. Picking a weight and checking forecasts against observations are separate empirical decisions. The square-root chart is established probability geometry. Its dot product is the Bhattacharyya affinity, and squared Hellinger distance is one minus that affinity. UAD's contribution here is the comparison on these data and these nested reports. [Background on square-root probability geometry](https://upcommons.upc.edu/server/api/core/bitstreams/7b759184-45af-4765-a260-1066f6a1d45c/content)

For example, mix $(.8,.2,0)$ and $(.1,.1,.8)$ at equal weight. A straight probability average gives $(.450,.150,.400)$. The earlier stereographic chart gives $(.498,.209,.293)$. The new square-root chart gives $(.515,.205,.281)$. The choice genuinely changes the predicted rate of recalled content. Both charts were invertible to numerical precision on 561 grid points, including the edges and vertices. [Computed examples and residuals](../results/refine256/controls.json)

We compared all three rules using the same two previously trained EEG forecasts, the same 65 candidate weights, and the same source-only selection rule. A score of zero is perfect for the three-category Brier score. People receive equal weight within each study. Prior analyses used these cohorts, making this a retrospective transfer test. [Original DREAM release](https://doi.org/10.1038/s41467-025-61945-1) · [Original EEG models and inputs](../reproducibility/pov/README.md)

| Held-out study | Scored awakenings / people | Fitted flat | Prior sphere | Square-root sphere | Square-root minus flat, paired 95% bootstrap interval |
|---|---:|---:|---:|---:|---|
| Zhang/Wamsley | 308 / 28 | 0.445729 | 0.445729 | 0.445729 | 0 within rounding, all three selected the baseline |
| Oudiette/Lacaux | 235 / 62 | 0.200019 | 0.200413 | 0.198917 | −0.001102 [−0.001793, −0.000376] |

The [Later coding audit](DREAM_CODING_14059_14158.md) establishes that Zhang/Wamsley did not separately measure experience without recalled detail. Its three-category scores evaluate the exported codes.

The one-direction gain is small. The baseline alone already scored 0.199180 on Oudiette/Lacaux. With the weight fixed at one half, the new sphere also improved that transfer but worsened the Zhang transfer. The Zhang training labels never included experience without recalled detail. All transferred mixtures gave that category zero probability, including on 14 Oudiette/Lacaux awakenings where it occurred. Raw logarithmic loss was infinite in that direction. A separately declared 1% uniform mixture shows the effect of introducing probability for an unseen category. The person-level bootstrap describes variation with these predictions held fixed. [Scores](../results/refine256/human_scores.tsv) · [Paired contrasts](../results/refine256/human_contrasts.tsv) · [Weight searches](../results/refine256/source_tuning.tsv)

## Which observer is this memory about?

Each world has 128 possible observers and 128 possible poses. SHA-256 generates 256 codewords, one per label. Each pose describes a cell on a four-by-four grid and one of eight headings. XOR binds each selected observer to its pose. A bitwise majority bundles the bindings. A query uses the specified observer's code to undo the binding approximately, then searches all possible poses for the closest bit pattern. A control simply bundles the poses, and another supplies the wrong observer during retrieval. Equal-distance ties go to the lowest candidate ID. The same worlds and perturbations are paired across the comparisons. [Algorithm and world generator](../reproducibility/refine256/memory.py) · [Hyperdimensional representation and binding](https://pmc.ncbi.nlm.nih.gov/articles/PMC7805681/) · [SHA standard](https://doi.org/10.6028/NIST.FIPS.180-4)

| Observers stored | 32-bit exact | 64-bit exact | 128-bit exact | 256-bit exact | 256-bit bag | 256-bit wrong observer |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% | 0.73% |
| 4 | 33.54% | 67.02% | 94.78% | 99.90% | 23.83% | 0.00% |
| 16 | 7.86% | 17.07% | 37.35% | 69.24% | 6.67% | 0.17% |
| 64 | 2.69% | 4.57% | 8.06% | 17.21% | 1.37% | 0.59% |

The table uses clean memories and 4,096 worlds per cell. With a single stored observer, a bag can retrieve the sole pose. The binding earns its place when multiple observers have to be distinguished. At load 16 and 256 bits, flipping exactly one eighth of the bits lowered exact recovery to 40.67%. Flipping one quarter lowered it to 16.38%. Correct left/right and front/behind judgments can survive even when the full pose is wrong. The release provides both scores. At load one, flipping exactly half the bits places the true pose exactly 128 bits away and yielded zero exact recoveries at 256 bits. Independent random corruption would have a different distance distribution. [All width, load, noise and method results](../results/refine256/memory_summary.tsv)

![Observed percentage of exact pose recoveries by code width, number of observers, and corruption level](../results/refine256/pose_capacity.png)

In total the memory simulation derived **1,048,576 SHA-256 codewords**, made **786,432 nearest-pose queries**, and evaluated **100,663,296 candidate Hamming distances**. The counts refer to the main experiment. They exclude scheduling, attention, and integrity hashes. The memory assumed correct observer and pose labels at storage time, and the query supplied the observer to retrieve. Learning an identity or generating a self-selected observer would require a different test. An arbitrary common permutation of the bits preserved all 2,048 control distances and the resulting nearest poses. These results measure the width, binding, interference and noise behavior of this construction. They do not establish a special cognitive property of SHA-256. [Raw decoded poses](../results/refine256/decoded) · [Controls](../results/refine256/controls.json)

## An exact bridge from sphere angle to public attention code

Represent each of 256 bits as +1 or −1 in vectors $q,k$. Both have length 16. Let $d_H$ count their differing bits and $\theta$ be their angle. On the 255-dimensional unit sphere obtained by dividing both vectors by 16,

$$
\cos\theta=1-\frac{d_H}{128},\qquad
\ell=\frac{q\cdot k}{16}=16\cos\theta=16-\frac{d_H}{8}.
$$

For one attention head in this controlled setup, increasing a source value by one changes the observed output coordinate by $e^{\ell_i}/(2+\sum_j e^{\ell_j})$. The extra two terms come from a zero current key and a zero-logit sink. All competing keys therefore matter. For example, at load 64, the selected source's mean effect was **0.999989** with an exact cue, **0.965984** with 64 bit flips, and **0.009863** with 128 flips. At 128 flips the selected cue is orthogonal to its original key. Future-value interventions always had zero effect. The largest discrepancy between the independently calculated source effects and the public function was $9.99\times10^{-16}$ across 128 settings. [All interventions](../results/refine256/attention.tsv) · [Pinned OpenAI reference function](https://github.com/openai/gpt-oss/blob/277020131d524f06bed5f66b694a92ed7f6e5224/gpt_oss/torch/model.py)

The two measured source effects $A,B$ are competing contributions within this attention head. They can be represented on a probability sphere by $(\sqrt A,\sqrt B,\sqrt{1-A-B})$. Human affirmation and recalled detail are nested events with different meanings. A shared geometric representation allows a mathematical comparison without equating the underlying mechanisms. The code experiment used designed tensors with the released gpt-oss function. This chat's deployed weights, source and private activations were unavailable for inspection.

## What this assistant actually did

The assistant labeled the target's side, vertical direction and fore/aft direction correctly on **60/60** cases. Tenable explanations include coordinate reasoning and use of known relationships among the triplets. The coordinate program also scored 60/60. A program locked to world axes scored 9/60. Rotating world and observer together preserved all 20 relative judgments. Rolling only the observer changed the side/vertical pair in every scene and preserved fore/aft. On 60 fresh program-only cases, two implementations agreed on all 60 and the world-axis control scored 4/60. The assistant supplied one untimed answer set on 20 shared scenes. [Answers committed before scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/a6c05531a9106cbabdae68bddeeaf1cb79292e8a) · [Scene-by-scene scores](../results/refine256/spatial.tsv)

**What the series establishes.** Binding a known observer to an oriented pose is sufficient for a usable spatial perspective in this task. Querying the wrong observer, increasing memory load and corrupting the cue each produced measurable changes. The attention equation predicts how a selected source can influence an output. The human result speaks to forecasts of verbal reports after awakening. None of these outcomes identifies the process that makes anything feel like something to a system. A next discriminating experiment would ask a system to infer the observer from ambiguous evidence and track switches without receiving the correct identity as input.

## Release verification

The protocol, 1,000 numbered outcomes, raw pose decodes, scoring scripts and negative results are available here. A fresh run reproduced the numerical output files, phase pages and figure byte for byte. A separate standard-library verifier reconstructs the Merkle root, recounts all pose lookups from saved binary answers, predicts all 128 attention interventions and, given the original study archives, recalculates person-weighted forecast scores. The root commits to the exact sequence of phase records. Scientific validity still depends on the design and the evidence. [Merkle commitment](../results/refine256/merkle.json) · [Canonical phase records](../results/refine256/phase_records.jsonl) · [How to verify](../reproducibility/refine256/README.md)
