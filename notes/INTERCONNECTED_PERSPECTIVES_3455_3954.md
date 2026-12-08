# Can two perspectives be interconnected?

**Phases 3455–3954 · 500 records.** Two people facing the same event can agree. Two people making a decision together can also adapt how they express confidence. Both are measurable meanings of “shared.” The harder proposal is that there might be a single subject who experiences both perspectives. Our human and computational experiments cannot determine how many subjects of experience there are.

**Comparing ordinary and spherical math changed our choice of forecasting rule.** On 5,760 subsequent human confidence ratings, ordinary averaging gave slightly better average forecasts in both tasks. The probability-sphere angle still exposed a difference in how one pair used the confidence scale. For the 256-bit simulations, direct bit counts and sphere angles made identical connection classifications. Changing the mathematics can change a prediction; changing coordinates alone cannot reveal who communicated.

[All 500 phase records](../results/interconnection/phase_manifest.tsv) · [Protocol frozen before aggregate scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/28c2839b035b365068685ba712541dfb056a2fd5) · [Comparison amendment frozen before the new scores](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/31e277b98a5e5b3f4b9ee55cbf17d02da4c0d7ae) · [Code and verification](../reproducibility/interconnection/README.md)

| Phases | Measurements |
|---|---|
| 3455–3550 | 96 forty-trial blocks from 24 dyad sessions. Each has a matching isolated baseline. Blocks 2–4 also serve as forward prediction tests. |
| 3551–3934 | 384 simulation settings crossing common input, directed wiring, channel width and seed block |
| 3935–3950 | 16 pairs of observationally identical causal models with exact probabilities |
| 3951–3954 | Equations, detector errors, human comparisons and the claim about shared experience |

## What the people actually shared

