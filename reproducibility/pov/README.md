# Reproduce phases 1455–2454

[Research report](../../notes/POINT_OF_VIEW_1455_2454.md) · [Protocol committed before scoring](PROTOCOL.md) · [Scene materials and frozen answers](SESSION.md) · [Every phase and link](../../results/pov/phase_manifest.tsv)

## Inputs

| Local name | Original source | SHA-256 |
| --- | --- | --- |
| DATA _Phenomenological_control.zip | [Lush et al., OSF](https://osf.io/download/q39kw/) | ba36eb56a6521d6f471fd32ee88a7d86cf01cd351ec8c783493383de82767e55 |
| zhang.zip | [Zhang and Wamsley, DREAM release](https://ndownloader.figshare.com/files/39504757) | 00b17e29bd1776a4b77fa978b018a21969b3ad588fd76b0a15998126ef90b64c |
| oudiette.zip | [Oudiette/Lacaux, DREAM release](https://ndownloader.figshare.com/files/39472774) | 238450b2ad7653d6b82ab2b30ae0f3a150dde75ec4fbbded93b5fee99e58a0e6 |
| gpt_oss/torch/model.py | [OpenAI gpt-oss, revision 277020131d524f06bed5f66b694a92ed7f6e5224](https://github.com/openai/gpt-oss/tree/277020131d524f06bed5f66b694a92ed7f6e5224) | 319ba3c6e4d827eb3115fe4838942af448376b513c02cea4b6b471bf6c21a346 |

The human source archives are available from the research teams. The code reads numeric data and EEG, uses original report codes, and publishes derived measurements with no participant identifiers, case IDs, narratives, or waveforms. Within each data block the phase numbering follows deterministic digest order on the source records. The published figure uses only scored episodes.

## Numerical reproduction

Use Python 3.12, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, scikit-learn 1.8.0, Matplotlib 3.10.8 and PyTorch 2.15.0 CPU for the release environment. Only the attention test requires PyTorch. The original assistant responses are fixed observations; replaying them with the released seed and the two scorers is deterministic. From the UAD repository root:

```sh
mkdir -p ../pov-input ../pov-reproduction/results/pov
curl -fL https://osf.io/download/q39kw/ -o '../pov-input/DATA _Phenomenological_control.zip'
curl -fL https://ndownloader.figshare.com/files/39504757 -o ../pov-input/zhang.zip
curl -fL https://ndownloader.figshare.com/files/39472774 -o ../pov-input/oudiette.zip
git clone https://github.com/openai/gpt-oss.git ../gpt-oss-pov
git -C ../gpt-oss-pov checkout 277020131d524f06bed5f66b694a92ed7f6e5224
cp results/pov/scene_seed.txt results/pov/scenes.tsv results/pov/session_answers.tsv ../pov-reproduction/results/pov/
OPENBLAS_NUM_THREADS=1 python reproducibility/pov/analyze_humans.py ../pov-input ../pov-reproduction/results/pov
python reproducibility/pov/analyze_code.py ../gpt-oss-pov ../pov-reproduction/results/pov
python reproducibility/pov/reports.py ../pov-reproduction
python reproducibility/pov/figure.py ../pov-reproduction/results/pov
python reproducibility/pov/check.py ../pov-reproduction --sources ../pov-input
diff -qr results/pov ../pov-reproduction/results/pov
diff -qr notes/pov ../pov-reproduction/notes/pov
```

The standard-library checker can verify the tracked release without installing analysis dependencies or obtaining the human files: run `python reproducibility/pov/check.py`. Adding `--sources ../pov-input` independently re-reads the raw interview codes and group membership from both original EEG ZIP archives, reconstructs all 24 cohort-level scoring rows from all 3,324 saved forecast pairs, and recounts the ownership changes from the raw CSV. Versions, CPU math libraries and graphics fonts may cause small numerical or image differences on another machine.

## Which comparisons the code makes

- **Rating geometry.** S1 describes the reported location of touch and S3 the ownership item. Each ordinal scale is treated as evenly spaced. Both are transformed by (rating + 3)/6. The shortest angular distance from endpoint Q to the circle preserving the baseline value k of ua+vb equals the absolute difference of the endpoint and circle latitudes about the normal (u,v,k). Native model scoring gives each observer and rating equal weight. A shift can hit a rating boundary when predictions are clipped. [Source method](https://doi.org/10.1038/s41467-020-18591-6)
- **EEG and report coding.** Power fractions come from 10–30 seconds before the recorded awakening, with a common A2 reference for the scalp channels. An eye channel and stage indicators form the simple model. Features are scaled using training-only, person-weighted means and standard deviations. The two products are standardized O1 slow × C3 slow and O1 alpha × C3 alpha, added to the additive specification. Training weights give each person's valid episodes equal total weight, rescaled to the number of training episodes. The binary or multinomial logistic model only places probability on classes seen in training. Missing responses are predicted but unscored. An N2 analysis restricts scoring, retaining the broad-stage fit. Intervals resample paired per-person differences 10,000 times with a fixed seed and treat the predictions as fixed. [Raw waveform preparation](../prepare_perspective_eeg.py) · [Original label check](../../notes/PHASE_129_SLEEP_LABEL_AUDIT.md)
- **Reference function.** The runner verifies the upstream source digest and selects the original function definition from its Python syntax tree. PyTorch executes it unchanged in float64. The function uses an attention sink with a logit of zero in our design; it contributes to the denominator only. In the short window, the current and immediately preceding token are visible. Replacing the value at exactly lag two tests that boundary. The standard-library verification independently constructs the denominator from the visible positions and the sink. No trained language model weights are required.
- **Assistant and programs.** Each row of a world scene specifies two positions, two cardinal headings, and one target. The assistant saw the prompts and method in one untimed session and answered before scoring. The transform projects the target displacement onto rightward and forward axes. A separate cardinal-case implementation checks it. The lookup control keys on the full scene geometry and observer and abstains on unseen geometry. [Frozen answers](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/24b101760bf6209abb72b8c0bf21101d9c63478d)

[Per-model EEG forecasts](../../results/pov/sleep_forecasts.tsv) · [Person-weighted interval calculations](../../results/pov/sleep_intervals.tsv) · [Code controls](../../results/pov/code_summary.json)
