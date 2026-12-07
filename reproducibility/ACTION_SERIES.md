# Reproducing Phases 148–247

This series tests Joe Lewis’s suggestion that consciousness could be “synergy in action.” It compares controlled changes in what people report, neural measures during sleep and anesthesia, and mathematical examples where an interaction measures different phenomena. The source of each claim and the competing interpretations are recorded in its [phase note](../PHASE_INDEX.md). The [Phase 247 synthesis](../notes/PHASE_247_SYNERGY_IN_ACTION.md) links the main results.

## Inputs and entry point

Use Python 3.12. Place the files listed below in one local input directory. The verifier also fetches the checksummed OpenNeuro EEG excerpts and Figshare speech response logs into that directory. Only aggregate results are deposited here.

| Phases | Data and preparation |
|---|---|
| 149–160 | Save the [Nartker et al. archive](https://osf.io/download/9q34z/) as `Data Archive.zip`. The code reads the critical trial and checks the source checksum before applying each experiment’s documented exclusions. |
| 161–172 | Save the Confidence Database files [data_Gherman_2018.csv](https://osf.io/download/ky523/), [data_Faivre_2018_JN.csv](https://osf.io/download/g7543/), and [data_Adler_2018_Expt1.csv](https://osf.io/download/2pqdc/) under those exact names. |
| 173–186 | [Bajwa et al., OpenNeuro ds005620 v1.0.0](https://doi.org/10.18112/openneuro.ds005620.v1.0.0). The verifier fetches 91 original headers and fixed, twelve-second binary EEG excerpts. File paths, byte ranges and SHA-256 values are deposited in the [manifest](action_sources/sedation_segments.json). The processing script rebuilds the feature table before scoring. These recordings have state labels. The analysis does not infer a dream label from a file name or attempt number. |
| 187–197 | Save the [Zhang and Wamsley archive](https://doi.org/10.6084/m9.figshare.22226692.v1) as `zhang.zip` and [Oudiette/Lacaux archive](https://doi.org/10.6084/m9.figshare.22210684.v1) as `oudiette.zip`. The verifier rebuilds the EEG features from the original archives. |
| 198–207, 238–239 | From the [Europe PMC supplementary bundle for Luppi et al.](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11257694/supplementaryFiles) extract `elife-88173-fig2-data1.xlsx`, `elife-88173-fig4-data1.xlsx`, and `elife-88173-fig5-data1.xlsx` directly into the input directory. These are author-derived group maps. |
| 208–217 | Published figures, model comparisons and analysis denominators from the [Cogitate Consortium](https://doi.org/10.1038/s41586-025-08888-1). Each script contains its source quantities. |
| 228–237 | The [speech log manifest](action_sources/speech_files.json) inventories the original files from [experiment 1](https://doi.org/10.6084/m9.figshare.11868150.v1) and [experiment 2](https://doi.org/10.6084/m9.figshare.11868357.v1). The loader verifies all 179 checksums, selects complete runs of every block, and retains 19 and 9 listeners. Experiment 2 enrolled 12. Comparisons using incomplete blocks could differ. |
| 148, 218–227, 240–247 | Exact model examples, sensitivity analyses, a proposed timing experiment, and synthesis. These use the source inputs above, published counts transcribed in the scripts, or explicitly illustrative probabilities. |

From the repository root run

```sh
python -m pip install numpy==2.3.5 pandas==2.2.3 scipy==1.17.0 scikit-learn==1.8.0 openpyxl==3.1.5
OPENBLAS_NUM_THREADS=1 python reproducibility/verify_action_series.py /path/to/inputs
```

Each phase can also be run separately with its Python file and the input directory. Numerical comparisons use the floating-point tolerances in the verifier. For individual EEG phases, prepare the sedation excerpts with `prepare_action_sedation.py` or the two dream archives with `prepare_perspective_eeg.py` first. An interrupted source download can be retried by rerunning the verifier.

## What replication would mean

The 100 records are separate checks. Many reuse the same people, EEG recordings or group maps. Intervals generally resample people, or use Wilson intervals for Bernoulli proportions where specified. They are descriptive for this exploratory series. Fold overlap, multiple comparisons, missing reports and instrument differences affect inference. Rerunning the software reproduces its numerical outputs. New observations would be needed to replicate the biological findings.
