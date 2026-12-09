# How long is an ion pair together, and what predicts a visual report?

**Phases 16159–17158.** The UAD sphere and ordinary math both recovered the simulated ion lifetime within a factor of two in **40 of 40** cases in the main test. For the two human tasks, knowing whether a target was presented improved our ability to predict a report. Switching geometries changed the average prediction error by less than 0.0002 in either dataset. The chemistry and human studies use separate populations and observations. [Scoring plan published before the run](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/ae179eebac161839a275dbb54cb071e355268a32)

## What stops the ion clock?

Take magnesium and sulfate with one water molecule between them. If a second water moves between the ions, their original arrangement has ended. The ions can still be neighbors and can return to their earlier arrangement. Timing the first change and timing complete separation therefore answer different questions.

We used the two magnesium sulfate rate sets tabulated in a historical acoustic survey. We modeled transitions among two intervening waters (D), one water (S), direct contact (C), and free ions (F). Each published set gives a different set of model predictions for water at 25 °C. [Table 2 of *Naval Research Reviews*, September 1974](https://nrewwwtest.nre.navy.mil/media/document/naval-research-reviews-vol-27-no-9-september-1974#page=26) · [Atkinson & Petrucci, 1966](https://doi.org/10.1021/j100882a017) · [Independent transcription in Table 1.1](https://eprints.soton.ac.uk/463626/1/667967.pdf#page=14)

| Clock, starting when the stated arrangement forms | Eigen–Tamm mean | Atkinson–Petrucci mean |
|---|---:|---:|
| First change away from two intervening waters | 0.56 ns | 1.58 ns |
| First change away from one intervening water | 2.00 ns | 26.93 ns |
| First complete separation starting with one intervening water | 6.31 ns | 37.63 ns |
| First complete separation starting with two intervening waters | 4.06 ns | 5.87 ns |
| First loss of direct contact | 1,250 ns | 1,250 ns |

The earlier UAD calculation recovered about 67–68 ns for a dielectric model of aqueous MgSO₄. The acoustic models assign several different lifetimes to the same chemical species. A separate molecular-dynamics study reported 0.118, 0.156 and 0.227 ns for its combined solvent-shared state at 0.5, 1.5 and 2.5 molal. Those are simulation results for a distance-defined state at particular concentrations. Each comparison changes either the state definition, the conditions or the measurement model. The accuracy of the dielectric estimate for an individual physical pair remains open. [Previous dielectric calculation](ION_PAIR_LIFETIMES_15159_16158.md) · [Molecular-dynamics study, Table 3](https://doi.org/10.1039/C5CP05726D)

## How the two fits performed

Each of 500 simulation phases drew a cohort of 256 lifetimes using a published rate set and read the surviving counts at six observation times. Both fits received those same counts and times. Ordinary fitting minimized squared errors in survival probability. The UAD fit used the angle of the point with coordinates √(1−p) and √p on the unit circle. A single exponential supplied each fitted mean. The first complete separation can have a long tail because a pair can move back and forth between hydration states. Its mean need not equal the best single-exponential fit to the sampled survival curve.

| Lifetime recovery within a factor of two | Sphere | Ordinary |
|---|---:|---:|
| Main test, first change from one water at 1 or 5 ns observation spacing | 40/40 | 40/40 |
| All prespecified combinations, including the main test | 364/500 | 360/500 |
| First complete separation starting from two waters | 60/100 | 51/100 |
| First loss of direct contact | 85/100 | 89/100 |

Both fits were unresolved in the same 95 phases. Across all 500 cases the sphere alone succeeded 12 times and ordinary fitting alone succeeded eight times. Their median errors among resolved cases were 1.14-fold and 1.13-fold respectively. At 100 ns spacing, 49 of 100 cohorts had already lost all pairs at the first inspection or had all pairs still present at the last. The small aggregate difference between fits changes direction with the clock. [All clock and spacing comparisons](../results/kinetics_visibility/chemistry_summary.tsv)

## What the public task code let us test

**Melcón et al., Phase 46 amendment B.** The published task script specifies the composite codes for left/right cue, target location and orientation, catch trials, and seen/unseen responses. This allowed us to open the noninformative-cue condition that Phase 46 had set aside. Across 23 development participants, 7,929 trials had an explicit subjective response. All 7,929 agreed with the button-response marker. Another 1,260 trials had a marker but no binary response in the response field, and nine lacked a usable reading in both. Missingness varied by participant. Those records remain visible in the audit. We did not estimate photodiode delay or analyze the informative-cue condition. [Earlier scope decision](PHASE_46_AMENDMENT_A_CODEBOOK.md) · [Task randomization](https://github.com/necog-UAM/PrestimAlphaPhase/blob/bc363da9a495670f627322f13a5a1a1ef6ce1363/task/aleatorization_alpha.m#L176-L198) · [Response recording](https://github.com/necog-UAM/PrestimAlphaPhase/blob/bc363da9a495670f627322f13a5a1a1ef6ce1363/task/noninformativetask.m#L852-L877) · [Behavioral analysis](https://github.com/necog-UAM/PrestimAlphaPhase/blob/bc363da9a495670f627322f13a5a1a1ef6ce1363/necog_functions/necog_behavioranalysis.m)

**Rodríguez-San Esteban et al.** The public preprocessing code retains outcomes 55, 56, 57 and 59. We used the explicit event dictionary and kept code 58 unscored. We adopted the original decoding exclusions for comparability and used 19 development participants. Among 11,380 eligible experimental windows, 11,218 had a usable outcome. The separate target-presence marker agreed with the presence encoded by the outcome in every one. The remaining 162 had code 58. Our earlier behavioral-log alignment had already found that 55 trials with a general task-error flag still had a usable visibility report. That earlier count used a broader participant set. [Published event dictionary](https://github.com/rodriguez-p/EEGConsciouslySeenUnseen/blob/d7c215b740c27eb45e6ec912dc07b9c162bf311b/scripts/1_preprocessing/run_preprocessing.py#L81-L119) · [Decoding exclusions](https://github.com/rodriguez-p/EEGConsciouslySeenUnseen/blob/d7c215b740c27eb45e6ec912dc07b9c162bf311b/scripts/utils_functions.py#L5) · [Earlier log alignment](PHASE_352_BEHAVIOR_EEG_ALIGNMENT.md)

We selected 250 trials in each dataset by participant and trial identifier before consulting their outcomes. The forecast for each person used other people's recorded responses. The baseline ignored task condition. The two other forecasts knew whether there was a target and, for the cue study, whether its side matched the cue. The score is the average squared distance between the predicted chance of “seen” and the binary report. A smaller score means a better forecast.

| Task | Selected / scored | Baseline | Ordinary | Sphere |
|---|---:|---:|---:|---:|
| Noninformative spatial cue | 250 / 217 | 0.24567 | 0.22714 | 0.22694 |
| Masked target detection | 250 / 247 | 0.24550 | 0.18838 | 0.18828 |

Catch trials account for much of the improvement in the cue task. Only **one of 23** scored catch trials produced a seen report. Among trials with a target, **45 of 84** with matching cues and **48 of 110** with mismatching cues produced seen reports. The matched and mismatched subsets also have different rates of missing labels. These are descriptive results for a development sample. In the masked-target task, the counts were **98 of 173** when a target was present and **3 of 74** when it was absent. We measured reported visibility. These records contain no joint measurement of ion-pair motion and perceptual experience. [Scores and counts by condition](../results/kinetics_visibility/visibility_summary.tsv) · [Input coverage by person](../results/kinetics_visibility/event_audit.tsv)

The dual-equivalency display retains two readings as a reversible spherical point. For each chemistry phase they are the fractions still paired at the first and last inspections, and for each human trial they are the ordinary and spherical probabilities of a seen report. The code checks that both values can be recovered. This display adds a way to inspect the same observations. [Equations, inputs and reproduction instructions](../reproducibility/kinetics_visibility/README.md)

[All 1,000 phase records](../results/kinetics_visibility/phases.tsv) · [7,000 Who, What, Where, Why, When, How and If answers](../results/kinetics_visibility/questions.tsv.gz) · [Source rates and calculated means](../results/kinetics_visibility/published_rate_clocks.tsv)
