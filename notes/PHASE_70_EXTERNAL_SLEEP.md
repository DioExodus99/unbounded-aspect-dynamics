# Phase 70 — Did the home-trained timing model travel to a sleep laboratory?

I fitted the three Phase 69 models to all eligible home recordings and applied them to a separate cohort from Rome. The laboratory model inputs, transformations and coefficients were fixed from the home study. I reconstructed the same Fp1–O1 lead by subtracting two voltages sharing a reference and measured the same 30 seconds of alpha activity. In the laboratory, people were awakened after stable sleep and completed a diary. The original protocol coded dream recall as 2 and absence of recall as 0. An absent memory cannot establish that an experience never occurred.

Of 65 laboratory subjects, 35 had N2 awakenings. Three eligible EDF entries (DG05, DG41 and DM02) could not be read from the source ZIP, even though the archive matched Figshare's published checksum. Two carried recall labels and one an absence-of-recall label. I excluded them without substituting or reconstructing voltages. The external test therefore contains **32 people**, one recording each, with 18 recall and 14 absence-of-recall reports. Differences in recording equipment, home versus laboratory awakenings and report wording limit transfer.

| Forecast trained at home | External Brier error | External AUC |
|---|---:|---:|
| Home training report rate | 0.2505 | 0.500 |
| Mean log alpha fraction | 0.2468 | 0.579 |
| Mean plus successive-second correlation | 0.2559 | 0.484 |

Adding timing increased error by 0.0091. A paired participant bootstrap (10,000 resamples, seed 70001) gave a 95% percentile interval of −0.0239 to +0.0049 for the reduction in error. This interval treats the home-trained model as fixed and captures uncertainty in the available laboratory sample. The direction matches the home Brier comparison. The interval allows a small improvement as well as a larger worsening.

[Scarpelli and De Gennaro data](https://doi.org/10.6084/m9.figshare.14899506.v1) · [Original study by Marzano and colleagues](https://doi.org/10.1523/JNEUROSCI.0412-11.2011) · [Measurements](../results/phase70_external_sleep.json) · [Transfer and bootstrap code](../reproducibility/phase70_external_sleep.py). Run the script with Dream_YoungAdults.zip after Phase 69, or use the committed Phase 69 feature file.
