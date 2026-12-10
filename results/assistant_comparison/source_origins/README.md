# When does a second witness add evidence?

UAD phases **80,205–85,204** ask how much agreement tells us when two reports can come from the same event. The previous listener was told which witness to trust. Here the evidence for trusting a witness comes from their past accuracy and how they obtained the current report. A related human study lets us ask how much source information actually changed people's stated beliefs. [Previous study](../testimony/README.md) · [All phases in order](../../../phases/README.md)

## What people did

Alister and colleagues asked 78 U.S. adults to rate 60 claims in a mock social-media study. Participants rated a claim, saw posts and rated the claim again. The authors distinguished disagreement, agreement reached independently and agreement based on shared sources. UAD compared the latter two conditions. That left 3,120 of 4,680 pairs of ratings, evenly divided between the two conditions. The authors reported wide variation between people in sensitivity to source independence. The 10-point cutoff and the estimates below belong to this reanalysis. [Published study](https://doi.org/10.1177/09567976251344549) · [Authors' data and materials](https://osf.io/mtuyv/)

**Phase 80,285.** How often did a person's belief move at least ten points out of 100 toward the agreeing posts? Independent sources produced 987 qualifying changes in 1,560 exposures (63.27%). Shared sources produced 899 in 1,560 (57.63%). Each participant saw 20 claims per condition, so the difference of **5.64 percentage points** also equals the average of the 78 personal differences. The paired 95% interval was **2.14 to 9.15 points** for these study claims. Forty-four people moved this much more often with independent sources, 24 more often with shared sources and 10 equally often. [First 250 phases](../../../phases/080205-080454.md) · [Counts checked from raw ratings](verification.json)

| Check at ten rating points | Result | What it tells us |
|---|---:|---|
| Give each of the 60 claims equal weight | +4.96 percentage points | Claims with more responses in one condition had limited influence on the pooled direction. |
| Compare the sessions separately | +7.18 points in session 1, +4.10 in session 2 | The paired intervals were +2.39 to +11.97 and −0.17 to +8.38. The second session alone leaves the direction uncertain. |
| Count equally large changes away from consensus | +0.32 points (−0.79 to +1.43) | The data resolve the toward-consensus contrast more clearly. |
| Keep only trials where every stance was correctly identified | +6.66 points (+3.05 to +10.27) | This selects on something measured after exposure. |
| Weight qualifying moves by their size, including zero for all other exposures | 19.83 versus 18.11 rating points per exposure | Independent minus shared was +1.72 rating points. |
| Forecast a held-out person's qualifying move | Brier loss 0.24088 without origin, 0.24028 with origin | Even with a group difference, origin barely improved prediction under the specified forecasting rule. |
| Adjust for participant, claim, session and starting-rating decile | +5.82 percentage points | A second fitting method agreed. This check was specified after the primary result and before fitting. |

No participant saw the *same* claim under both source conditions. Different people can contribute to a given claim contrast. A starting rating of 95 also leaves only five points to move toward 100. In every stratum, the phase table shows the number of people or claims with observations from both conditions. Forty rows have fewer than five contributing units, with a minimum of three. The four omission checks reuse people and claims. They measure sensitivity to the sample partition. The 5,000 views share one human dataset. [All pooled checks and intervals](human_summary.json) · [Case-mix check](adjustment.json) · [Frozen protocol](../../../reproducibility/source_origins/PROTOCOL.md)

One unusual comparison is about preference. For claims in the authors' “Unknowable Preference” category, 49.00% versus 40.98% of exposures met the ten-point threshold when people were weighted equally. In the “Knowable Facts” category, the figures were 72.84% versus 69.11%. People moved more often on factual claims, yet the independent-versus-shared gap was smaller there. Comparing these overlapping descriptive slices does not establish a reliable difference between categories. [Preference phase 84,285](../../../phases/084205-084454.md) · [Facts phase 82,285](../../../phases/082205-082454.md)

## The same two votes can support opposite decisions

Imagine two witnesses point left and a third points right. Both left-pointing witnesses got 8 of their last 10 independent inspections right. The other got 9 of 10 right. Give each source an initially uniform accuracy prior, start with equally plausible locations, and assume symmetric errors. Each of the first two then has predictive accuracy 3/4 and the third has 5/6. The observations, track records and three visible votes are the same in both rows.

| How the second “left” arose | Chance the token is left under the model | Better-supported side |
|---|---:|---|
| A fresh inspection with independent errors | 9/14 (64.3%) | Left |
| An exact copy of the first report | 3/8 (37.5%) | Right |

If copying occurs with probability exactly **one third** before the reports are seen, the two sides tie in this example. Less copying favors left and more favors right. Even genuinely different inspections can share a systematic error. With both first witnesses still individually 75% accurate, let their errors vary together as much as their track records allow. Provided the third witness stays independent and the error law is symmetric across sides, the supported chance of left ranges from **37.5% to 100%**. At the upper endpoint the first two can each be wrong, but they are never wrong together. Paired observations with known truth would let us measure that overlap. The source histories alone leave it unknown. [Exact results for eight profiles](model.tsv) · [Dependence assumptions](../../../reproducibility/source_origins/DEPENDENCE.md)

## What the assistant did

In one design-aware session, the assistant chose the model-supported answer on **48/48** shuffled items. Four of eight histories required a change of answer between fresh and copied reports. Both left/right versions of each changed correctly. In the eight matching cases where the origin was hidden, the assistant answered “undetermined.” The other eight mirrored pairs kept the same answer. All answers were recorded before scoring. A short program using the stated source rule also scored 48/48. Following the majority scored 20/48, following the strongest individual scored 32/48 and assuming independent reports scored 32/48. These are counterfactual variations of eight fictional profiles. No real token location was observed. The given rules make this a test of conditional reasoning in one session. [Question sheet](form.tsv) · [Recorded answers](session.tsv) · [Scores](scored.tsv)

## What would move the consciousness question forward?

Two signs of a point of view might be a system's first-person report and its later explanation. Both could repeat the same cue. Two different prompts, two scores or two evaluators do not automatically give us an independent observation. The human result measures persuasion. The assistant result measures how it used source information. Neither task included a measurement that distinguishes felt experience from rule following.

A concrete next UAD question is **when does one apparent sign survive while the other fails?** In a system with controllable memory, independently vary what it actually saw and what a later message says it saw. Include a sham memory change. Before looking at the explanation, use a separate scored choice about a new consequence of the original event. Hide the explanation from the choice scorer. Record both scores against known event histories and tabulate their joint errors separately for actual and sham changes. If both scores follow the later wording even when the witnessed event differs, a shared cue has a testable signature. If they dissociate, that identifies a functional distinction worth pursuing. Whether such a distinction carries subjective experience remains an open question.

## Eight ways to read the evidence

| Question | Observation or limit |
|---|---|
| Who changed? | 44, 24 and 10 people fell on the two sides of the primary difference or tied. |
| What exactly moved? | A 0–100 belief rating about a claim. Claim truth was unnecessary to score the movement. |
| Where can the scale hide an effect? | Near 100, a further ten-point increase can be impossible. |
| When was a stance identified? | After the posts. Conditioning on a correct identification changes who contributes. |
| Why might agreement be weak? | Even two honest witnesses may share an instrument, viewpoint or upstream source. |
| How large is the gain for prediction? | Here the origin-aware rule reduced average held-out Brier loss by only 0.00060. |
| If the question is reversed, what evidence is missing? | “Does repetition change belief?” leads to a pre/post comparison. “Does belief change repetition?” needs observations of who repeats a claim after rating it. |
| Can the same mechanism explain both endpoints? | A simple program and the assistant give the same 48 answers. The observations allow both accounts. |

## Browse the 5,000 phases

Each row belongs to a related set of five questions. The first records how movement frequency differs. The others ask about the direction for each person, equal claim weighting, forecasting a new person and the size of qualifying moves. The data tables retain both native measurements, their difference, spherical coordinates and the four omission checks. UAD's spherical map reversibly encodes the pair at its native units. It does not increase the evidence or produce a measure of felt experience. [Reproduce the analysis](../../../reproducibility/source_origins/README.md)

| Phases in numerical order |
|---|
| [80,205–80,454](../../../phases/080205-080454.md) |
| [80,455–80,704](../../../phases/080455-080704.md) |
| [80,705–80,954](../../../phases/080705-080954.md) |
| [80,955–81,204](../../../phases/080955-081204.md) |
| [81,205–81,454](../../../phases/081205-081454.md) |
| [81,455–81,704](../../../phases/081455-081704.md) |
| [81,705–81,954](../../../phases/081705-081954.md) |
| [81,955–82,204](../../../phases/081955-082204.md) |
| [82,205–82,454](../../../phases/082205-082454.md) |
| [82,455–82,704](../../../phases/082455-082704.md) |
| [82,705–82,954](../../../phases/082705-082954.md) |
| [82,955–83,204](../../../phases/082955-083204.md) |
| [83,205–83,454](../../../phases/083205-083454.md) |
| [83,455–83,704](../../../phases/083455-083704.md) |
| [83,705–83,954](../../../phases/083705-083954.md) |
| [83,955–84,204](../../../phases/083955-084204.md) |
| [84,205–84,454](../../../phases/084205-084454.md) |
| [84,455–84,704](../../../phases/084455-084704.md) |
| [84,705–84,954](../../../phases/084705-084954.md) |
| [84,955–85,204](../../../phases/084955-085204.md) |
