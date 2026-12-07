# Reproducing Phases 248–347

The [Phase 347 synthesis](../notes/PHASE_347_TIMING_AND_EXPERIENCE.md) brings together stimulus timing, cortical interventions, learning and ongoing EEG. Each entry in the [phase index](../PHASE_INDEX.md) links a question, source, calculation and full numerical result.

## Inputs

Create a local input directory and place the following archives in it. Use the filenames shown. The phase scripts verify file checksums before reading source data.

| Study | Inputs |
|---|---|
| Parise and Ernst, temporal order and simultaneity | Extract `elife-90841-fig2-data1.zip`, `elife-90841-fig2-data2.zip`, and `elife-90841-fig3-data1.zip` from the [Europe PMC supplementary bundle](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11753778/supplementaryFiles). Keep the three inner ZIPs intact. They contain original MATLAB tables; the reader extracts each table’s own column names and arrays. |
| Takeshima, perceived timing and motion | The verifier obtains three public trial CSVs automatically. [Versioned file contents and download URLs](timing_sources/2x73g.json) |
| Flanagan et al., counting flashes | The verifier obtains 43 public individual condition-rate workbooks automatically. Twenty-one people have paired lab/online workbooks. [Versioned file contents and download URLs](timing_sources/ew7jm.json) |
| Bajwa et al., sedation EEG | The verifier fetches and checks 91 fixed excerpt/header pairs from [OpenNeuro](https://doi.org/10.18112/openneuro.ds005620.v1.0.0), or reuses the checksummed `segments/` cache from Phases 148–247. The new analysis extracts symbol order and cross-channel dependence from the original samples. |
| Pre-awakening EEG | Download the [Zhang and Wamsley archive](https://doi.org/10.6084/m9.figshare.22226692.v1) as `zhang.zip` and [Oudiette/Lacaux archive](https://doi.org/10.6084/m9.figshare.22210684.v1) as `oudiette.zip`. Keep both original ZIPs intact. |
| Magnotti et al., effects of repeated exposure | Save the authors’ [rendered aggregate analysis](https://zenodo.org/api/records/10689633/files/full_results.html/content) as `derived_learning.html`. The verifier reads the numerical tables in the archived output. |
| Published speech and cortical perturbation experiments | The scripts transcribe published condition means, fitted endpoints or test statistics. Each phase cites its source. No participant-level inference is reconstructed from group means. |

## Run

From the repository root with Python 3.12, use

```sh
python -m pip install numpy==2.3.5 pandas==2.2.3 scipy==1.17.0 scikit-learn==1.8.0 openpyxl==3.1.5 lxml==6.1.1
OPENBLAS_NUM_THREADS=1 python reproducibility/verify_timing_series.py /path/to/inputs
```

The verifier regenerates both derived EEG files before checking all 100 outputs. Every phase also has its own executable entry point, which accepts the same directory. The two EEG studies use different montages. The analysis uses common-average-referenced O1/F3 in the sedation study and the archived/reconstructed A2-referenced O1/Fp1 pair in the dream studies. It compares two five-second segments per recording after resampling to 100 Hz, with fixed seed Fourier and shift controls. The new EEG measures describe spontaneous activity. Perturbational complexity is a different measurement.

## Read the estimates

Unless a note specifies a different approach, intervals are descriptive percentile bootstraps over people. Several comparisons reuse people and trials. The training folds overlap; the intervals do not account for the entire model-fitting process or multiple comparisons. A positive Brier gain means a lower mean squared probability error on held-out observations. A successful rerun verifies the calculation; a new independent sample is needed to replicate the empirical finding.
