# Does water exchange around an ion predict what a person experiences?

**The available observations cannot determine even the direction of that relationship.** We do have a clear human result. In a public taste study, all 68 participants rated the highest sodium-chloride level above the lowest in the prespecified water-control block. A separate experiment measured a sodium-evoked electrical response on the tongue at the same time as people rated saltiness. Neither experiment measured which waters exchanged around an ion on a person's rating trial. The missing measurement matters because we can construct opposite hydration–report relationships that fit the available marginal data exactly. [Central test](../results/experience_bridge/browse/phases_26173.md#phase-26173) · [Human contrast](../results/experience_bridge/browse/phases_26223.md#phase-26223) · [Feldman, Heck & Smith](https://pubmed.ncbi.nlm.nih.gov/19282337/)

## What we measured in people

We reanalyzed Lu-Lu Zhang's publicly deposited workbook. We extracted individual reported logarithmic saltiness ratings at eight ordered NaCl levels, under four pungent carriers and their corresponding water-control blocks. There were 4,351 finite ratings among 4,352 possible entries from 68 people. We kept the supplied D1–D8 labels. All within-person comparisons require both observations, and all four control blocks came from the same people. The workbook and related publications predate this analysis. [Zhang, dataset version 1, CC BY 4.0](https://data.mendeley.com/datasets/b8w4vwgdnn/1) · [Extracted ratings](../results/experience_bridge/taste.tsv.gz)

In the P1 water-control block, the mean reported log intensity rose from **1.204 at D1 to 3.466 at D8**. The mean within-person difference was **+2.262 log units**, with a participant-paired 95% t interval of **+2.085 to +2.440**. All 68 people had a positive difference. The median difference was +2.234, and removing any one participant left a mean difference of at least +2.211. This was the headline contrast registered before scoring. It supports a dose–report relationship in this panel. The absolute values are in the workbook's transformed rating units. [Phase 26223](../results/experience_bridge/browse/phases_26223.md#phase-26223) · [Numerical summary](../results/experience_bridge/headline.json) · [Registration commit](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/cd50a051b83ced97cef96b807731aa9aa86cb167)

## The measurement that would distinguish the explanations

| Evidence | What it can answer | What remains unresolved |
| --- | --- | --- |
| The UAD sodium and potassium trajectories preserve local water identities. | At the later sodium checkpoints, water replacement was more frequent with high occupancy. The relationship survived a within-ion comparison. | No person reported an experience on those simulation frames. |
| Zhang's taste workbook pairs NaCl level, carrier and reported intensity within each person. | The physical salt condition and the perceived intensity can be compared directly. | The workbook has no local receptor-side hydration readout or electrical trace. |
| Feldman and colleagues simultaneously recorded tongue-surface potential and salt intensity in seven people across four concentrations. | A measurable sodium-evoked tissue signal covaried with ratings across the concentration series. The authors reported $r^2=0.992$. | Concentration changed both quantities. The published number does not measure a within-dose hydration effect. |
| Forsberg and colleagues sampled human cerebrospinal fluid after sleep, after sleep deprivation and during afternoon waking. | Their group found mean potassium of 2.85, 2.79 and 2.94 mM, respectively. Human ion chemistry can vary with the sampling condition. | The morning samples were collected after waking or after deprivation. They cannot identify the contents of a person's experience during sleep. |

