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

## Can a pair leave one group together and join a larger group?

In the 23 selected reunions above, only two pairs first reunited in a group larger than the one just before their split. Both pairs separated into single ions. We therefore asked a different question across **all 2,001 snapshots** of the same salt-water simulation, including events outside that selection.

We tracked sets of atom IDs. A fragment is a group of at least two ions that formed a proper subset of one group at the preceding snapshot. We followed each fragment until its membership first changed. For a match, all fragment members had to join exactly one pre-existing group that was larger than the fragment and contained no members of its original group.

Of **511 departures**, 284 fragments split at the next membership change, 142 expanded with at least one former partner present, 84 expanded with entirely new partners, and one remained unchanged at the end. **Three** of the 84 met the full rule. All three fragments were pairs.

| First frame apart → joined (ps from file start) | Pair IDs | Original size | Receiving group IDs just before joining | Combined size |
|---|---|---:|---|---:|
| 812 → 818 | 686, 699 | 7 | 670, 690, 704 | 5 |
| 838 → 839 | 679, 688 | 3 | 670, 686, 699, 704 | 6 |
| 847 → 854 | 681, 694 | 3 | 670, 686, 688, 699 | 6 |

The receiving group was larger than the traveling pair in each case. Only the last two combined groups were larger than the original group. Every receiving group included ion 670, and the first pair appeared in both later receiving groups. These events overlap in one trajectory. They cannot establish a general transfer rate or a special role for ion 670.

The observations show shared group membership at 1 ps intervals. A pair could separate and reunite between samples or connect through another ion. This exploratory check has no neural measurements and no readout of information or subjective experience.

<details>
<summary>Reproduce the fragment counts</summary>

Run from the repository root with the pinned <code>aggregates.txt</code> linked above. The printed columns give the first frame apart, joining frame, original group, fragment and receiving group. Frame zero is simulation step 4,000,000.

```sh
PYTHONPATH=reproducibility/nacl_contacts python -B - /path/to/aggregates.txt <<'PY'
from pathlib import Path
from collections import defaultdict, Counter
from hashlib import sha256
from inputs import frames, HASHES
import sys

path = Path(sys.argv[1])
assert sha256(path.read_bytes()).hexdigest() == HASHES["aggregates.txt"]
groups = []
for step, _, data in frames(path):
    assert step == 4000000 + 1000 * len(groups)
    by_label = defaultdict(set)
    for atom, label in zip(data["id"], data["c_cc2"]):
        by_label[int(label)].add(int(atom))
    groups.append({a: frozenset(s) for s in by_label.values() for a in s})
assert len(groups) == 2001
counts = Counter()
for i in range(1, len(groups)):
    for part in set(groups[i].values()):
        a = min(part)
        parent = groups[i-1][a]
        if len(part) < 2 or not part < parent:
            continue
        counts["departures"] += 1
        j = i + 1
        while j < len(groups) and groups[j][a] == part:
            j += 1
        if j == len(groups):
            counts["end of file"] += 1
            continue
        dest = groups[j][a]
        if not part < dest:
            counts["split"] += 1
            continue
        added = dest - part
        if added & parent:
            counts["included former partners"] += 1
            continue
        counts["new partners only"] += 1
        if len(dest) > len(parent):
            counts["result larger than parent"] += 1
        if groups[j-1][min(added)] == added and len(added) > len(part):
            counts["one larger host"] += 1
            print(i, j, sorted(parent), sorted(part), sorted(added))
print(counts)
PY
```

</details>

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
