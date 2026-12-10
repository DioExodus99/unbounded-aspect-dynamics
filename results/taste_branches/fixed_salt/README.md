# When the programmed salt stays the same

**Phase 50,200 · Taste and sensory reporting · Exploratory secondary analysis**

One pair among the 14 original complex recipes met both conditions: identical programmed salt for all 30 seconds and an identical start across all five ingredients for at least seven seconds. In S01 and S02, later sweet and lemon programs differed. Seven of 49 people selected “salty” for the beginning of just one of those two recipes. Four people also switched their beginning selection between two presentations of the identical S02 program. An individual switch is therefore insufficient evidence that changing the other ingredients caused a different experience.

### Inputs and four checks

The source is the Visalli and Béno [gustometer workbook, version 1, CC BY 4.0](https://doi.org/10.17632/3j6h7mrxnf.1). Béno, Nicolle and Visalli describe the fixed presentation order and retrospective panel in the [methods paper](https://doi.org/10.1016/j.dib.2023.109271). The earlier audit established that two pairs remained after setting aside 89 with different later salt. We published the [comparison rules before scoring the paired reports](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/0ceee8373bf75c71e86ae85a5596f155822f4869).

1. **Find the physical match.** Compare all 91 unordered pairs. S01/S02 and S04/S05 have identical salt programs throughout. S01/S02 match on all ingredients for seconds 1–7 and first diverge in second 8. Only sweet and lemon vary across their full traces. S04/S05 have no programmed salt and differ from second 1, so they answer a separate background question.
2. **Read the beginning report.** On S01/S02, four people selected salty only on S01 and three only on S02. One selected it on both. That makes seven switches despite a group difference of just one person.
3. **Read the finish report.** On S01/S02, six people selected salty only on S01 and nine only on S02. Twenty-six selected it on both. Fifteen switched. The retrospective beginning and finish were defined by the participants.
4. **Repeat the program.** S02 had one scheduled duplicate. Four people switched their beginning response and eleven switched their finish response. The beginning proportion was exactly 4/49 on both presentations, although only two of those people selected it both times.

| Program comparison | Period | Selected on first | Selected on second | Different within person | 95% interval for fraction different |
|---|---|---:|---:|---:|---:|
| S01 vs S02, same salt and seven-second start | Beginning | 5/49 | 4/49 | 7/49 (14.3%) | 5.9%–27.2% |
| S01 vs S02 | Finish | 32/49 | 35/49 | 15/49 (30.6%) | 18.3%–45.4% |
| S02 vs identical S02 repeat | Beginning | 4/49 | 4/49 | 4/49 (8.2%) | 2.3%–19.6% |
| S02 vs identical S02 repeat | Finish | 35/49 | 38/49 | 11/49 (22.4%) | 11.8%–36.6% |
| S04 vs S05, no added salt, different starts | Beginning | 3/49 | 2/49 | 5/49 (10.2%) | 3.4%–22.2% |
| S04 vs S05 | Finish | 6/49 | 8/49 | 10/49 (20.4%) | 10.2%–34.4% |

Each row uses the same 49 people. The exact binomial intervals concern within-person disagreement under an independent-participant sampling model. Rows overlap and cannot be treated as independent samples. Program equality describes pump settings. The workbook supplies no same-trial measure of salt reaching the mouth. Sweet and lemon also vary together. The study's complex recipes and the later duplicate were presented in a fixed order.

### Decision for the pilot

Retain a blinded identical-program repeat alongside each changed-ending comparison, randomize their order, use paired participant records and report both directions of switching. The repeat provides an estimate of ordinary disagreement under the new pilot's own timing and instructions. Subtracting four from seven in this archive would mix recipe changes with differences in session position and history. Attribution still needs the controlled [two-sip design](../../../reproducibility/taste_awareness/LAB_DESIGNS.md#separating-the-previous-sip-from-the-current-ending). These retrospective selections cannot establish a change in the experience of the first four seconds or a mechanism of consciousness.

### Perspectives and mathematical check

| Perspective | Answer for this phase |
|---|---|
| Who? | The same 49 panelists rated each presentation. |
| What? | A person either selected salty or left it unselected for a remembered period. |
| Where? | Program matching uses the five delivered channels. Selections come from the AEF-RATA sheet. |
| Why? | Holding programmed salt fixed allows a descriptive check of how much the reports can vary. |
| When? | The two primary recipes begin identically for seven programmed seconds. Reports on the beginning were collected after the tasting. |
| How? | Count each person's paired answers and retain both switch directions. |
| If? | When the entire recipe is repeated, individual switches still occur. |
| Can? | The archive can document disagreement. It cannot attribute it to an ingredient, memory or equipment. |

The ordinary first and second marginal proportions were also encoded using the existing direct UAD sphere map and inverted. Both methods recover the same marginal proportions. The joint counts are essential for disagreement. For example, identical 4/49 marginal proportions alone do not reveal the four individual switches on the S02 repeat. The [full results](summary.json) contain both representations.

Run the [scorer](../../../reproducibility/fixed_salt/score.py) using the [pinned workbook and dependencies](../../../reproducibility/taste_repeats/README.md). From the repository root:

```sh
python -B reproducibility/fixed_salt/score.py --workbook /path/to/data.xlsx > /tmp/fixed-salt.json
python -B reproducibility/fixed_salt/verify.py /path/to/data.xlsx /tmp/fixed-salt.json
```
