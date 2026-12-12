# What can still fool the salt-timing experiment?

**UAD phases 105,205–205,204** · [Two questions for the lab](../../../reproducibility/taste_stress/BENCH.md) · [Analysis plan published before scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/fcab5bfdc6b499d8cc06ed3a5d1d68667e4de553) · [Code, data ledgers and verification](../../../reproducibility/taste_stress/README.md) · [Phase directory](../../../phases/README.md)

**First ask the lab to measure the delivered profiles.** The original test asks whether people choose the sip that delivered more salt early. An optional second comparison asks whether the order of two pulses matters when even the early amount stays equal. A proposed correction can reduce the signal left behind by the first pulse, but it can also make that signal larger.

The release has 100 question forms across ten branches, each evaluated at 1,000 settings. Thirty thousand rows reuse existing human reports or test forecasts of those reports. Seventy thousand evaluate hypothetical systems. There were no new participants, validated instrument measurements or independent replications. Each phase has four numerical checks, often correlated. The size of this grid does not measure the weight of evidence.

## 1. What the live taste reports tell us

We reanalyzed the two live panels in the [Visalli and Béno archive](https://doi.org/10.17632/3j6h7mrxnf.1). Fifty people chose the dominant descriptor and 50 others checked all applicable descriptors. The [study methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC10294081/) explain that the live clock started with the first attribute click. We cannot translate it into the time when sodium first reached the mouth.

S12 and S13 had equal total programmed salt. S13 had more in the first ten seconds. It also substituted lemon flavoring for acid. At the previously used definition, “salty” had to be active for at least 20% of the first third of a person's reporting interval. We then changed the reporting window and required fraction in 100 combinations per panel.

| Live task | S12 at fixed definition | S13 at fixed definition | S13 higher / tied / lower across definitions | Range of S13 minus S12 |
|---|---:|---:|---:|---:|
| [Dominant label](../../../phases/105205-106204.md) | 26/50 | 33/50 | 100 / 0 / 0 | +12 to +30 percentage points |
| [All applicable labels](../../../phases/110205-111204.md) | 31/50 | 42/50 | 62 / 38 / 0 | 0 to +24 points |

The direction never reversed in these settings. The second panel tied under 38 definitions. All the settings reuse the same records. The fixed results agree with the [earlier comparison](../redistribution/README.md). The new information is the sensitivity to the rule for counting a description. Other ingredients, reporting behavior and presentation order still prevent a causal salt-timing interpretation. A descriptor selection differs from a direct choice about which sip tasted saltier.

## 2. Did sphere math improve prediction?

For each taster, we withheld their repeat answer. Using their earlier beginning and finish reports, we predicted whether the repeated recipe would receive an early salty label. We averaged over four repeated recipes per person at the fixed definition. Lower squared probability error is better.

| Panel | Training rate | Copy earlier label | Ordinary distance | Spherical DNE chord | Scale-corrected chord |
|---|---:|---:|---:|---:|---:|
| Dominant label | .05665 | .07000 | .05472 | **.05407** | .05472 |
| All applicable | .05281 | .06000 | **.04558** | .04808 | .04558 |

The ordinary loss minus spherical loss was +.00066 and −.00250. Approximate 95% intervals after deleting each person and refitting the forecasts were [−.00166, +.00297] and [−.00866, +.00365]. The direction differed by panel. **No consistent predictive advantage emerged.** Correcting the sphere’s distance scale recovered the ordinary calculation. Geometry changed how neighbors were weighted. It supplied no extra observations. The repeated recipes share a setting, and the same panels have already informed earlier analyses. A new panel is needed for external validation. [Fixed summaries](summary.json) · [Refit sensitivity](followup.json)

## 3. Can the start and finish be varied without changing the salt total?

Yes for the **order** of pulses within a half. No for the **integrated amount** in one half if the other half and the total are fixed. The earlier [primary test](../../../reproducibility/taste_correction/PILOT.md) remains intact. This additional question should be scored separately.

![Equal-sum high-first and low-first sequences. The correction can reduce or increase the residual depending on the assumed carry.](pulses.png)

In the example, each four-step sequence contains the same concentration values in a different order. Independently ordering the second half gives four complete profiles. The balancing pulse within the first half is itself a clue. A person responding after both pulses could infer the first by using the second. To check that possibility, an independent opening-only task is still needed. [Four profiles under three design choices](pairs.tsv)

**A worked failure.** A single filter carries a fraction r of its state to the next step. The correction assumes a carry s. With excursion a, the residual at step four is

$$R=a(1-r)^2(s^2-r^2).$$

At a=.3 and s=r=.5 the adjusted residual is zero versus −.01875 for the simple sequence. With the same correction but actual r=.1, the adjusted residual is +.05832 versus −.00243. Absolute error becomes **24 times larger**. With two stages at r=.5 the adjusted and simple residues both equal −.01875. Equality of terminal states in a model does not guarantee identical sensory histories. [Phases 130,005, 130,165 and 130,175](../../../phases/129205-130204.md)

The adjusted sequence reduced absolute terminal residue in 85 of 125 single-stage settings and increased it in 40. For two stages it improved 50, tied 30 and worsened 45. The four shifted scoring clocks were collapsed for these counts because they do not change this physical terminal state. Counts describe the chosen grid only.

**Follow-up after the grid.** If a single linear stage is credible and its carry lies between positive L and U below one, choose the correction coefficient c in (1, −1, −c, c) to minimize worst-case residual relative to the simple pair. Set l=L² and u=U². The best coefficient is 2lu/(l+u). The worst relative residue is (u−l)/(u+l). With carry between .4 and .6 the bound guarantees at least 61.5% reduction under those assumptions. If the range widens to .1 through .9 the guarantee drops to 2.4%. This is a reason to measure the line first. The claim is limited to terminal error in a single linear stage. [Numerical follow-up](followup.json) · [Ten Lean proofs](../../../reproducibility/taste_stress/Proofs.lean)

## 4. Could a quiet control mislead us?

Yes. Failing to detect a difference and demonstrating that an effect is small are separate decisions. For background see [Lakens on equivalence tests](https://doi.org/10.1177/1948550617697177). We used an exact binomial calculation with an illustrative ±10 percentage point margin around 50% for a matched-start control. Suppose the true choice rate is exactly 50%, labels are correct and choices are independent.

![A small study often finds no significant difference yet cannot establish equivalence. At 48 choices the two rates are 97.1% and zero.](control.png)

With 48 independent choices, **even an exact 24–24 split could not pass both equivalence tests**. With 96 choices a true 50% control would pass only about 24% of the time. These illustrations do not determine enrollment. Justify the margin independently and allow for repeated judgments, both control levels, missing observations and the actual randomization. [48-choice example](../../../phases/197205-198204.md) · [96-choice example](../../../phases/199205-200204.md)

## 5. Additional failure modes and decisions

| Standpoint | Worked example or check | Decision |
|---|---|---|
| [Instrument](../../../phases/142205-143204.md) | Two linear filters in series give the same output when exchanged under zero initial conditions. Twenty-five paired simulations agreed. | Independently calibrate the sensor. One final trace may not locate the delay. |
| [Participant](../../../phases/150205-151204.md) | One illustrative memory rule moved from 71.25% to 36.25% when only the late cue reversed. | Record immediate and delayed judgments in separately randomized blocks. |
| [Sampling specialist](../../../phases/160205-161204.md) | Selectively losing chemistry for 35% of negative judgments made an underlying 50% response look like 60.6% in recovered cases. | Preserve valid taste answers even when chemistry fails. Audit both missingness and sampling effects. |
| [Individual differences](../../../phases/166205-167204.md) | Equal groups with .1 and .9 response probabilities average .5. Four identical answers occur 65.62% of the time under stable types versus 12.5% when types are redrawn. | Retain individual histories. The modeled types have no diagnostic status. |
| [Session coordinator](../../../phases/180205-181204.md) | A worked truncated block changed one fixed-finish choice rate from 56.6% to 60.2%. | Audit completed slots and preceding exposures after exclusions. |
| [Language and memory](orders.txt) | “Does order change memory?” asks about presentation order. “Does memory change order?” can ask whether the sequence people reconstruct differs from the delivered one. | Preserve the delivery trace and a separate sequence-recall task if reconstruction matters. |

[Busch and colleagues](https://pubmed.ncbi.nlm.nih.gov/19273461/) previously studied the timing of salt pulses. This review examines how to separate amount, order, instrument carryover and report. None of these results establishes the origin of a point of view or whether an AI is conscious.
