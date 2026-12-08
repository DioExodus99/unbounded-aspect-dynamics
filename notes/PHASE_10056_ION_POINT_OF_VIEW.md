# Phase 10056 · What changes when the measurement starts at the ion?

Joe Lewis proposed using membrane pumps to designate the point of view of an ion. One part can be measured directly from a structural model. Put the origin at a sodium position and ask which parts of the pump are nearby. Three positions occupied by the same chemical species had consistently different surroundings. A single pump supplied the three reference profiles. All four methods recovered **21 of 21** site labels on the remaining positions, including **18 of 18** from the other three deposited structures. A second question concerns whether anything feels those surroundings. These data contain no measurement of subjective experience in an ion, the pump, a person or an AI.

## Seven questions, applied to all three sites

| Question | P1 | P2 | P3 |
| --- | --- | --- | --- |
| **Who defines the view?** | The analyst centers it on Na⁺ 2005 in reference chain A. | Center on Na⁺ 2006 in the same chain. | Center on Na⁺ 2007 in the same chain. |
| **What is closest?** | Of the three landmarks, a Glu327 oxygen was closest in all eight chain models. | An Asn776 oxygen was closest in all eight. | An Asp926 oxygen was closest in all eight. |
| **Where is it?** | 2.38–3.33 Å from the Glu327 landmark across the models. | 2.41–3.14 Å from Asn776. | 2.35–4.20 Å from Asp926. |
| **Why can we distinguish it?** | Glu327 carries 74% of the normalized landmark weight in the template. | Asn776 carries 76%. | Asp926 carries 80%. |
| **When does this apply?** | In the deposited sodium-bound snapshots. An individual ion's arrival time is unknown. | The same snapshots establish a local environment at P2. Its residence time is unknown. | The same snapshots establish a local environment at P3. The exit time and next destination are unknown. |
| **How does the UAD sphere represent it?** | The template square-root point is (0.861, 0.470, 0.195). | (0.396, 0.872, 0.286), approximately 36.2° from P1 in profile space. | (0.287, 0.344, 0.894), approximately 54.3° from P1. |
| **If we change the structure, does it transfer?** | All four methods matched the registered P1 position in 7/7 other chain models. | All four recovered P2 in 7/7. | All four recovered P3 in 7/7, including the model with a 4.20 Å nearest selected landmark. |

P1–P3 designate **locations** defined by the reference coordinates. The identifiers 2005–2007 belong to that particular deposition. Aster and Birch designated **source families** in a previous simulation. An ion's site, chemical species and source history are different questions. The word “closest” above always refers to the three selected landmark residues. Other nearby atoms, solvent, disordered groups and chemical interactions are outside this signature. [Earlier source-family study](ION_ROUTES_7056_10055.md)

## Structures and results

The template was chain A of 3WGV. Three Na⁺ positions per alpha chain were within 12 Å of the Asp804 backbone Cα. All 30 deposited sodium positions in the eight alpha chains are accounted for in the selection table, including six outside the specified pocket. Each model's Cα backbone was aligned to the template using 81–84 atoms more than 8 Å from every selected sodium in both structures. Of the six assignments, the best by summed ion displacement was ahead of the runner-up by at least 6.13 Å among test chains. Individual site displacements reached 2.38 Å. These registered positions are a geometric comparison criterion. They have no independently measured experience labels. [Selection](../results/ion_view/pocket_selection.tsv) · [Alignment](../results/ion_view/alignment.tsv)

| Evaluated coordinates | Nominal resolution | Ordinary distances | Normalized weights | UAD square-root sphere | UAD DNE sphere |
| --- | ---: | ---: | ---: | ---: | ---: |
| 3WGV chain C, same deposition as template | 2.80 Å | 3/3 | 3/3 | 3/3 | 3/3 |
| 3WGU chains A and C, companion structure without oligomycin | 2.80 Å | 6/6 | 6/6 | 6/6 | 6/6 |
| 4HQJ chains A and C, separately published sodium-bound model | 4.30 Å | 6/6 | 6/6 | 6/6 | 6/6 |
| 8JBK chains A and C, E1·3Na⁺ state | 2.80 Å | 6/6 | 6/6 | 6/6 | 6/6 |

Chain copies share the same experimental data and the companion structures are related. Counts describe these structural comparisons. Generalization to other proteins or ion species remains open. At 4.30 Å individual side-chain oxygen and ion coordinates are particularly model-dependent. Distances report geometry of deposited models and their printed precision does not measure experimental accuracy. [3WGV](https://www.rcsb.org/structure/3WGV) · [3WGU](https://www.rcsb.org/structure/3WGU) · [4HQJ](https://www.rcsb.org/structure/4HQJ) · [8JBK](https://www.rcsb.org/structure/8JBK)

## What the equations keep

Let each distance d be the minimum from the sodium coordinate to the selected side-chain oxygen(s), in the order Glu327, Asn776, Asp926. For P1 in the reference, d = (2.818, 5.166, 12.427) Å. Ordinary geometry keeps this scale. The weights and sphere features use only relative distances.

$$p_k=\frac{d_k^{-2}}{\sum_j d_j^{-2}},\qquad H(d)=(\sqrt{p_1},\sqrt{p_2},\sqrt{p_3}).$$

The original DNE sphere uses the same measurements with two ratios:

$$a=d_1/d_3,\quad b=d_2/d_3,\qquad D(a,b)=\frac{(2a,2b,a^2+b^2-1)}{1+a^2+b^2}.$$

Each ordinary model chooses the template with smallest Euclidean distance. Each sphere chooses the smallest central angle. Predictions were individual, allowing two test ions to receive the same label. None tied. Sphere angles describe similarity of landmark profiles. They are distinct from the angle between physical bonds. The inverse-square weights summarize proximity and have no calibration as forces, binding probabilities or occupancy. The sphere supplied an interpretable angle and matched the standard methods' site accuracy. A descriptive check after scoring found that the closest of the three selected landmarks alone distinguished these sites in every model. [Features](../results/ion_view/sites.tsv) · [All predictions and margins](../results/ion_view/predictions.tsv)

A rigid rotation and translation changed every signature by less than 10⁻¹⁰ in its native units. Swapping two Na⁺ identifiers in each chain preserved every designation at its original coordinate. Doubling the three landmark distances gave the **same sphere point** under either formula, while ordinary distance vectors moved by 11.55–14.53 Å in feature space. The swappable labels and scale loss are different limits. One prevents identification of a particular ion through time. The other means a structural signature should carry at least one absolute length alongside its point on the sphere whenever physical scale matters. [Control outputs](../results/ion_view/controls.tsv)

## What a stronger test would measure

Can a site's present neighborhood predict what happens there next? Use time-resolved trajectories, keep repeated frames from each trajectory together, and compare a baseline that knows site and pump state with models that also know absolute distances or spherical profiles. Score an outcome such as whether sodium exits within a prespecified time window on held-out trajectories. If the sphere adds predictive power, the local environment would tell us more about transport dynamics. A claim about experience would still need its own observable and an alternative explanation the experiment could distinguish.

[Protocol frozen before scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/541e9d1e62f6a4960380ced7e4cbf0385a092d10) · [Reproduction instructions](../reproducibility/ion_view/README.md)
