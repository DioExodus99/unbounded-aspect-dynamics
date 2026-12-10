# How water sits between ions, and how people judge saltiness

Phases 46,183–46,192 · December 10, 2026

One hydrogen pointing toward chloride marked a longer-lived water bridge in all four simulations, even after comparing similar starting distances from both ions. In 68 people's taste records, the concentration at which a person recognized salt gave little extra information about how a pungent solution changed their rating of weak salt. The two results concern different systems. Connecting exposure, a brain signal and a taste judgment requires measurements from the same tasting.

These are new analyses of archived trajectories and an existing human dataset. Ten questions were fixed before scoring them. Each question has four checks. The shared simulation model, overlapping episodes, repeated tastings and overlapping training groups limit the independence of those checks. All intervals below are descriptive, nominal 95% intervals without adjustment for multiple comparisons. [Protocol commit](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/ec75ea7f5c95f1e22540cb205e1276b2d25855b8) · [Reproduce the calculations](../../reproducibility/bridge_and_pungency/README.md)

| Tree | Root | First branch → follow-up | Second branch → follow-up |
|---|---|---|---|
| Shared water | [46,183](#phase-46183) | [First exit](#phase-46184) → [brief interruptions](#phase-46186) | [Orientation](#phase-46185) → [distance matching](#phase-46187) |
| Human saltiness | [46,188](#phase-46188) | [Threshold and intensity](#phase-46189) → [individual prediction](#phase-46192) | [Low versus high salt](#phase-46190) → [dose spacing](#phase-46191) |

The simulations contain 1,926 new episodes in four 100-ps recordings sampled every 0.25 ps. In each episode we follow the same sodium, chloride and water oxygen. The human study measured salt recognition in spring water and four pungent solutions, then recorded saltiness ratings at eight salt levels. The tables use the workbook’s carrier labels P1–P4. All four conditions involve the same cohort. [Molecular event ledger](episodes.tsv.gz) · [Full molecular results](molecules.json) · [Human results](sensory.json) · [Lu-Lu Zhang’s original workbook, CC BY 4.0](https://doi.org/10.17632/b8w4vwgdnn.1)

## Phase 46183

**How long does one water stay within reach of both ions?** The median time to the first observed exit ranged from 0.75 to 1.00 picoseconds.

| Seed | Entries | Censored | Median (ps) | Still shared through 1 ps |
| --- | --- | --- | --- | --- |
| 33173 | 489 | 6 | 1.00 | 47.6% |
| 33923 | 570 | 14 | 1.00 | 44.4% |
| 34673 | 452 | 6 | 0.75 | 41.6% |
| 35423 | 415 | 9 | 1.00 | 48.5% |

- **Who** is followed? One named water and one specific ion pair per episode.
- **What** counts as shared? The water oxygen is within 0.32 nm of sodium and 0.36 nm of chloride.
- **Where** does observation begin? In the overlap, with the nearest chloride 0.40–0.60 nm from sodium.
- **Why** count new entries? Waters already present at the first frame have an unknown start time.
- **When** is the clock read? At 0.25-ps intervals from the first observed shared frame.
- **How** are incomplete episodes used? The Kaplan–Meier estimate treats recording-end observations as right-censored.
- **If** a water briefly leaves between frames? That interruption can go unseen.
- **Can** this establish an exact physical lifetime? The estimate describes persistence at this recording resolution.

## Phase 46184

**Which ion’s boundary does the water cross first?** The water crossed only the chloride boundary at 86–88% of observed first exits. It was still close to sodium in those frames.

| Seed | Observed exits | Chloride only | Sodium only | Both | Chloride only (%) |
| --- | --- | --- | --- | --- | --- |
| 33173 | 483 | 424 | 48 | 11 | 87.8% |
| 33923 | 556 | 478 | 69 | 9 | 86.0% |
| 34673 | 446 | 388 | 51 | 7 | 87.0% |
| 35423 | 406 | 350 | 45 | 11 | 86.2% |

- **Who** supplies the count? Every episode with a recorded first exit.
- **What** distinguishes the exits? Only chloride lost, only sodium lost, or both lost in the same frame.
- **Where** are the boundaries? At the prespecified distances from the same two ions.
- **Why** record both together? One frame cannot order two crossings observed at once.
- **When** is the route assigned? At the first recorded break in the overlap.
- **How** is the percentage calculated? Chloride-only exits divided by all observed exits in that seed.
- **If** the run ends first? That episode enters the censored count in 46,183.
- **Can** this show which ion moved? Relative separations can change through motion of either partner.

## Phase 46185

**Does the orientation of water at entry mark a more persistent bridge?** In every run, water with a hydrogen pointing toward chloride more often remained close to both ions for the next picosecond.

| Seed | Oriented entries | Other entries | Oriented persistent | Other persistent | Difference (points) |
| --- | --- | --- | --- | --- | --- |
| 33173 | 386 | 98 | 51.8% | 31.6% | +20.2 |
| 33923 | 452 | 110 | 48.2% | 29.1% | +19.1 |
| 34673 | 355 | 88 | 45.9% | 25.0% | +20.9 |
| 35423 | 319 | 93 | 51.1% | 38.7% | +12.4 |

- **Who** is eligible? Entries with four subsequent snapshots available.
- **What** defines orientation? The larger of the two O–H···Cl angles is at least 140°, measured at H.
- **Where** is it measured? On the water and chloride that define the new overlap.
- **Why** use both hydrogens? Either can point toward chloride.
- **When** must the water stay? At each of the next four recorded frames.
- **How** are groups compared? The oriented fraction persisting minus the other fraction persisting, in percentage points.
- **If** starting distances differ? Phase 46,187 repeats the comparison within distance bins.
- **Can** this establish causation? An orientation records part of the initial geometry and was never randomized.

## Phase 46186

**How much does allowing one missed frame change the answer?** The median rose to 1.75–2.00 ps when one missing frame was allowed.

| Seed | Strict median (ps) | Tolerant median (ps) | Strict at 1 ps | Tolerant at 1 ps | Tolerant censored |
| --- | --- | --- | --- | --- | --- |
| 33173 | 1.0 | 1.75 | 47.6% | 61.0% | 9 |
| 33923 | 1.0 | 1.75 | 44.4% | 59.0% | 25 |
| 34673 | 0.75 | 1.75 | 41.6% | 61.2% | 21 |
| 35423 | 1.0 | 2.0 | 48.5% | 62.5% | 14 |

- **Who** is compared? Exactly the same strict episode starts under two scoring rules.
- **What** counts as a lasting interruption? Two consecutive snapshots outside the overlap.
- **Where** can a tolerated absence occur? Outside either or both shells.
- **Why** test a one-frame gap? Small boundary recrossings could shorten the strict estimate.
- **When** is a sustained exit dated? At the first of the two absent frames.
- **How** is the recording edge handled? A second absence must be observable. Otherwise follow-up ends at the last assessable frame.
- **If** the same tolerant episode has several strict starts? Those starts remain correlated.
- **Can** this choose the true lifetime? It quantifies dependence on the definition of continuity.

## Phase 46187

**Does orientation still matter at similar starting distances?** The matched difference was positive in every run, from 6.6 to 19.5 percentage points.

| Seed | Common bins | Entries oriented / other | Sum of weights | Matched oriented | Matched other | Difference (points) |
| --- | --- | --- | --- | --- | --- | --- |
| 33173 | 29 | 266 / 96 | 91 | 41.4% | 32.6% | +8.8 |
| 33923 | 31 | 323 / 108 | 105 | 42.9% | 29.4% | +13.5 |
| 34673 | 32 | 281 / 81 | 74 | 44.9% | 25.3% | +19.5 |
| 35423 | 27 | 189 / 84 | 74 | 48.2% | 41.6% | +6.6 |

- **Who** enters the matched comparison? Both orientation groups from bins containing at least one entry in each.
- **What** is matched? Initial oxygen distances from sodium and chloride.
- **Where** is there overlap? The common bins and eligible group counts appear below.
- **Why** match both distances? Closer starting points can stay inside longer regardless of angle.
- **When** is geometry set? At onset, before scoring persistence at 1 ps.
- **How** are bins combined? Each receives weight equal to the smaller group count. Both rates use the same weights.
- **If** unmeasured geometry still differs? The comparison remains an association in this water model.
- **Can** the UAD sphere retain this contrast? Yes. The direct DNE readings are the two weighted fractions. Each stored point decodes to both fractions at numerical tolerance. The existing Lean recovery and order theorems apply.

## Phase 46188

**Does changing what the salt is dissolved in change when people recognize saltiness?** On average, P1 lowered the recognition threshold relative to water. P3 and P4 raised it. P2’s interval includes equal thresholds.

| Carrier | People | Water / carrier threshold (95% interval) | Carrier lower / tied / higher |
| --- | --- | --- | --- |
| P1 | 68 | 1.23 (1.01 to 1.49) | 37 / 7 / 24 |
| P2 | 68 | 0.83 (0.68 to 1.00) | 25 / 9 / 34 |
| P3 | 68 | 0.64 (0.52 to 0.79) | 14 / 8 / 46 |
| P4 | 68 | 0.44 (0.36 to 0.54) | 9 / 6 / 53 |

- **Who** was measured? The same 68 people in all four comparisons.
- **What** was recorded? The salt concentration in g/L at a person’s estimated recognition threshold.
- **Where** are the records? Section 3.2, the water control and four carrier threshold columns.
- **Why** compare within people? Participants have different levels of salt sensitivity.
- **When** is the threshold assessed? In the source’s separate recognition task.
- **How** is the ratio read? Above one means less salt was needed with the carrier. The ratio is a paired geometric mean.
- **If** two thresholds are equal? The person contributes a tie and a zero log shift.
- **Can** higher thresholds coexist with stronger intensity ratings? The two tasks permit this, as phases 46,189–46,192 examine.

## Phase 46189

**Do people who recognize salt at a lower concentration also report a larger boost in weak saltiness?** The four within-carrier rank correlations were weakly negative. A positive relationship did not recur.

| Carrier | People | Spearman correlation |
| --- | --- | --- |
| P1 | 68 | -0.107 |
| P2 | 68 | -0.224 |
| P3 | 68 | -0.078 |
| P4 | 68 | -0.100 |

- **Who** is ranked? People with complete ratings at all four low levels.
- **What** two measurements enter? Recognition-threshold reduction and the increase in mean log saltiness rating.
- **Where** are they paired? By participant ID within the same carrier.
- **Why** rank the changes? A shared trend could persist even with a nonlinear relationship.
- **When** is low intensity defined? The first four of eight ordered salt levels, fixed before scoring.
- **How** is the correlation computed? Spearman ranks with average ties for both measurements.
- **If** people recognize salt earlier but rate it similarly? The tasks can vary separately.
- **Can** the ranks predict a new person? Phase 46,192 directly tests held-out prediction.

## Phase 46190

**Does the carrier boost perceived saltiness more at weak doses than strong ones?** The low-minus-high contrast changed sign across carriers. Each of the four intervals included zero.

| Carrier | Complete people | Low change | High change | Low minus high (95% interval), log units |
| --- | --- | --- | --- | --- |
| P1 | 68 | +0.082 | +0.062 | +0.021 (-0.010 to +0.052) |
| P2 | 68 | +0.059 | +0.050 | +0.009 (-0.037 to +0.056) |
| P3 | 67 | +0.043 | +0.059 | -0.016 (-0.048 to +0.015) |
| P4 | 68 | +0.034 | +0.053 | -0.019 (-0.076 to +0.038) |

- **Who** is included? People with every paired rating across all eight levels in that carrier.
- **What** is the contrast? The carrier-minus-water change at low doses minus its change at high doses.
- **Where** are ratings matched? Within participant, dose and carrier-specific water block.
- **Why** separate doses? An effect could grow or fade across the tested range.
- **When** do measurements count as high? At D5 through D8.
- **How** is uncertainty estimated? A paired participant-level t interval on the log-rating difference.
- **If** one rating is missing? That person contributes to other complete comparisons.
- **Can** we claim equal effects at weak and strong doses? The wide intervals leave room for differences.

## Phase 46191

**Does a wider gap between doses make separate saltiness ratings easier to order?** Every water block showed fewer ordering errors with doses four levels apart. This comparison can guide positive-control selection for a new blinded test.

| Water block | Adjacent correct / tied / reversed | Adjacent correct (person mean) | Four apart correct / tied / reversed | Four apart correct (person mean) |
| --- | --- | --- | --- | --- |
| P1 | 457 / 12 / 7 | 96.0% | 272 / 0 / 0 | 100.0% |
| P2 | 449 / 12 / 15 | 94.3% | 270 / 1 / 1 | 99.3% |
| P3 | 455 / 9 / 10 | 96.0% | 271 / 0 / 0 | 100.0% |
| P4 | 460 / 13 / 3 | 96.6% | 272 / 0 / 0 | 100.0% |

- **Who** is compared with whom? Each participant’s ratings are compared with their own.
- **What** counts as correct? A strictly higher rating for the higher ordinal salt level.
- **Where** does the comparison take place? Within the water control block matched to each carrier.
- **Why** retain ties? Identical ratings cannot distinguish the order.
- **When** which ratings form a pair? Doses one step or four steps apart in the workbook.
- **How** are percentages weighted? Calculate each participant’s correct fraction, then average people equally.
- **If** one rating is absent? Pairs that need that value are excluded.
- **Can** these rates establish forced-choice accuracy? That requires blinded choice trials with recorded choices.

## Phase 46192

**Does someone’s recognition-threshold change help forecast how much saltier a weak sample will feel?** The extra measurement improved mean squared error in one of four held-out groups. Across people the baseline root mean squared error was 0.21942 log units and the augmented error was 0.21951. The approximate jackknife interval for the mean MSE gain spans −0.000354 to +0.000278.

| Held-out group | People | MSE gain (squared log units) |
| --- | --- | --- |
| 1 | 17 | -0.00001534 |
| 2 | 17 | -0.00004607 |
| 3 | 17 | +0.00001085 |
| 4 | 17 | -0.00010192 |

- **Who** is held out? Seventeen distinct people per group, with all four of each person’s carrier records kept together.
- **What** is predicted? A person’s mean carrier-minus-water rating change across D1–D4.
- **Where** does the baseline come from? Carrier intercepts, that person’s water rating and their water threshold.
- **Why** add the threshold change? It tests whether a separate recognition task adds predictive information.
- **When** is the model trained? On the other three groups, before scoring the held-out group.
- **How** is benefit defined? Baseline MSE minus augmented MSE. Positive means the threshold shift helps.
- **If** only one fold improves? The preregistered four-fold and positive-interval criterion fails.
- **Can** we use recognition as a substitute for asking intensity? This forecast gives no empirical basis for that substitution.

## What a lab can measure next

Use a separate random three-digit code for every sample presentation, including identical repeats. Keep the code key with the person preparing the samples. Identical pairs reveal first- or second-interval preferences. A separate ratings block measures repeatability and intensity. A clearly different salt dose provides a positive control. Pair oral sodium, a time-stamped neural measurement and the participant’s eventual judgment in the same trial to test which measurements add information about the judgment. This would still leave the origin of subjective experience open. [Two experimental designs](../../reproducibility/taste_awareness/LAB_DESIGNS.md) · [Lean proofs for the UAD chart](../../reproducibility/lean/README.md)