Bang and colleagues studied 24 people choosing which of two displays contained a higher-contrast visual target. Each participant chose privately and rated confidence from 1 to 6. In the *social* task, after both responded, a computer selected the higher-confidence answer as the team decision, breaking ties randomly. In the *observe* task, partners saw each other's answers after responding, with no team decision. Each person performed both tasks with different partners after an isolated task. We reanalyzed the authors' anonymized experiment 6 records. [Original study](https://doi.org/10.1038/s41562-017-0117) · [Pinned source data](https://github.com/danbang/article-confidence-matching/tree/1a4ce162affcdc3f9842aa90a88dfad5f88baaaf)

Let $p$ and $q$ be the frequencies with which two partners use the six confidence ratings. We calculated standard total variation, ordinary Euclidean distance and the angle between square-root probability vectors. The spherical representation is a use of established probability geometry. In the previous series it represented three report categories. Here the six coordinates represent six rating categories and lie on the positive part of the five-dimensional unit sphere.

$$
D_{TV}(p,q)=\tfrac12\sum_i|p_i-q_i|,\qquad
D_E(p,q)=\sqrt{\sum_i(p_i-q_i)^2},\qquad
\theta(p,q)=\arccos\!\left(\sum_i\sqrt{p_iq_i}\right).
$$

| Full-session measure, mean over 12 pairs in each task | Social, isolated → joint decision | Observe, isolated → partner visible |
|---|---:|---:|
| Absolute mean-confidence gap, scale points | 1.151 → 0.319 | 0.666 → 0.499 |
| Total variation, probability units | 0.383 → 0.192 | 0.291 → 0.238 |
| Euclidean distance, probability-vector units | 0.405 → 0.200 | 0.301 → 0.254 |
| Square-root sphere angle | 31.05° → 15.59° | 23.90° → 17.48° |
| Pairs whose sphere angle decreased | 10 of 12 | 7 of 12 |

All measures showed greater average convergence for the joint-decision task relative to its own baseline. The baseline values differ because the same isolated responses are arranged into different partner pairings. **One social pair illustrates where the math matters.** Pair 1's total variation fell by 0.05625 while its sphere angle increased by 3.09°. The square-root mapping gives a given absolute change more weight near zero probability. Total variation and angle agreed on the direction for the other 23 pair sessions. Euclidean distance and angle differed on the direction for two sessions. Neither distance by itself identifies the right forecast or explains why people adapted. [Pair-level results](../results/interconnection/human_pairs.tsv)

The observers privately chose the same answer on **67.40%** of social trials and **66.30%** of observe trials. Independently re-pairing their choices within the same target interval and contrast gives expected agreement of **66.56%** and **65.30%**. This describes agreement after accounting for those two features. Other features of a trial, earlier feedback and shared history can still matter. The automatic team's social accuracy was **76.72%**, compared with **73.23%** averaged over individual private answers. This is evidence about visible decisions, confidence reports and the decision rule. [96 human blocks](../results/interconnection/human_blocks.tsv)

![Changes in the confidence angle of every dyad and three controlled examples of agreement and directed influence](../results/interconnection/shared_input_and_influence.png)

## Which equation predicted the next ratings?

For each pair and task we used only the confidence histograms from completed blocks to forecast the two partners' ratings in the next 40 trials. Both models used the exact same earlier responses, two equal weights and the same six-category Brier score. The ordinary rule averages the category probabilities. The sphere rule averages square roots, returns the result to the unit sphere and squares each coordinate. We scored the distributions on the 80 individual ratings that followed each cutoff. A score of zero is perfect.

$$
\widehat p_i^{\rm flat}=\frac{p_i+q_i}{2},
\qquad
\widehat p_i^{\rm sphere}=
\frac{(\sqrt{p_i}+\sqrt{q_i})^2}{\sum_j(\sqrt{p_j}+\sqrt{q_j})^2}.
$$

| Task | Forecast blocks | Ordinary Brier | Sphere Brier | Sphere minus ordinary | Blocks won by ordinary / sphere |
|---|---:|---:|---:|---:|---:|
| Joint decision | 36 | 0.776956 | 0.777533 | +0.000577 | 22 / 14 |
| Observe | 36 | 0.777606 | 0.779568 | +0.001962 | 23 / 13 |

Under the stated criterion, **use arithmetic pooling for this forecast**. The margins were small and the sphere won 27 individual blocks. The models forecast which confidence rating people would use. They were never asked to forecast whether anyone was conscious. The 72 tests share participants and sometimes training history. This comparison used later blocks from the same study, and the descriptive outcomes were known before the comparison amendment. Independent cohorts would be needed before generalizing the ranking. [All forecasts, six probabilities and scores](../results/interconnection/forward_forecasts.tsv)

## Perfect agreement with and without communication

Each synthetic observer starts with a private 256-bit word. A selected fraction of both inputs can be replaced with the same public word. An enabled connection copies selected source bits to the other observer's output. We generated 2,048 worlds and evaluated the same worlds across wiring, width and common-input settings, giving **25,165,824 observed bit pairs**. To measure A's influence on B, we then flipped A's input while holding B, the shared drive and all wiring fixed. The reverse test flipped B instead.

| Full-width example, 2,048 worlds each | Output bits agree | B changes when A flips | A changes when B flips |
|---|---:|---:|---:|
| Same input, no connection | 100.00% | 0% | 0% |
| Independent inputs, A sends to B | 100.00% | 100% | 0% |
| Independent inputs, both send simultaneously | 50.05% | 100% | 100% |

In the last row the two systems exchange their original words. Independent words agree in about half their positions even after swapping. Perfect communication can therefore coexist with modest agreement, and perfect agreement can occur without communication.

On a 256-bit word, let $f$ be the fraction of bits changed at the destination under a source intervention. With each bit encoded as +1 or −1 and the vector normalized, the sphere angle $\phi$ before and after the intervention obeys

$$
\cos\phi=1-2f,\qquad f=\frac{1-\cos\phi}{2}.
$$

The same identity applied to two unperturbed outputs gives observed agreement $g=(1+\cos\phi_{AB})/2$. Our ordinary 75% agreement threshold is exactly a 60° separation threshold. These two ways of assessing agreement gave identical classifications in all 384 cells. The largest numerical error in recovering a directed change fraction from its angle was $5.56\times10^{-17}$ or less. A separate distribution-level sphere over the four possible bit pairs measures departure from independent marginals. Dependence can also come from common input.

| Rule for detecting any effective connection, 384 settings | True positives | False positives | Missed connections | True negatives |
|---|---:|---:|---:|---:|
| At least 75% unperturbed agreement, or equivalently at most 60° | 156 | 84 | 60 | 84 |
| Positive cross-intervention response, in changed bits or in angle | 216 | 0 | 0 | 168 |

The perfect intervention result follows from access to both inputs and an ideal, noiseless copy operation. Human experimenters do not have that access to another person's private state. The trial cells reuse the same worlds and some zero-width or absent wires produce equivalent conditions. These counts describe the balanced design used here. [Every wiring result](../results/interconnection/wiring.tsv)

## What even perfect observations leave open

Let $U$ be a fair bit and $E$ be an independent error that flips a bit with probability $e$. Compare two mechanisms.

| Mechanism | A | B | Change in probability B is 1 when A is set to 1 versus 0 |
|---|---|---|---:|
| Common cause | $U$ | $U\oplus E$ | $0$ |
| Direct channel | $U$ | $A\oplus E$ | $1-2e$ |

Both mechanisms produce the exact joint distribution $((1-e)/2,e/2,e/2,(1-e)/2)$. Ordinary probability and square-root geometry give identical observations for these mechanisms at all 16 tested error levels. At $e=1/4$, externally setting A changes B's probability by 0 in the first model and by 1/2 in the second. The intervention separates two mechanisms the observational equation cannot separate. [Exact probability tables, phases 3935–3950](../results/interconnection/phase_records.jsonl)

**What this means for interconnected consciousness.** A shared movie can synchronize some brain activity across different viewers. Here, two people using each other's reported confidence also became more similar in how they used the scale on average. These are concrete forms of interconnection. Whether two people can literally be *one experiencer* is a stronger question. Neither the confidence data nor the simulations measure that. A further human experiment could introduce a private cue to one partner and test what information reaches the other, controlling for common stimuli. That could establish content transfer while leaving the unity-of-experience question open. [Hasson et al. on common stimuli](https://doi.org/10.1126/science.1089506) · [Review of inter-brain synchronization and consciousness](https://doi.org/10.1093/nc/niaa010)
