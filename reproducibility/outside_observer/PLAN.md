# Matched measurement tests for the outside observer

19 December 2026 · Computational protocol for 101 primary questions, project identifiers 2,609,739,519 through 2,609,739,619.

## Status before scoring

The original physical calculations, archive reanalyses, mathematical examples, follow-up questions and their four checks have already informed this design. They are exploratory. This plan freezes a **new synthetic measurement comparison** before scoring it. No experimental participant or unexamined biological record is being recruited. The plan commits to reporting all outcomes, including exact ties, sign reversals, failures under dependence, and models indistinguishable even without error.

Use the [registry](registry.json) for the parent questions, ordered hypotheses A and B, observable pairs, original units, resolutions, limitations and changes that could alter the answer. A and B designate diagnostic accounts for one specified comparison. They need not span every physical explanation. Study-specific constants are illustrative unless the corresponding record identifies the archive source. Paired readings are two numbers, not necessarily two independent instruments. An archival rate used as a prediction is an anchor for a synthetic model. Its simulated perturbation is never a new observation of a person.

## Questions and branches

The main question opens five lines of inquiry once its answer distinguishes a functional requirement from a claim about experience. Local indices 1–20 address energy, 21–40 contact histories, 41–60 sensory and report effects, 61–80 human records and 81–100 finite devices. Each follow-up takes the main question as its parent and tests a distinct limit on that answer. In each record include Who, What, Where, Why, When, How, If and Can with their prerequisites, four checks with evidence status and the next test or stopping reason. An empirical claim outside the evidence stays open. Use the named evidence sources and retain model units.

## Case ledger and assumptions

One case has a local question index n from 0 through 100 and an offset from 0 through 99,999. The case number for retrieval is 100000n + offset, starting at zero and ending at 10,099,999. It is not another phase number. Decode the offset in mixed-radix order (2,5,20,20,25), last digit fastest, to obtain the rival (A then B), severity index, u, v, j. Severity L takes values 1, 2, 4, 8, 16, in order. This finite design gives exactly 50,000 cases per rival, 20,000 per severity and 100,000 per primary question.

The cases form a Cartesian grid with equal weights. They are separately addressable synthetic cases. They share underlying predictions and noise settings, so they cannot be counted as independent samples from a population. No random seed, model training or selection on the diagnostic scores is used. All controls reuse the same indices.

## Observations and readouts

For the two raw pairs a and b in each question, subtract their midpoint and divide each axis by half its declared resolution. The two centers are now −d and +d with d = (b−a)/scale. Round d once to the nearest thousandth, halves to even, from the stored decimal values. Retain the pre-rounding values and report any merged hypotheses. The two signed error components in these normalized units are

    ex = 0.025 L (2u − 19) + 0.040 (j − 12)
    ey = 0.025 L (2v − 19) + 0.040 (j − 12).

Thus both axes share an offset, while the local error indices u and v vary separately. These are errors on a continuous readout of a level, even for a discrete or bounded source. There is no clipping. A noisy instrument can display out-of-range values. Severity and resolution are design choices, not measured noise or a recommended sensor specification.

The sign s is −1 for A and +1 for B. The paired inputs are

| Condition | X | Y | Purpose |
|---|---|---|---|
| clean | s dx | s dy | Ideal distinguishability |
| ordinary | s dx + ex | s dy + ey | Primary two-reading test |
| shared | s dx + ex | s dy + ex | Identical errors on both channels |
| first | s dx + ex | 0 | One-reading reference, mask the second center too |
| drop | s dx + ex | 0 if v < 4, else s dy + ey | Selective second-reading loss at the bottom 20% of its local error grid. Mask the second center on those rows. |
| null | ex | ey | Indistinguishable rivals, judge with the original centers |

## Decisions fixed before the run

1. Standard rule. Choose the nearer center in the normalized plane. The sign of dx X + dy Y supplies the choice. Zero is an abstention. Use integer thousandths for exact comparisons.
2. UAD spherical DNE. Encode both observations and both centers using [phase 1353](../../notes/PHASE_1353_SPHERICAL_DNE.md), S(x,y) = (2x,2y,x²+y²−1)/(1+x²+y²). Compare angular distance using the larger dot product. Equal distances abstain. Because the two centers have the same norm, the score difference is 8(dx X + dy Y)/[(1+X²+Y²)(1+dx²+dy²)]. Evaluate that factored expression as well as direct floating-point projection on the same inputs. If the direct difference has magnitude at most 10⁻¹² use the factored sign. Count fallbacks and disagreements separately. A disagreement outside the tolerance stops release pending investigation. Centering is part of this specified comparison. This symmetry need not hold for uncentered, unequal-norm or lossy projections.
3. Report right, wrong and abstained over the entire grid by question and condition. Compare correct-case fractions including ties in the denominator. Report conditional accuracy among decisions only when a decision exists. Report minimum and maximum accuracy across severities as sensitivity, not a population confidence interval. Record paired gains, losses and unchanged correctness versus the first channel, plus joint errors under ordinary and shared noise. No aggregate pass threshold is a claim about consciousness.
4. The main diagnostic asks whether adding the second channel improves the fraction correct in ordinary conditions. Improvement requires strictly more correct cases. Equal counts tie. Report reversals or loss of improvement under the two stresses. Any departure from the expected plane/sphere tie prompts an audit. Under null, correct and wrong must be equal for each model. Compare exact aggregate tallies with a separate implementation. A perfect clean score does not validate the assumed link between the two channels and their putative causes.

No measurement outcome in this design establishes that a conscious subject exists or that the absence of a measured response excludes one. The scores address the proposed observation systems. The substantive answers retain their separate proofs, counterexamples and data analyses.
