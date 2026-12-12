# Any identical starts followed by different salt?

**Phases 50,198–50,199 · December 10, 2026**

Five pairs of archived recipes share their first seven seconds of programmed delivery and differ in salt later. In every pair, another ingredient changes too. The archive supplies examples of matched beginnings and a reason to create a more selective comparison in the lab. A separate check found that 17 of 49 people selected “salty” for the beginning of a late-salt recipe at least once. Eight did so for more than one distinct recipe.

These are new exploratory analyses of existing records. The [comparison rules](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/28e847e19c114bb557bdd89fd91d1d35327ffcdb) were published before this scoring pass. The prior ten-second result and the overall early-selection count were known. The data are the Visalli and Béno [Mendeley workbook, version 1, CC BY 4.0](https://doi.org/10.17632/3j6h7mrxnf.1), described by Béno, Nicolle and Visalli in the [methods paper](https://doi.org/10.1016/j.dib.2023.109271).

The [phase 50,200 follow-up](fixed_salt/README.md) examines the two pairs with unchanged programmed salt and checks disagreement on an identical repeat.

[Phases 50,201–55,200](direction/README.md) test whether one taste report adds predictive information about another on an identical repeat. The two prespecified directions have uncertain gains.

[Phases 55,201–55,202](reference_ratings/README.md) compare one, two and three earlier ratings as predictors of a fourth, then check what happens when the first two agree.

[Phases 55,205–60,204](recognition/README.md) link people’s simple taste descriptions to their mixture reports and check performance in a separate threshold dataset.

[Phases 60,205–65,204](redistribution/README.md) compare schedules at equal total and examine descriptions from different observer standpoints.

[Phases 90,205–95,204](endings/README.md) compare the beginning and finish for the same people, test four delivery schedules and give a reason to test the opening portion alone.

[Phases 95,205–105,204](correction/README.md) use spherical DNE and four model grids to distinguish the two slots. [Current draft of Experiment A](../../reproducibility/taste_correction/PILOT.md)

[Phases 105,205–205,204](stress/README.md) test sensitivity to the reporting rule and filter calibration, compare sphere-based predictions, and distinguish absent evidence from equivalence. [Bench proposal](../../reproducibility/taste_stress/BENCH.md)

## Phase 50,198. Any recipe pair that could isolate a later salt effect?

The parent question concerned the proposed target sip. Its rated interval is four seconds and its early answer must be locked before the target profiles separate after six seconds. The earlier archive audit found zero ten-second matches with a different later salt profile. A shorter window could allow new comparisons. We checked all 91 pairs of distinct programs across the five delivered channels at one-second resolution. Four duplicate recipes reproduced their originals exactly and were excluded from the 91.

| Successive requirement | Pairs out of 91 |
|---|---:|
| Identical first four seconds, different salt somewhere after second six | 8 |
| Also identical through second six | 5 |
| Also identical on every non-salt channel for all 30 seconds | 0 |
| Also equal summed programmed salt and peak | 0 |

All five six-second matches remained identical through second seven. Among the 89 pairs with any salt difference after second six, seven seconds was the longest common opening. For S02 versus S03 the first programmed difference, in second eight, was on the acid channel. For S10 versus S13, salt and lemon both changed in second eight. The full [pair lists and first differences](summary.json) identify the other candidates.

**Decision.** The existence of matched starts opens questions about later changes in a mixture. A salt-specific conclusion still needs a comparison with every other ingredient held fixed. The fourth count is zero because no pair passed the third check. It supplies no separate evidence about dose or peak. Keep the pilot's matched delivery programs, measure actual arrival, and lock the early report while the starts still match. These controls distinguish a measured exposure from a programmed command. [Two-sip protocol](../../reproducibility/taste_awareness/LAB_DESIGNS.md#separating-the-previous-sip-from-the-current-ending)

## Phase 50,199. Any people who reported early salt across different recipes?

The parent observation was 38 positive beginning selections in 392 late-salt tastings. The question here is how those selections are distributed across people. All 49 retrospective panelists tried four late-salt recipes twice. A person selecting “salty” on both presentations of one recipe counts once for that recipe. The source's “beginning” was defined retrospectively by each person. It cannot be equated with the pilot's marked four-second interval.

| Check | Result |
|---|---|
| How many people repeated across recipes? | 17 of 49 reported early salt at least once. Nine did so for just one distinct recipe, four for two, two for three and two for all four. The remaining 32 never selected it. |
| More cross-recipe recurrence than expected under shuffled person labels? | Eight people selected it on at least two recipes. Keeping each recipe's two presentations together, the shuffled reference expected 5.84 people. Its central 95% range was 3–9. In 2,623 of 20,000 shuffles the count was at least eight, giving an adjusted upper-tail fraction of 0.1312. An independent exact calculation gives 0.13121. |
| Did the same people report early salt in no-added-salt recipes? | Five people reported it in the two no-added-salt recipes. Four of the five also reported it on a late-salt recipe. Those four contributed 8 of the 38 late-salt selections. The groups offered two and eight opportunities per person respectively. |
| Could one person account for the whole early-report signal? | All 49 together made 38/392 early selections (9.69%). Omitting any one person left 31–38 selections out of 384 (8.07%–9.90%). These are deletion bounds for this panel. |

**Decision.** Cross-recipe recurrence exists, but eight people is inside the shuffle range. This result gives little evidence for a special class of repeat reporters. Keep the participant as the unit of comparison, retain subsequent observations from the same person, and include no-added-salt controls. A report on a no-added-salt recipe could have several explanations. Fixed presentation order, co-ingredients and missing oral measurements prevent assigning a cause here.

## Eight perspectives and the branch decision

| Perspective | 50,198 · program pairs | 50,199 · reporter recurrence |
|---|---|---|
| Who | The original study's dispenser programs define the comparison. | The same 49 participants contributed repeated judgments. |
| What | Do two programs start identically and later differ selectively in salt? | Do any people select early salt across distinct late-salt recipes? |
| Where | Five delivered channels in the workbook's Stimuli sheet. | Positive Salty scores for period A in AEF-RATA. |
| Why | Changing another ingredient prevents isolating later salt. | Distinct-recipe counts separate cross-recipe recurrence from a duplicate presentation. |
| When | First four or six programmed seconds, followed by the rest of the 30-second sequence. | The judgment about the beginning was made after the tasting. |
| How | Compare exact one-second entries for all 91 unordered pairs. | Compare paired reports within people and against a recipe-preserving shuffle. |
| If | If all other ingredients must stay identical throughout, zero pairs remain. | If any one person is removed, an early-selection rate of at least 8.07% remains. |
| Can | The five pairs motivate a mixed-ingredient question. The selective salt test still waits. | One can verify recurrence. A stable reporting trait, early sensing and a cause of experience remain unresolved. |

## UAD math and reproduction

The ordinary fractions entering the direct spherical DNE representation are (8/91, 5/91) for the program audit and (17/49, 8/49) for the reporter audit. The [numeric output](summary.json) retains exact numerators and denominators as well as sphere coordinates. For input rates a and b, set d = 1 + a² + b² and store (2a/d, 2b/d, (d−2)/d). The standard inverse recovers both rates. This is a tie in information about the two rates. The coordinates alone do not identify which recipes or people supplied them.

From the repository root, using the package versions in the [original workbook replay](../../reproducibility/taste_repeats/README.md), run:

```sh
python -B reproducibility/taste_branches/score.py --workbook /path/to/data.xlsx > /tmp/taste-branches.json
python -B reproducibility/taste_branches/verify.py /path/to/data.xlsx /tmp/taste-branches.json
```

Both programs verify the source checksum. The independent verifier reads workbook cells directly, reconstructs the pair and person counts, and computes the exact recurrence distribution by counting possible assignments. All reported data are aggregate. [Analysis protocol](../../reproducibility/taste_branches/PROTOCOL.md) · [Earlier 4,000-phase report](../taste_repeats/README.md)
