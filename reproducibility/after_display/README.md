# Reproduce Phases 1253–1352

The [protocol](PROTOCOL.md) specifies the two human reanalyses, one matched control and an assistant transcript test. The [report](../../notes/AFTER_DISPLAY_1253_1352.md) links all results and original sources. Six source inputs have individual URLs and SHA-256 digests. The study teams host the source CSVs on OSF. [Source download manifest](sources.tsv)

From the UAD repository root, with Python, NumPy, pandas, Pillow and Matplotlib, run the following commands. The published environment used Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, Pillow 13.0.0 and Matplotlib 3.10.8. Use that Pillow version for byte-identical sheet labels. The independent primary-pair recount only needs the Python standard library.

```sh
python reproducibility/after_display/analyze.py ../after-inputs ../after-reproduction --fetch
python reproducibility/after_display/check.py ../after-inputs ../after-reproduction/results/after_display
python reproducibility/after_display/displays.py ../after-reproduction/results/after_display
python reproducibility/after_display/figure.py ../after-reproduction/results/after_display
diff -r notes/after_display ../after-reproduction/notes/after_display
```

The scorer reads the [frozen assistant responses](../../results/after_display/frozen_assistant.tsv) from the checkout. It regenerates 100 reports and seven numeric tables. The two display scripts regenerate three presented sheets and a summary figure. For a new assistant run, show the three sheets in order and ask for each card's left, middle and right color/tilt code before revealing the query. Labels are red R, blue B, green G, yellow Y, horizontal H, vertical V, rising right U and falling right D. All 48 transcripts came from a single conversation. Query generation is deterministic and was specified before responses. A new assistant can give different answers.

## Human coding and audit

Liu et al. shared raw and summarized bar data and a codebook. Cue codes 1–4 designate neutral, early, late and switch. In experiment 3, codes 5 and 6 designate two neutral cues and two informative cues to the same feature. Probe codes 1 and 2 designate color and tilt. Errors use the shortest wrap distance between response and target. For the location check, ties across the target and the two nontargets divide one vote equally among the closest items. The full-trial calculation weights each observer equally. [Original codebook](https://osf.io/download/pruds/) · [Study](https://doi.org/10.3389/fpsyg.2024.1433405)

The post hoc source-profile audit tests all possible raw-to-summary row pairings. For experiment 3 it checks each entire cell mean. For experiment 2 it checks whether a mean of the smallest k errors equals the supplied number, allowing k to vary by cell. The equality tolerance is one millionth of a unit. Each row must match in all conditions to count. This is a numerical audit of aggregates. It does not identify participants or establish the investigators' original preprocessing.

Rimsky Robert et al. recorded position then word visibility in experiment 2, and case then word confidence in experiment 3. In the released file rates1 refers to the physical feature and rates2 to the word. Presence is identified by a nonmissing congruency code. Related=1, unrelated=0. Zero normalized edit distance gives an exact target-word match. The authors' word_acc field also counts cue-associated guesses on unrelated trials. A descriptive difference in the recoded field is distinct from their hierarchical model and its guessing correction. The primary contrast gives the four nominal durations equal weight; target-absent ratings are tabulated separately. The phase count reuses these two datasets and no new human trials were collected. [Authors' analysis scripts and data](https://osf.io/kd2wh/) · [Original study](https://doi.org/10.1038/s44271-026-00478-9)

## Dual Numerical Equivalency

The two direct coordinates have the units printed on every phase page. In bar phases the coordinates are changes in color-wheel steps and tilt degrees. In word phases they are changes in fractions correct for word identity and the corresponding physical feature. In the assistant control they are full- and sparse-record match fractions. For direct pair [a ∣ h], the positive-coordinate representation is [a ∣ 2^h] after dividing h by one stated unit. The scorer verifies each inverse and verifies the geometric-mean inverse within each participant block. [Project definition](../../notes/PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md)
