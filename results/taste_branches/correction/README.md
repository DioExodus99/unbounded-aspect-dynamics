# How to test the beginning and the ending separately

**UAD 95,205–105,204 • computational design review**

[Read the revised laboratory proposal](../../../reproducibility/taste_correction/PILOT.md) · [Reproduce the calculations](../../../reproducibility/taste_correction/README.md) · [Plan published before scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/2a88d837a68aad2917189148315031ae1d42e70b) · [Browse the numbered phases](../../../phases/README.md)

**Keep the equal-salt pair. Add two profiles so that we can change one part of a sip while keeping the other part fixed.** A short tasting by itself checks whether people can detect the opening difference. Because its salt totals differ, that short tasting cannot replace the full-sip comparison.

H means a higher concentration during a brief slot and L a lower one. The first letter refers to an early slot, the second to a late slot. Everything else in the delivery program is held steady. In HL versus LH the whole sip contains the same amount of salt. Picking HL could reflect either a stronger beginning or a weaker finish. Adding HH and LL lets us test those possibilities separately. These added controls change the total salt. The lab should verify the actual exposures before interpreting responses.

![Sphere projection of the comparisons and predictions of the strong-start and weak-finish rules for the four types of pairs](design.png)

## Two rules that look identical on the original comparison

We gave two hypothetical observers equal sensitivity and no preference for being served first. One favors whichever sip started stronger. One favors whichever ended weaker. Each row shows the modeled probability of choosing the first named profile. The model scale is illustrative.

| Comparison | Stronger-start rule | Weaker-finish rule | What to look for |
|---|---:|---:|---|
| HL vs LH | 73.1% | 73.1% | Both predict the same preference |
| HH vs LH, or HL vs LL | 73.1% | 50.0% | Change the start at a fixed finish |
| HH vs HL, or LH vs LL | 50.0% | 26.9% | Change the finish at a fixed start |
| HH vs LL | 73.1% | 26.9% | Put the two predictions in conflict |

The original comparison alone cannot decide between these rules. The last comparison also changes the total. An observer who uses total amount is another live possibility. Equal-program repeats test position preference. The independent short block tests discrimination before there is any finish to use. [Weaker-finish example, phase 98,845](../../../phases/098705-098954.md) · [Stronger-start example, phase 99,445](../../../phases/099205-099454.md)

## What the sphere revealed about the design

We used Joe Lewis’s [spherical Dual Numerical Equivalency relation](../../../notes/PHASE_1353_SPHERICAL_DNE.md) to map each contrast. Code H as +1 and L as −1. Divide each between-profile difference by two. The readings u and v are then the changes in early and late level, on the same scale. The map is

$$ S(u,v)=\frac{(2u,2v,u^2+v^2-1)}{1+u^2+v^2}. $$

The mirror pair maps to (2/3, −2/3, 1/3). Changing only the start maps to (1,0,0). Changing only the finish maps to (0,1,0). Two projected directions are independent if X₁Y₂ − X₂Y₁ is nonzero. **Thirteen of fifteen** pairs of contrasts span the two directions. The ordinary determinant gave the same answer in every case. The two pure axes give a particularly readable way to test one slot at a time. Both methods identified the same independent directions.

**A missing distinction.** HH vs LH and HL vs LL land on the very same sphere point. They change the start by the same amount but one ends high and one ends low. A model sensitive to that background can prefer the strong start 73.1% of the time in one comparison and 26.9% in the other. Averaging gives 50%. That could hide an effect in opposite directions. Retain the finish label, the two separate estimates and their difference. Similarly keep both matched-start cases. The apparent information loss occurs when the background is left out of the input. The sphere itself recovers both supplied readings. [Phase 98,988](../../../phases/098955-099204.md) · [Coordinates and determinants](sphere.json)

For a score (b·x + c·y + h·x·y)/2, let u, v and w now denote score differences on the mirror, both-high vs both-low, and HH vs LH pairs. They are b−c, b+c and b+h. The first two contrasts alone cannot reveal h. The third identifies it under this score model. These are latent score identities, not a rule for adding raw probabilities. Five [Lean checks](../../../reproducibility/taste_correction/Design.lean) cover the determinant, diagonals, recovery, the fixed-finish constraint and missing-choice bounds. The ordinary and spherical calculations agreed across all phase rows.

## Three other ways an apparently clear result can mislead

1. **Delivery lines.** In 68 of the 500 chosen delivery settings the intended start difference had a positive measured sign on one assignment and a negative sign after swapping lines. For example, one small pulse with strong carryover yielded +0.34 and −0.26 relative mass units. The grid contains deliberately chosen test conditions. Equipment failure rates remain unknown. Check coded traces on both lines in both orders. Verify late residuals even when the two programmed finishes are identical. [Phases 95,700–95,704](../../../phases/095455-095704.md)
2. **Missing answers.** Suppose 50 of 100 valid attempts favor HL. If ten LH answers disappear, the recorded rate becomes 50/90 or 55.6%. Restoring every possible missing answer puts the complete rate between 50% and 60%. Equal loss rates in the two presentation orders can coexist with this distortion. Log omissions by condition and reason. [Phases 100,290–100,294](../../../phases/100205-100454.md)
3. **Repeated judgments.** In a hypothetical design with 24 people, four judgments each and within-person correlation 0.30, the nominal 5% test treating all 96 answers as independent rejected a true null **12.0%** of the time. Calibration to the specified dependence gave **4.5%**. With a true choice rate of 60% this calibrated rule had only 28.2% power. This calculation assumes known correlation and exchangeable answers. It cannot set a recruitment target. Plan with independent participants and verify assumptions in a separate pilot. [Phases 103,415–103,419](../../../phases/103205-103454.md) · [100 null checks](thresholds.tsv)

## Turning the question around

We enumerated [all 24 orders](word_orders.txt) of four words and selected two readings for an experimental decision. “Can sampling change taste?” asks whether contact or removal changes judgments. “Can taste change sampling?” asks if different profiles change the amount recovered, timing or the chance that an oral measurement is missing. These are reciprocal hypotheses. Randomizing sampling versus sham contact helps with the first. Comparing sample yield, timing and missing chemistry across randomized profiles helps with the second. A change in sample yield alone cannot establish a perceptual effect.

| Branch | What opens it | What still needs evidence |
|---|---|---|
| Which profile reached the outlet? | Verified line-specific mass, timing and flow | Oral exposure requires a separate assay |
| Would the opening alone be distinguishable? | Valid short presentations and a sensitive positive control | Strategy in the complete task |
| Could the finish steer an answer? | Equivalent beginnings within justified margins | Which later cue, if any, mattered |
| Does sampling change the judgment? | Credible sham and valid randomized measurement conditions | Whether contact and sample removal have different effects |
| Might taste affect measurement success? | Recovery volumes and exclusions by randomized profile | Why the difference arose |

## Scope and prior work

The 10,000 phases are five questions under each of 2,000 shared model settings, with four numerical checks per question. They test design choices. No new human evidence was collected. [Busch and colleagues](https://doi.org/10.1093/chemse/bjp007) previously found a timing effect for early salt pulses in their rating task. [Goto and colleagues](https://doi.org/10.1016/j.jneumeth.2015.02.023) describe synchronizing delivery with intensity recording. Neither paper validates the proposed controls or a same-sip sodium assay. No evidence here establishes a consciousness mechanism.

[Previous timing analysis](../endings/README.md) · [Current protocol](../../../reproducibility/taste_correction/PILOT.md) · [Mock schedule](mock_layout.tsv)
