# When can a hidden pump cycle run downhill overall?

An outside observer could see the same sodium flow, potassium flow and net charge even as ATP use changes. The example uses two alternative combinations of pump and leak rates at one operating point. The rates are synthetic. The gradients and available ATP work come from the project’s 768-case mathematical grid.

## A physical restriction on the alternatives

Take voltage V in volts, inside minus outside. Let the sodium ratio be outside over inside, and the potassium ratio inside over outside. With ideal activities approximated by concentrations, use the single-ion Nernst potentials

    E_Na =  RT ln(Na ratio) / F
    E_K  = −RT ln(K ratio) / F

The free energy released per mole of inward sodium is dN = F(E_Na − V). For outward potassium it is dK = F(V − E_K). With F in C/mol these give J/mol. Divide by 1,000 for kJ/mol. A passive, uncoupled pathway with a positive mean flow in the proposed direction requires a positive drop. This concerns the average flow. Individual reverse molecular steps can occur. An absent conductance can give zero flow even with a favorable drop.

A conventional forward cycle uses one ATP to move three Na outward and two K inward. Its reversible transport cost is W = 3dN + 2dK in matched units. If the positive available ATP work is G, the model requires G − W > 0 for net forward activity. The sign alone gives no rate.

[The independent calculation](audit.py) reconstructs all 768 loads, margins, feasibility labels, normalized sphere coordinates and angles from the original model settings. It also checks the passive directions. [Full rows](conditions.csv) · [Four counts](summary.csv)

| Forward margin | Passive K outward downhill | K outward uphill | Total |
|---|---:|---:|---:|
| Positive | 398 | 109 | 507 |
| Nonpositive | 210 | 51 | 261 |
| Total | 608 | 160 | 768 |

Inward Na is downhill throughout. In 109 of the 507 rows compatible with positive forward pump flux, K would have to move uphill to leak outward. Those rows still permit the forward pump. They rule out a simultaneous positive outward K leak driven only by its own gradient. The rows are a designed grid, so the proportions carry no biological prevalence claim.

## Same net flow, different power

In phase 9140, T = 310.15 K, Na ratio = 12, K ratio = 32 and V = −70 mV. In kJ/mol, dN = 13.161878 and dK = 2.183226. The pump load is 43.852086 and the available ATP work is 50 per mole of cycles. Let c be the cycle rate, n the inward sodium leak and k the outward potassium leak, all in fmol/s. The observer sees Na outward a = 3c − n = 9 and K inward b = 2c − k = 4. One fmol/s times one kJ/mol gives one pW.

| Rate or power | Case A | Case B |
|---|---:|---:|
| Cycles in fmol/s | 8 | 13 |
| Inward sodium leak in fmol/s | 15 | 30 |
| Outward potassium leak in fmol/s | 12 | 22 |
| Net outward ionic current in pA | 482.427 | 482.427 |
| Pump-only outward current in pA | 771.883 | 1,254.309 |
| Chemical input cG in pW | 400.000 | 650.000 |
| Gross electrochemical transfer cW in pW | 350.817 | 570.077 |
| Pump free-energy loss c(G−W) in pW | 49.183 | 79.923 |
| Passive free-energy drop n dN + k dK in pW | 223.627 | 442.887 |
| Net electrochemical transport a dN + b dK in pW | 127.190 | 127.190 |
| Combined free-energy loss in pW | 272.810 | 522.810 |

The net current is F(a−b) with rates converted to mol/s. It adds no independent information in this two-ion model. An ideal isolated current from the forward pump would differ. The [power balance](power.csv) shows where 250 pW of additional chemical input goes. At fixed gradients the net transfer stays constant. The extra pump and passive losses sum to 250 pW. This accounts for free energy without assuming that a heat sensor records all of it.

These are aggregate rates across an unspecified membrane area. Treat the gradients and voltage as fixed over a short window or maintained by external reservoirs. A closed cell with nonzero net current would change voltage. A voltage clamp can exchange electrical work with the system. The two cases allow different leak conductances. Real membranes may have other transporters, changing activities, other mobile charges, voltage-dependent rates or incomplete cycles. A whole-cell ATP reading can include unrelated consumption. The [proton-current example](https://pubmed.ncbi.nlm.nih.gov/24688018/) illustrates why a real pump-associated current may contain additional charge. Neither the grid nor these rates observe a person’s experience.

## Replay and provenance

Run `python3 -B audit.py` here. Python 3.10 or newer with its standard library is sufficient. The script checks the SHA-256 of [the supplied input](../inputs/energy.tsv) and regenerates all three CSV files.

- The [UAD table](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/main/results/ion_routes/energy.tsv), [generation method](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/main/reproducibility/ion_routes/physical.py) and [original interpretation](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/main/notes/ION_ROUTES_7056_10055.md) provide the starting cases. The linked branch may evolve. The script pins the exact input bytes by digest.
- [Alberts et al., Molecular Biology of the Cell, chapter 11](https://www.ncbi.nlm.nih.gov/sites/books/NBK26896/) describes the conventional Na/K pump cycle. [OpenStax, Principles of Bioelectricity](https://openstax.org/books/introduction-behavioral-neuroscience/pages/2-3-principles-of-bioelectricity) discusses single-ion equilibrium potentials.
- The sign audit and paired power examples are fresh calculations. They add no new numbered settings or observations.
