# Phase 348 — Do neurons and their energy supply have to peak together?

Joe Lewis suggested that cells and energy have to work in sync for the brain to function. Two meanings give different predictions. A simultaneous-peak prediction says that electrical activity, blood delivery and available cellular fuel should reach their largest responses together. A supply-and-demand prediction allows a neuron to draw down available ATP while production adjusts. ATP is a molecule that transfers energy for cellular work. Independent experiments at nerve terminals found that increased activity stimulated ATP production and that interrupting this response impaired synaptic function. [Rangaraju et al., 2014](https://pubmed.ncbi.nlm.nih.gov/24529383/)

## What happened in the same mice?

Natsubori and colleagues measured an ATP-sensitive fluorescent signal from cortical excitatory neurons, blood flow over the opposite hemisphere, and electrical brain activity. We recalculated differences from their released figure data, giving each of the four animals equal weight. The changes below are in each signal's source-standardized units (z scores). [Study and figures](https://doi.org/10.1038/s42003-020-01215-6)

| Comparison | First measurement | Second measurement | Animals showing both directions |
|---|---:|---:|---:|
| REM sleep minus waking | Neuronal ATP −1.748 | Cerebral blood flow +2.457 | 4 of 4 |
| First 16 seconds of non-REM sleep minus last 16 seconds of waking | Neuronal ATP −0.456 | EEG slow-wave (delta) power +1.324 | 4 of 4 |

The second row compares four 4-second bins on either side of the transition. The source first averaged repeated transitions within each animal. Delta power helps identify non-REM sleep, so that increase partly follows from how the state was selected. The corresponding ATP change is a separate measurement. Blood flow describes delivery, while intracellular ATP concentration reflects the balance of production and use. A drop in the ATP signal alone cannot tell us how much energy the neuron spent.

Under the project's [dual numerical equivalency](PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md), the first comparison reads [−1.748 ∣ +2.457] for ATP and flow. The second reads [−0.456 ∣ +1.324] for ATP and delta power. Each coordinate keeps its own scale. Opposite signs describe paired changes without assigning them a common energy unit.

## How far apart can responses be?

A separate comparison in the same paper used an electrical stimulus with a known onset. In the workbook's 50 Hz condition, the mean calcium signal peaked at 2.63 seconds (6 animal values), blood flow peaked at 3.35 seconds (7), and the ATP signal reached its lowest point at 11.58 seconds (7). The difference between the calcium and ATP group means was about 9 seconds. These are indicator-specific group means. They cannot give a within-animal calcium-to-ATP delay, and sensor dynamics can contribute to the apparent timing.

These results support coordination over time while challenging a requirement for simultaneous peaks. They describe cortical physiology in mice. The measurements did not address whether the animals experienced anything at a particular instant.

## Reproduce

Download and extract Supplementary Data 1, the XLSX workbook in [the authors' supplementary files](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7477120/supplementaryFiles). Using Python 3.11+ with NumPy, pandas and openpyxl installed, run the command from the repository root. The script verifies the workbook hash and matches the animal identifiers across the paired comparisons. Source sheets are Fig.2D–F and Fig.1I.

```sh
python reproducibility/phase348_energy_timing.py /path/to/extracted/files
```

[Calculation](../reproducibility/phase348_energy_timing.py) · [Machine-readable results, including per-animal differences](../results/phase348_energy_timing.json)
