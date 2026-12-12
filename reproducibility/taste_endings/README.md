# Reproduce the beginning and finish comparisons

[Study and decisions](../../results/taste_branches/endings/README.md) · [Analysis plan](PLAN.md) · [Phase directory](../../phases/README.md)

The 500 report cases come from the same 149 consumers previously analyzed. The 500 modeled cases are deterministic. Five related questions per case produce 5,000 records. The 20,000 numerical checks reuse the underlying cases. These counts give the size of the analysis, not statistical replication.

## Replay

Use Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0 and openpyxl 3.1.5. Plotting uses Matplotlib 3.10.8. From [Michel Visalli and Noëlle Béno, Mendeley Data v1](https://doi.org/10.17632/3j6h7mrxnf.1), CC BY 4.0, obtain data.xlsx. SHA-256 must be `446e267f41bbd794556db39026d3776c5757144ebbe6604e58a04d69b9bf9fe3`. UAD publishes derived counts and analyses. [Béno, Nicolle and Visalli describe collection](https://doi.org/10.1016/j.dib.2023.109271). Start in the repository root.

```sh
out=/tmp/uad-endings
python -B reproducibility/taste_endings/study.py /path/to/data.xlsx "$out"
python -B reproducibility/taste_endings/verify.py /path/to/data.xlsx "$out"
python -B reproducibility/taste_endings/read.py --directory "$out/results/taste_branches/endings"
python -B reproducibility/taste_endings/figure.py "$out/results/taste_branches/endings"
python -B reproducibility/taste_endings/read.py 92461
python -B reproducibility/taste_endings/read.py 94217
```

The last two commands read the published files. Any number from 90205 to 95204 prints a card with its parent, opening condition, Who, What, Where, Why, When, How, If and Can, the four checks, a conclusion and the next question or stopping condition. Each group of five has different opening words. The TSV files use ascending phase numbers. Match the root column to [cases.json](../../results/taste_branches/endings/cases.json). Each table is ordered −1, 0, +1 for both rows (beginning) and columns (later). A − B is the difference between the two estimates named in the row. The recipe direction X or Y itself is higher-numbered recipe minus lower-numbered recipe.

## What the four checks mean

Checks 1 and 2 are the left estimate A and the right comparator B. Each appears in the row's unit. Checks 3 and 4 are sensitivity calculations on A − B. For records they give the minimum and maximum after deleting a single person, including refitting all predictions. For models they shift the scoring clock a quarter bin earlier or later at fixed delivery and persistence. Deletion ranges are sensitivity diagnostics.

The original [period extraction](../taste_repeats/data.py) defines three recall thresholds and the two live rules. Live labels must occupy at least 20% of the person's corresponding third from first click to stop. The physical ten-second pump windows and subjective periods have different origins. A zero in a contrast merges two positive with two negative selections. Sixteen report cases have no variation across people at the start and seven have none later. The lookup flags these cases. Regularization can change error even in nearly constant cases.

Each score for a held-out person uses counts after removing that person. For each category j, let p(j) = (n(j)+1)/(n+3). With later response y available use q(j) = (n(j,y)+4p(j))/(n(y)+4). Average the squared distances to one-hot starting responses. A positive baseline loss minus conditional loss favors q. Training samples overlap. The cross-person product compares every ordered pair of distinct people, with denominator n(n−1). No threshold search or significance ranking is applied.

For the simulated comparison, the unit is one baseline concentration multiplied by one equal-duration bin. The same fixed flow makes these areas proportional to delivered amount. [The plan](PLAN.md) defines the four schedules, causal filter, integration limits, sensitivity settings and illustrative logistic conversion. The finite-horizon gap is checked against the geometric tail. A clock offset is an analysis decision applied to the trace. It does not modify the programmed input.

## UAD chart and verification

For each pair a,b in its stated units use the direct stereographic chart with d = 1+a²+b². The point is (2a/d, 2b/d, (d−2)/d). Decode with (x/(1−z), y/(1−z)). All 5,000 answers retained order within 10⁻¹³ tie tolerance. Maximum absolute reconstruction or squared-unit-length error was below 9 × 10⁻¹⁶. This coordinate change tied the conventional calculation. It cannot reconstruct pooled-away joint answers or provide a predictive gain on its own. Numerical display zeros smaller than 10⁻¹³ in the estimates are treated as ties at the stated precision.

The verifier uses the independent openpyxl reconstruction in [taste recognition](../taste_recognition/verify.py) and [physical inventory](../taste_redistribution/verify.py), enumerates distinct-person pairings, builds held-out training masks and tests deletions. Model checks use separate input streams, convolution with a 240-bin kernel and quarter-bin sums in place of the scoring recurrence and integrated edges. All numerical comparisons use 10⁻¹² absolute tolerance. It also checks IDs, parent links within cases, question uniqueness, sphere reconstruction and the 20 browse pages.

For the formal checks use the [Lean 4.19.0 setup](../lean/README.md) and its pinned mathlib. From reproducibility/lean after building UADSphericalDNE, run `lake env lean ../taste_endings/Closure.lean`. All five declarations passed with only propext, Classical.choice and Quot.sound. They formalize identities over the reals. The program and physical assumptions remain outside those proofs.
