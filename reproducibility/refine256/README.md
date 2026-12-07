# Reproduce the 256-bit sphere experiments

[Research report](../../notes/REFINING_DNE_2455_3454.md) · [Frozen protocol](PROTOCOL.md) · [Assistant session design](SESSION.md) · [Numbered records](../../results/refine256/phase_manifest.tsv)

## Verify a downloaded release

Use Python 3.12 from the repository root. The following check uses the standard library and the public results. It reads all 16 binary decode files, independently reconstructs the trials and scalar attention effects, reselects weights from the source-study score grids, and verifies all 1,000 phase links and the Merkle root.

```sh
python reproducibility/refine256/check.py results/refine256
```

For a second check of the human outcomes and person-weighted Brier scores, put the two original study archives in an input directory as listed below and add `--sources ../refine-input`. The original authors host the raw records. Public outputs here contain the original response category and derived forecasts indexed by phase. The phase numbers give a deterministic mapping to the preceding series. Human participants recur across awakenings.

| Local filename | Source | SHA-256 |
|---|---|---|
| zhang.zip | [Zhang and Wamsley, DREAM](https://ndownloader.figshare.com/files/39504757) | 00b17e29bd1776a4b77fa978b018a21969b3ad588fd76b0a15998126ef90b64c |
| oudiette.zip | [Oudiette/Lacaux, DREAM](https://ndownloader.figshare.com/files/39472774) | 238450b2ad7653d6b82ab2b30ae0f3a150dde75ec4fbbded93b5fee99e58a0e6 |
| gpt_oss/torch/model.py | [OpenAI gpt-oss, revision 277020131d524f06bed5f66b694a92ed7f6e5224](https://github.com/openai/gpt-oss/tree/277020131d524f06bed5f66b694a92ed7f6e5224) | 319ba3c6e4d827eb3115fe4838942af448376b513c02cea4b6b471bf6c21a346 |

## Rebuild every output

The reference environment used Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, Matplotlib 3.10.8, and PyTorch 2.15.0 CPU. The attention script uses the verified function body directly in float64. The frozen source and target EEG forecasts are [in the preceding release](../../results/pov/sleep_forecasts.tsv). Its [reproduction instructions](../pov/README.md) document how to rebuild those forecasts from the raw waveforms. Only the original response labels are needed here.

```sh
git clone https://github.com/openai/gpt-oss ../refine-gpt-oss
git -C ../refine-gpt-oss checkout 277020131d524f06bed5f66b694a92ed7f6e5224
out=../refine-rebuild/results
pages=../refine-rebuild/notes
scripts=reproducibility/refine256
mkdir -p "$out" "$pages"
cp results/refine256/scene_seed.txt results/refine256/session.tsv "$out/"
python "$scripts/scenes.py" "$out/scene_seed.txt" "$out/scenes.tsv"
python "$scripts/human.py" ../refine-input "$out"
python "$scripts/memory.py" "$out"
python "$scripts/attention.py" ../refine-gpt-oss "$out"
python "$scripts/controls.py" "$out" "$out"
python "$scripts/records.py" "$out" "$pages"
python "$scripts/figure.py" "$out"
python "$scripts/check.py" "$out" --sources ../refine-input
diff -qr results/refine256 "$out"
diff -qr notes/refine256 "$pages"
```

Numerical libraries or fonts can change low-order digits or image bytes across environments. The fixed assistant answers are observations. Regenerating scenes from the seed and rescoring them replays the observed run.

## Reading the outputs

| File | Contents and units |
|---|---|
| human_outcomes.tsv, human_predictions.tsv | 554 awakenings with 8 forecasts each. Outcomes 0, 1 and 2 mean negative report, affirmative without recalled content, and affirmative with content. NA means missing. The three forecast columns use that order. |
| source_tuning.tsv, human_scores.tsv, human_contrasts.tsv | 390 source-study grid evaluations. Scores are person-weighted. The primary Brier score sums the squared error across all three categories. The paired Brier averages the two nested binary errors. Log losses use natural logarithms. The 95% paired intervals use 10,000 person resamples and frozen forecasts. Weights multiply the joint expert. |
| decoded/block_00.bin through block_15.bin | Headerless uint8 arrays in C order. Each has shape (256 trials, 4 loads, 4 noise levels, 4 widths, 3 methods). Loads are 1, 4, 16, 64. Flipped fractions are 0, 1/8, 1/4, 1/2. Widths are 32, 64, 128, 256 low-order bits. Methods are bound, bag, wrong role. Values are predicted poses numbered 0–127, with eight headings per grid position. |
| memory.tsv, memory_summary.tsv | Integer counts of correct side, correct side and fore/aft together, and correct exact pose. Seeds use a shared world within matched cells. The summary also reports the sample standard deviation of the 16 block-level joint rates. H0, H1 and H2 are the square-root coordinates of the nested side and joint rates. |
| attention.tsv | Output changes from unit interventions on A, B and a masked future value. Other is the residual mass across all remaining keys and the sink. The selected weight is a scalar causal response in this constructed attention task. |
| scenes.tsv, session.tsv, scene_seed.txt, spatial.tsv | Released prompts, frozen answers, revealed seed, and all 120 scored scene configurations. Only the first 60 have assistant answers. The three letters encode left/right, up/down and front/behind in that order. |
| controls.json, pose_capacity.png | Chart identities, midpoint counterexample, recoding and spatial checks, and a plot computed from memory_summary.tsv. |
| phase_records.jsonl, phase_manifest.tsv, merkle.json | One canonical result and one human-readable link per phase. Memory count triples are side, joint and exact pose. Every human probability vector uses the category order above. |

## Integrity

Parse the canonical JSONL as raw UTF-8 bytes, splitting at newlines and excluding the final empty line. A leaf hashes the single byte 0x00 followed by the complete record bytes. An internal node hashes the single byte 0x01 followed by the two 32-byte child digests in left-to-right order. Duplicate the last node of each odd-length level. The 1,000-leaf root is `88695e4d9859868b11d1707296caaea52b2e9961105b464c113fc5bd3ff50577`. A one-field mutation produces the separately published test root. The final summary record contains the scientific outcome. The root itself is stored outside its leaves. The Git commit also identifies the code, data files, and notes used to interpret the records.
