# What gives rise to a point of view?

These four tests investigate what a system can infer from a changing signal, an observer’s knowledge or a sequence of earlier readings. A pattern that permits a correct decision may have more than one cause. No model here labels consciousness. These analyses are separate from the numbered simulation grids.

| Evidence | Result | Limit |
|---|---|---|
| One open-book assistant session | 48 of 48 pairs correct. An explicit counting algorithm also gets 48. Using all the narrator’s information or ignoring the message yields 32. Treating north as front every time yields 16. | These are 12 worlds, each tested four ways. The same system helped design and answer the items. There was no independent administrator or access to model internals. |
| Synthetic recovery design | With general rest only, the 48-person simulation flags an increase after salt in 9,239 of 10,000 panels. Adjusting for the same rest after a neutral prior leaves 241 positive panels. | A real salt-specific expectation and a true response can be observationally identical. These rates describe the toy parameters only. |
| Reanalysis of a channel simulation | Among 3,931 initial sodium–water memberships also present at 200 ps, 407 were absent at one or both of the 50 and 100 ps snapshots. For potassium, 452 of 1,309. | These are counts of repeated relationships in two simulated NavMs trajectories. They give no direct measurement of human neural activity or consciousness. |
| Reanalysis of human EEG and reports | Adding earlier scalp readings increased participant-weighted probability error from 0.08180 to 0.08474 in the REM analysis. The waking comparison moved from 0.05765 to 0.05760. | This target is whether content was recalled. An experience without recall can be missed. No ion levels were recorded with these reports. |

## The perspective experiment

[Design and scoring](plan/Observer_design.md) · [Items](inputs/observer_items.csv) · [Recorded choices](inputs/session_choices.txt) · [Results](results/observer_scores.csv) · [Comparisons](results/observer_summary.json)

For a world with 7, 15, 8 and 9 possible tokens in north, east, south and west, rule out north if the observer saw the message. Facing west, the relative counts are then 9, 0, 15 and 8. A front-or-right probe splits 9 vs 23, tied with front alone and chosen by the tie rule. With no probe and a single reach, back is the best choice. With the message hidden this observer faces the same world with different information. The task makes the distinction between selecting an observation and making a decision concrete.

There were 16 visibility pairs in which the correct pair of answers changed, and 24 changed orientation pairs. The assistant session and independent token-counting algorithm got both items right in every such pair. A rule using everything the narrator knew got both right in none of the 16 visibility contrasts. The key and the token algorithm use different calculations. The recorded answers were committed to a local digest before automated scoring. Digests are integrity checks, not an independent timestamp.

## The rest experiment

[Four conditions and randomization](plan/Rest_design.md) · [Blind recording form](templates/blind_form.csv) · [Analyst key](templates/analyst_key.csv) · [Simulation table](results/rest_screen.csv)

Seven circumstances × two sizes × 10,000 simulated panels. We reused random errors to permit direct comparison. The participant-level contrast removes a shared additive rest effect. In the 48-person settings, clipping the ratings near their upper bound still produced 739 positive panels. An interaction with an earlier sample produced 3,329. With a real response and with expectation limited to the rating, 8,841 panels were positive on ratings in each case. Requiring a discrimination gain too left 2,052 and 240 respectively. If expectation also moved discrimination by the same amount, every comparison matched the real-response simulation exactly. A strict joint gate sacrifices sensitivity. Ask the lab to measure both outcomes separately, establish reliability, assess expectancy, and report uncertainty. These calculations do not select a human sample size.

The plan and example forms are for discussion with a qualified sensory lab. It would determine feasibility, measurements, approvals and safety before any work with volunteers. The rating scale, number of trials and waits require pilot data. No home exposure, altered diet or manipulation of body electrolytes is proposed.

## What earlier readings added

[Advance plan](plan/History_design.md) · [Source hashes](inputs/source_hashes.json) · [Water counts](results/water_return.csv) · [Prediction blocks](results/water_prediction.csv) · [EEG results](results/recall_comparison.csv)

In the sodium shell analysis the model using both 50 and 100 ps histories lowered squared probability error by 0.001788 on average across the four later blocks. The gains in the blocks were 0.002073, 0.001734, 0.001620 and 0.001724. The angular average improved over the single history in all four, and lost narrowly to ordinary two-history averaging in every block. Geometric averaging changes a forecasting rule. In contrast, the spherical re-expression of two likelihoods in the numbered grids preserves their order exactly. The two operations answer different questions. An absent snapshot is evidence of a gap at that time, and matching endpoints alone cannot establish continuity.

In the human comparison, 122 of 133 Turku REM probes from 18 contributors and 191 of 203 waking probes from 61 contributors in the Oudiette/Lacaux archive had recalled content. Models included early and late eye features. Adding the earlier scalp window worsened average error for 11 of 18 REM contributors. The estimated gain (positive favors extra history) was −0.00294 with a conditional participant bootstrap interval of −0.00745 to +0.00078. No clear improvement was established. Leaving each contributor out of the summary in turn left the estimate negative. The waking gain was +0.000053. Moving the REM model to the waking archive increased the loss by about 0.121. Cohort and state change together. The 16-second feature window in the plan was unavailable. Windows of 2, 4, 8 and 12 seconds are included. The no-content follow-up rests on just 11 and 12 reports and cannot establish absence of experience.

The source analyses had already used these archives. This is exploratory reuse. The two data sources have different units, timescales and endpoints. There is no paired individual or event to link them. [NavMs simulations](https://zenodo.org/records/14979942) · [UAD starting snapshots](../first_snapshot/PROTOCOL.md) · [DREAM repository paper](https://doi.org/10.1038/s41467-025-61945-1) · [UAD EEG summaries](../../notes/DREAM_PROBE_14159_15158.md) · [Salt adaptation and recovery](https://pubmed.ncbi.nlm.nih.gov/1857625/) · [Dependence on stimulus intensity](https://pubmed.ncbi.nlm.nih.gov/9055614/).

## Reproduce

Use Python 3.12 with the versions in requirements.txt. In this directory run the following in a disposable environment.

```sh
python -m pip install -r requirements.txt
python -B run_lab.py
python -B run_lab.py ../..
```

The first run rebuilds the synthetic tests and molecular forecasts from aggregates. The second also needs a local Git checkout containing commit b5341445d49a78178bae8b40032cb5bab96557cb. It verifies the source hashes, rebuilds the aggregates and uses temporary EEG features to repeat the participant analyses. Output is compared in a temporary directory. The held predictions in intervals are fixed, so those intervals do not include refitting variability. The scripts use no accounts or remote APIs. Files here contain synthetic cases and aggregate output only.