The molecular study, the taste study and the sleep study have different units, participants, time scales and outcomes. Voltage represents a physiological step relevant to the sensory hypothesis. It cannot reveal the identity of the exchanged waters. [Previous hydration analysis](QUESTION_TREE_23173_26172.md) · [Taste workbook](https://doi.org/10.17632/b8w4vwgdnn.1) · [Tongue potential and perceived intensity](https://doi.org/10.1093/chemse/bjp009) · [Human CSF study](https://doi.org/10.1111/jsr.13522)

## An exact test of what the missing pairs cost

Consider a hypothetical common population with replacement probability $x$ and high-report probability $y$. Even if both are known perfectly, the joint probability $j$ can range from $\max(0,x+y-1)$ to $\min(x,y)$. The difference in probability of a high report between replacement and no replacement is $(j-xy)/[x(1-x)]$.

For scale, take the **1,992 replacements in 2,860** late simulated sodium cases and the **19 high ratings in 68** people at D3 in the P1 water control. In the deliberately hypothetical population with these marginals, the compatible risk differences ran from **−92.1 to +40.1 percentage points**, including zero. A positive, negative and independent joint table can all reproduce the input rates exactly. These are bounds in the constructed example. The two source populations cannot be matched to obtain an estimate or an interval for a real person's effect. [Exact witnesses and source margins](../results/experience_bridge/browse/phases_26173.md#phase-26175)

## A test that can give a different answer

The proposed sensory test asks a narrow question. **Within the same person, salt dose and carrier, does a validated local hydration measurement help predict their same-trial saltiness report?** The independent measurement must have a defined location, time window and demonstrated sensitivity to the exchange process under study. A prepared-solution spectrum, a tongue voltage and local receptor-side exchange are three possible measurements with different interpretations. The protocol records which one was actually acquired. A bulk-solution or voltage-only study would test its own useful proxy question. [Prospective measurement and decision protocol](../reproducibility/experience_bridge/PAIRED_STUDY.md) · [Runnable same-trial analysis](../reproducibility/experience_bridge/paired_study.py)

We tested the analysis in two known worlds. In the D3 water-control design with a **planted +24-percentage-point effect**, the adjusted method detected the effect in 512/512 simulated experiments. In the common-cause world with a **true effect of zero**, the naive difference averaged **+17.75 points**, while the adjusted estimate averaged **−0.43 points**. Its two-sided interval excluded zero in 25/512 runs (4.9%). The adjustment works here because the modeled common cause is known and recorded. Other unmeasured factors, timing errors or an invalid local assay could defeat the real study. [Known-effect simulations](../results/experience_bridge/browse/phases_26173.md#phase-26176) · [Common-cause simulations](../results/experience_bridge/browse/phases_26173.md#phase-26177)

In a separately labeled **post-registration sensitivity analysis**, the idealized design detected a 10-point effect in **67.0%** of simulations with a perfect hydration readout. At 15% symmetric measurement error, that fell to **33.6%**. For a 5-point effect even the ideal readout detected it in only **21.1%**. A small study with a noisy assay could easily miss an effect. These calculations guide measurement validation and precision planning. They are simulated and are outside the numbered phase count. [Full sensitivity grid](../results/experience_bridge/design_sensitivity.tsv)

## What the other questions found

| Family | Phases | All four passed | All four failed | Mixed |
| --- | ---: | ---: | ---: | ---: |
| Identifiability and paired-study design | 20 | 12 | 8 | 0 |
| Dose differences within taste conditions | 1,120 | 684 | 363 | 73 |
| Carrier effect on the dose slope | 560 | 153 | 274 | 133 |
| Carrier versus its water control at fixed dose | 160 | 62 | 46 | 52 |
| Differences between control-adjusted carrier effects | 240 | 75 | 113 | 52 |
| Molecular water replacement, retention and occupancy gain | 450 | 311 | 56 | 83 |
| Human EEG features and three kinds of dream report | 450 | 51 | 117 | 282 |
| **Total** | **3,000** | **1,348** | **977** | **675** |

There were 6,673 passes and 5,327 failures across the 12,000 checks. No check fell below the registered support requirement. A failed observability test can establish that a dataset lacks a needed measurement. The biological question then remains open. The phases reuse people, frames, and mathematical comparisons. Their totals do not count independent discoveries or establish a population effect after multiplicity correction. [All 600 question trees](../results/experience_bridge/README.md) · [All scores](../results/experience_bridge/checks.tsv.gz)

Sphere pooling had lower forecast error across both losses and both held-out-unit directions in **57 of 90 molecular comparisons** and **12 of 90 sleep-report comparisons**. The other molecular comparisons split into 22 mixed and 11 four-fail. The other 78 sleep comparisons were mixed. Both geometries used the same inputs. The choice of coordinates changed some forecasts but could not recover a missing physical measurement. [Phase-level conclusions](../results/experience_bridge/series.tsv.gz) · [Previous sphere and ordinary comparison](QUESTION_SERIES_20173_23172.md)

## Joe's question tree in one example

| Perspective | Answer for the central link |
| --- | --- |
| Who? | The human observations are people's ratings. The molecular observations are water identities around simulated ions. |
| What? | The target is the added within-dose relationship between local hydration exchange and the reported strength of a specific sensation. |
| Where? | A direct test needs the relevant sensory site. A bulk measurement supports a claim about the bulk solution. |
| Why? | Both positive and negative hydration–report relationships fit the currently separate observations. |
| When? | The putative physical readout must precede the report on the same identified trial. |
| How? | Compare within person and condition, check the uncertainty interval, and test whether prediction improves for people held out of training. |
| If? | If both the signal and the report respond to a common cause, a naive comparison can look positive even at zero true effect. |
| Can? | Salt dose and reported saltiness are linked in the observed data. Whether molecular hydration contributes additional information is open. An answer about salt perception would still leave the origin of consciousness in general unresolved. |

[All 24,000 perspective questions and answers](../results/experience_bridge/perspectives.tsv.gz)

A subsequent question asks what happens to a hydrated ion in high vacuum. Gas-phase experiments give a direct, size-dependent answer for water loss. [Vacuum control and isotope follow-up](VACUUM_HYDRATION_CONTROL.md)
