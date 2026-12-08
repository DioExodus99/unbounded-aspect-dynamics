# Phase 10056 · An ion-centered view of the sodium pump

Joe Lewis asks whether a pump can designate an ion's point of view. Define the measurable part as the local physical environment at a modeled sodium position. The question about subjective experience has no measured outcome in these structures.

## Seven questions

| Question | Operational meaning |
| --- | --- |
| Who? | Center each observation on one deposited Na⁺ coordinate. The analyst chooses the reference and landmarks. |
| What? | Measure distances to side-chain oxygens of Glu327, Asn776 and Asp926 in the same alpha chain. These are structural landmarks. A measured distance need not be a chemical bond. |
| Where? | Use the three sodium positions within 12 Å of Asp804 Cα in chains A and C of pig sodium–potassium pump entries 3WGV, 3WGU, 4HQJ and 8JBK. |
| Why? | If the pump arranges different neighborhoods around identical species, local geometry may distinguish their positions. This test addresses designation, not the cause of binding. |
| When? | Compare the deposited sodium-bound conformations. Each observation is static. |
| How? | Compare nearest-site predictions from ordinary distances, ordinary normalized weights, the UAD square-root sphere and the original DNE sphere. |
| If? | If the same template fails across structures, report every mismatch. If scaling the geometry leaves both spheres identical, retain an absolute-distance observable. |

## Fixed comparison

Use 3WGV chain A as the only template. Assign operational P1, P2 and P3 in ascending deposited sodium residue number there. These labels make no claim about conventional site names. Establish correspondence separately by least-squares rigid backbone alignment to the template on common Cα atoms in residues 310–340, 760–810 and 910–935. Exclude any such atom within 8 Å of a selected ion in either chain being compared. Assign three sites by minimum total aligned distance over all six bijections. Report the best cost, the gap to second best and the largest aligned ion residual.

For each sodium site take the shortest distance to the specified side-chain oxygen in each of the three residues, giving d in Å. Use nonnegative weights p proportional to 1/d², normalized to sum to one. Ordinary methods compare d or p by Euclidean distance. Compare square-root sphere points H=(√p1,√p2,√p3) by central angle. For the original DNE chart, set a=d1/d3, b=d2/d3 and D=(2a,2b,a²+b²−1)/(1+a²+b²), then compare by central angle. The weights are a geometry convention. Use nearest individual template for each method, without forcing three different predictions. Break an exact tie by template order and flag it. Report the second-best margin.

Score the 21 non-template positions, both by deposition and individually. Report 3WGV C separately as the same deposition, 3WGU as a related companion, and 4HQJ and 8JBK separately. The two chains share an experiment. Controls: apply a common rigid transformation; exchange sodium identifiers while holding coordinates fixed; double all three distances. Give the effect of each control and retain negative results. Structural dimensions and the Na-to-Asp804 distances were inspected for pocket selection before this protocol. No local site-classification outputs were computed before freezing it.
