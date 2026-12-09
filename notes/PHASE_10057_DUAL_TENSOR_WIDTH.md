# Phase 10057 · An ion site with two numerical readings

Joe Lewis proposed combining UAD’s Dual Numerical Equivalency (DNE) with the geometry in OpenAI’s *Euclidean geometry in the asymptotic spectrum of tensors*. The resulting pair records two ways a sodium site can differ from a reference. One reading measures changes in relative closeness to three protein landmarks. The other measures changes in the sizes of triangles formed with those landmarks. The combined rule identified 21/21 previously examined pump positions. The ordinary distance rule already identified all 21. The clearest additional result was a case where the second reading detected a change that left the first exactly fixed. [Preprint](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026) · [Protocol fixed before the new comparison](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/0a4bf711ed096acc97c27cefd8a50459bc79f00c)

## Seven questions

| Question | Answer in this study |
| --- | --- |
| Who? | The analyst places the origin at a modeled sodium ion and selects a reference site for comparison. |
| What? | The first reading compares ion-to-oxygen distance proportions. The second compares three triangle widths in physical space. |
| Where? | At sites P1–P3 in the transport pocket of the pig sodium–potassium pump. Three side-chain oxygen landmarks come from Glu327, Asn776 and Asp926. |
| Why combine them? | The same three radial distances allow different angles between the landmarks. The second reading can distinguish some such arrangements. |
| When? | Each observation is a deposited structural snapshot. The angular change described below is a constructed control, not an observed movement of the pump. |
| How? | Compute the two disagreements against each possible site. Store both in DNE and choose the candidate closest to perfect agreement. |
| If? | If the combined score cannot beat ordinary distances, can it still separate different kinds of change? It did in the geometry control. Whether that distinction forecasts ion release is untested. |

## From the preprint to pump coordinates

For a one-bit diagonal tensor with three specified positions in Euclidean space, the preprint gives the normalized mean width of their convex hull as half the triangle perimeter. Applying that expression to coordinates is a modeling choice. It gives a length in ångströms. No bit sent by a pump, information-transfer rate, energy consumption or subjective experience was observed. The calculation at three positions can be reproduced with three ordinary distances. [Theorem and original notation](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex)

Let dᵢ be the distance from the modeled sodium ion to the nearest side-chain oxygen of landmark i, and gᵢⱼ the distance between the two selected oxygens. Widths use those additional inter-oxygen separations. Equally near oxygen choices are ordered by name. Store the three pair widths as a vector W and the earlier UAD closeness profile as a unit vector H.

$$
W_{ij}=(d_i+d_j+g_{ij})/2,\qquad
H_i=\frac{1/d_i}{\sqrt{\sum_k 1/d_k^2}}.
$$

For observation x and reference j, the two direct DNE readings form the pair

$$
[a\mid b]=\left[\frac{\angle(H_x,H_j)}{s_H}\;\middle|\;\frac{\lVert W_x-W_j\rVert_2}{s_W}\right].
$$

The unit scales were the medians of the three pairwise reference-site differences in 3WGV chain A, approximately 0.836853 radians and 5.391742 Å. Zero in either reading means agreement for that quantity. Store the pair directly or as the positive-coordinate equivalent [a | 2ᵇ]. For example, sodium 2005 in chain C of 3WGV had the following direct readings. Each row compares that single position with a different template.

| Reference candidate | Relative closeness disagreement a | Triangle width disagreement b |
| --- | ---: | ---: |
| P1 | 0.151 | 0.148 |
| P2 | 0.604 | 0.392 |
| P3 | 1.081 | 1.225 |

Use the original DNE sphere chart on the *decoded* pair. The angular distance from perfect agreement is

$$
S(a,b)=\frac{(2a,2b,a^2+b^2-1)}{1+a^2+b^2},\qquad
\angle(S(a,b),S(0,0))=2\arctan\sqrt{a^2+b^2}.
$$

The angle increases with the ordinary magnitude of the pair, so the two scoring choices must produce identical rankings. Saving a and b individually preserves which part changed. A single combined score discards that distinction. Even the pair summarizes the change: it cannot reconstruct the entire pocket. [Original DNE](PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md) · [Sphere definition](PHASE_1353_SPHERICAL_DNE.md)

## What happened

One copy of 3WGV supplied the three templates. The other seven chain models supplied 21 evaluated coordinates. The three sites in the companion chain of 3WGV, six in 3WGU, six in 4HQJ and six in 8JBK were all identified by each of five methods: raw radial distances, square-root sphere alone, widths alone, ordinary magnitude of the paired readings and the DNE sphere. There were no winning-score ties. The positions had already been evaluated in Phase 10056 and the two chains in a deposition share experimental data. These results check the representation on known shapes. They cannot estimate its advantage on new structures or a biological outcome. [All 72 candidate comparisons](../results/ion_dual_width/candidates.tsv) · [Each prediction](../results/ion_dual_width/predictions.tsv) · [Results by structure](../results/ion_dual_width/summary.tsv) · [Structure provenance](../reproducibility/ion_view/inputs/sources.tsv)

In the constructed example, keep three landmarks each 1 Å from the ion. Widen the angle between the first two from 60° to 120°, keeping their angles to the third at 90°. Their triangle width rises from **1.500 to 1.866 Å** while the other two widths and all radial distances stay fixed. The dual-space disagreement becomes **[0 | 0.067886]**. Doubling the entire layout also leaves the first reading fixed, but doubles all three widths. A rigid rotation plus translation leaves both readings fixed within numerical precision. Ordinary geometry with the same inter-oxygen distances detects these changes as well. [Control outputs](../results/ion_dual_width/controls.tsv) · [Measured features](../results/ion_dual_width/features.tsv) · [Reference scales](../results/ion_dual_width/scales.tsv)

A further test could use time-resolved data to ask whether triangle widths help predict an ion leaving its site after accounting for site, pump state and ordinary geometry. Here the known site was the outcome. No future release event was predicted.

## Reproduce

From the repository root, with Python 3 and NumPy installed, run:

```sh
python -B reproducibility/ion_view/dual_width.py --out /tmp/uad-dual-width-check
diff -ru results/ion_dual_width /tmp/uad-dual-width-check
```

[Analysis script](../reproducibility/ion_view/dual_width.py) · [Input extraction and independent site registration](../reproducibility/ion_view/README.md) · [Phase 10056](PHASE_10056_ION_POINT_OF_VIEW.md)
