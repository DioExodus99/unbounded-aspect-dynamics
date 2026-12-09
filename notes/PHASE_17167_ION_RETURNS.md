# Phase 17167 · What happens between an ion’s detachment and return?

An ion moving out of a cluster, losing contact with a pump protein, and crossing a membrane are three different events. A pump can influence an ion’s motion in a cell even when its activity was not recorded. Our public salt-water simulation contains water, sodium and chloride. All of its recorded separations and reunions occurred without a pump in the model. This retrospective event audit revisits the [previous 23 quick cluster reunions](NACL_CONTACTS_17159_17166.md) and the [16 previously identified interruptions of protein contact](PHASE_10058_FORECASTING_ION_CONTACT_LOSS.md). It adds no new simulations.

## Where did each ion go?

We followed the same atom IDs from detection through the first split and first reunion. These 23 events were selected because they split within 10 ps and were together again at the 10 ps snapshot. They comprise 22 distinct sodium–chloride identities. At the first recorded split:

| Membership of the two ions | Events |
|---|---:|
| Each was the only ion in its own cluster | 15 |
| One was alone and the other shared a cluster with other ions | 6 |
| Both were in separate clusters containing other ions | 2 |

Here “alone” means no other ion shared the cluster label. Water is present in the simulation and is outside the cluster labeling rule. In 16 of the 23 cases, the pair first shared a cluster again at the very next 1 ps observation. The other observed gaps ranged from 2 to 8 ps. At the first reunion, 13 clusters contained just those two ions and 10 contained additional ions. The cluster file supplies ion identities and memberships. Water positions and the force acting at the instant of each of these splits are unavailable at those timestamps. These selected returns cannot estimate how frequently all separated pairs return. [Event table](../results/ion_returns/cluster_reunions.tsv) · [Source files](https://github.com/TRI-AMDD/htp_md/tree/4076e9baa8d2da0c9ee250bd2b75daa58d03986a/tests/test_data/nacl_water)

Thermal motion in water lets ions move apart and encounter one another again. The local arrangement of water affects how easily this happens. Independent molecular-dynamics work found that a water molecule coordinating both ions could lower the barrier to separation. This is a candidate physical route for an aqueous ion pair. The cluster labels alone cannot single it out for our 23 cases. [Yonetani, *Journal of Chemical Physics* (2015)](https://doi.org/10.1063/1.4927093)

## What did a known pump record?

Yasuda et al. supplied water-oxygen and protein-oxygen contact histories for an individual tracked release ion in each of two selected simulations of a rotary sodium pump. We retained the Phase 10058 definition of an interruption as three or more consecutive 1 ns samples with zero protein-oxygen contacts. Of 16 interruptions, 14 showed protein contact again before the trajectory ended (2 of 3 in run 5 and 12 of 13 in run 35). One interruption in each run was still in progress at the last sample. Multiple interruptions come from the same ion. The contacts are counted by category, so the receiving residue and whether it was the original binding site remain unknown. [Source study](https://doi.org/10.1038/s42003-026-11442-y) · [All 16 contact sequences](../results/ion_returns/pump_contact_returns.tsv)

| Run 5, one observed return | Nearby water oxygens | Nearby protein oxygens | UAD water/protein angle |
|---|---:|---:|---:|
| 320 ns, last sample before contact loss | 4 | 1 | 60.0° |
| 321 ns, first sample with zero protein contacts | 5 | 0 | 73.2° |
| 326 ns, first sample with protein contact again | 3 | 1 | 56.8° |

The sphere reading is θ = atan2(√(W+0.5), √(P+0.5)), using the earlier project definition, where W and P are the measured oxygen counts. It describes the shift toward a water-dominated neighborhood. It cannot recover an unrecorded protein identity. Water counts rose at first contact loss in 6 of the 16 interruptions, stayed equal in 6 and fell in 4. A one-for-one water replacement is therefore too simple as a general account. The workbook also documents gate rotation during the simulations. These two illustrations do not isolate the force that caused any individual contact loss.

## Can an unrecorded pump explain a return?

In a cell, ion motion by itself leaves several mechanisms possible. A pump can change shape, expose a binding site and change how strongly the site favors binding. An ion can also leave and return through diffusion and local electrostatic interactions. To test a particular pump, compare the ion motion with simultaneous readings of that pump’s state under matched ion gradients and membrane voltage, including an inactive-pump control. A reproducible, state-specific change in return frequency or timing would support involvement. Identifying a transport cycle would also require evidence showing which side of the membrane the ion reached. [Structural evidence for state-dependent ion affinity in a sodium–potassium pump](https://pubmed.ncbi.nlm.nih.gov/37357620/)

| Question | Answer for this audit |
|---|---|
| Who separates and returns? | The same labeled Na and Cl in the cluster file, or the tracked sodium in each pump release series. |
| What counts as detachment? | Different cluster labels in water, or a sustained loss of counted protein oxygens in the pump series. |
| Where do the ions go during a split? | Some become single-ion clusters and others remain in multi-ion groups. The pump counts describe a local neighborhood. |
| Why might detachment occur? | Solvent rearrangements and thermal motion can permit separation. A changing binding-site geometry can affect affinity in a pump. |
| When did contact return? | Sixteen of 23 selected cluster pairs reunited after one sampled ps. The illustrated protein contact resumed five ns after its first zero sample. |
| How does the sphere track a change? | It converts relative water and protein counts into an angle. The raw counts retain how many oxygens were observed. |
| If the pump was never observed, what is identifiable? | The ion's recorded motion and local contacts; a pump identity still requires separate evidence. |
| Can the same site be identified from the pump workbook counts? | The release ion is tracked. The counts do not identify the partner residue at return. |

## Reproduce the event tables

Use the aggregate file from the pinned source above and the [publisher's supplementary workbook](https://static-content.springer.com/esm/art%3A10.1038%2Fs42003-026-11442-y/MediaObjects/42003_2026_11442_MOESM3_ESM.xlsx). The analysis verifies both input hashes and reconstructs the previously reported 23 and 16 events. It uses the same dependencies as the earlier NaCl and ion forecast analyses (NumPy, SciPy, openpyxl and scikit-learn).

```sh
python -B reproducibility/nacl_contacts/returns.py /path/to/aggregates.txt /path/to/workbook.xlsx /tmp/uad-returns
diff -ru results/ion_returns /tmp/uad-returns
```
