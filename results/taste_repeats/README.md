# When do people remember tasting salt?

**Phases 46,198–50,197 · December 10, 2026**

When salt was programmed to arrive late, people usually placed it near the finish. In 392 tastings, they selected “salty” for the finish 281 times (71.7%) and for the beginning 38 times (9.7%). Participants could select both. The within-person difference was **62.0 percentage points**, with a 95% interval of **52.7 to 71.3**. All four participant groups showed the same direction. This is a benchmark for people's reports of timing in four mixtures. A report about the beginning remains an imperfect record of that moment.

![When salt was delivered in each program, beside how often the same mixture was called salty at the beginning and finish](salt-timing.png)

## What the equipment and the participants recorded

Noëlle Béno, Léna Nicolle and Michel Visalli documented a 30-second gustometer study with 149 consumers in three panels. Fifty people selected the dominant sensation during tasting and another 50 could select several attributes. The other 49 reported which attributes they remembered at the beginning, middle and finish, with an intensity for each one selected. Four of the 14 distinct complex recipes were repeated, making 18 presentations per participant. This is a secondary analysis of their records. [Dataset, CC BY 4.0](https://doi.org/10.17632/3j6h7mrxnf.1) · [Methods](https://doi.org/10.1016/j.dib.2023.109271) · [Authors’ reliability analysis](https://www.sciencedirect.com/science/article/pii/S0950329323001362)

| Program | Seconds containing programmed salt, numbered 1–30 | Beginning selections | Finish selections |
|---|---|---:|---:|
| S02 | 19–27 | 8 / 98 | 73 / 98 |
| S08 | 22–27 | 12 / 98 | 81 / 98 |
| S11 | 20–25 | 10 / 98 | 63 / 98 |
| S14 | 18–27 | 8 / 98 | 64 / 98 |

Each row contains two trials from each of 49 people. The recipes had different combinations of other ingredients. People assigned the remembered periods themselves. For the concurrent panels, the software clock started at the first descriptor click. We used thirds of each person's recorded interval, and kept those results separate from the retrospective answers. The clock for an individual's sensory onset was unavailable. The pump schedule shows the input program. This workbook contains no sodium measurement in a participant's mouth and no neural recording.

## Could the ending have colored the memory of the beginning?

People also selected “salty” for the beginning in 5 of 98 tastings (5.1%) of the two programs with no added salt. The difference from the 9.7% beginning rate in the late-salt recipes was **4.6 percentage points** (paired 95% interval **−1.7 to +10.9**). The data allow both a small difference and an appreciable increase. Earlier co-ingredients also changed across these recipes.

Across all **91** pairs of distinct recipes, **zero** had identical ten-second starting programs across all five delivered compounds and different later salt programs. This makes the matched-start pair in the proposed pilot particularly important. Deliver two independently verified identical starts, vary only the ending and test whether the choice about the beginning follows that ending. A separate truncated block tests what can be distinguished before either ending occurs. [Pilot control](../taste_pilot_controls/README.md#phase-46195)

## Does the same person’s answer repeat?

We predicted each previously unseen person's second answer about a salty finish, using their known first answer on that recipe. For the primary retrospective panel, adding that answer to the training panel rate improved squared probability error in all four groups. Once a forecast could already use that person’s answers on three other recipes, the extra contribution of this particular first answer was close to zero and uncertain.

| Forecast comparison on a salty finish | Four held-out improvements in Brier loss | Mean gain | Approximate 95% interval |
|---|---|---:|---:|
| Same-recipe first answer beyond the training panel rate | +0.0070, +0.0377, +0.0276, +0.0214 | +0.0231 | +0.0006 to +0.0456 |
| Same-recipe first answer beyond the person's other three first tastings | −0.0020, +0.0032, +0.0034, −0.0006 | +0.0010 | −0.0150 to +0.0169 |

Higher gains mean lower prediction error. Each model trained on three other participant groups, and all summaries weighted the four fixed recipes equally. The second comparison is compatible with a general personal tendency to report a salty finish. Stable differences in perception, scale use, attention and the information in the other tastings could all contribute. Everyone received the complex programs in the same order, with the four duplicates at the end. Familiarity, adaptation and fatigue therefore remain possibilities. [Prespecified comparisons](../../reproducibility/taste_repeats/PROTOCOL.md) · [Full numeric results](summary.json)

## How to read 4,000 phases

The analysis crosses four repeated programs, eight descriptors, five reporting rules, five time patterns and five linked questions. These yield **800 question trees, 4,000 phase records and 16,000 check slots**. **14,738** slots yielded a number. In **1,262**, nobody in the group made the specified positive report on either tasting, leaving positive repeatability undefined. All these slots are shown with a question mark. Time-pattern definitions, nested rating cutoffs and repeated use of the same people make many checks dependent. The 4,000 records are related questions about one study. The counts do not represent 4,000 experiments or discoveries.

Each tree asks how the report rate changed, whether matching the same person improves agreement, whether positive selections recur, whether a first answer helps predict a repeat, and whether it helps once other tastings are known. Very rare outcomes can produce high agreement through omissions. The matched-versus-mismatched comparison addresses that directly. Some smoothed forecasts can also change a little in near-constant cells merely through shrinkage. For the primary conclusion use the prespecified recipe-pooled comparisons and intervals above. Scores alongside denominators are available for each question.

UAD’s spherical Dual Numerical Equivalency preserves the first and repeat selection rates. The observed joint count carries additional information about whether the *same people* answered alike. A new theorem checked in Lean gives the exact same-person agreement gain from the four joint counts. Both the empirical calculation and an independent, enumerated different-person comparison agree across the full grid. [Lean proofs](../../reproducibility/lean/README.md) · [Replay the analysis](../../reproducibility/taste_repeats/README.md)

## Browse the phases

Each page includes the recipe, descriptor, reporting rule, time pattern, unique phase number, parent, quantitative question, four values and denominators. A plus sign favors the named direction, a minus opposes it, zero is a tie, and a question mark marks an undefined check. The full cards add Who, What, Where, Why, When, How, If and Can. [All phase scores](phases.tsv.gz) · [Eight perspectives per phase](perspectives.tsv.gz) · [Counts and sphere coordinates by tree](trees.tsv.gz)

| Program | First 250 phases | Next 250 | Next 250 | Final 250 |
|---|---|---|---|---|
| S02 | [46,198–46,447](browse/46198-46447.tsv) | [46,448–46,697](browse/46448-46697.tsv) | [46,698–46,947](browse/46698-46947.tsv) | [46,948–47,197](browse/46948-47197.tsv) |
| S08 | [47,198–47,447](browse/47198-47447.tsv) | [47,448–47,697](browse/47448-47697.tsv) | [47,698–47,947](browse/47698-47947.tsv) | [47,948–48,197](browse/47948-48197.tsv) |
| S11 | [48,198–48,447](browse/48198-48447.tsv) | [48,448–48,697](browse/48448-48697.tsv) | [48,698–48,947](browse/48698-48947.tsv) | [48,948–49,197](browse/48948-49197.tsv) |
| S14 | [49,198–49,447](browse/49198-49447.tsv) | [49,448–49,697](browse/49448-49697.tsv) | [49,698–49,947](browse/49698-49947.tsv) | [49,948–50,197](browse/49948-50197.tsv) |
