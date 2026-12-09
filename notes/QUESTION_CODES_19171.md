# Phase 19171 · How many readings prove that one answer is impossible?

Two salt-water snapshots may look alike until we ask which particular chloride came back. Two trial records may agree on a stimulus and differ on what the participant saw. This phase turns that distinction into a general mathematical problem. Specify the reader's questions, allowed errors and future actions. How many records can receive the same label while every requested answer stays valid? A record can be a measured direction, a trial, a manufacturing measurement or a musical score.

The candidate gives a concrete result about shape. **At ±120° on a circle, six readings always suffice to certify a conflict when there is one. On the surface of a sphere at the same ±120°, no fixed number suffices.** One explicit finite spherical example requires at least 405 readings to expose the incompatibility. The proof allows that number to grow arbitrarily. What changes is the actual geometry of the admissible answers. Renaming or replotting the same readings preserves compatibility if the acceptable sets are mapped faithfully. [General equation and circular proof](QUESTION_CODES_THEORY.md) · [Sharp regimes for equal spherical caps](QUESTION_CODES_SPHERE.md)

![Circular readings each allow an arc of plus or minus 60 degrees. Pairs share different endpoints, but no point lies in all three arcs.](../results/question_codes/three_angles.png)

## How much compression do the questions permit?

The following are retrospective readout tests. Each row first asks for one measurement within the stated tolerance. A second question also requires an exact label. Each reported minimum comes with a decoder, a check on every record and a matching lower bound from disjoint intervals. Tolerances are study choices. They are not scientific measurement-error estimates or diagnostic guidelines.

| Records | Measurement and tolerance | Additional exact question | Rows | Minimum codes for measurement | Minimum codes for both |
|---|---|---|---:|---:|---:|
| Dissolved sodium | Nearest chloride distance, ±0.25 Å | Did the named chloride later make contact? | 500 | 7 | 12 |
| Visual perception | Previously fitted peer probability, ±0.02 | What did the participant report seeing? | 500 | 4 | 8 |
| Plant growth | Recorded dry weight, ±0.1 | Which treatment group? | 30 | 12 | 16 |
| Textile engineering | Yarn breaks, ±2 | Which wool type? | 54 | 9 | 14 |
| Music scholarship | Movement length, ±4 measure counts | What key did the annotator assign? | 70 | 32 | 66 |
| Published diagnostic study | Mean nuclear radius in source units, ±0.5 | Which diagnostic label was recorded? | 569 | 19 | 26 |

These 1,723 scientific and scholarly records test whether a declared answer survives compression. The encoder can see the recorded category. Successful decoding therefore supplies no evidence of successful prediction, diagnosis or explanation. Compact label counts exclude the shared decoder and do not measure file compression. [Scores, including zero and doubled tolerances](../results/question_codes/static_scores.tsv) · [Decoder values and lower-bound witnesses](../results/question_codes/primary_decoders.tsv.gz) · [All primary code assignments and errors](../results/question_codes/primary_assignments.tsv.gz)

The source domains span examples across the six broad OECD fields of research and development. The earlier UAD survey considered the 63 top-level areas of the Mathematics Subject Classification. These classifications organize fields. They do not contain all scientific data, theories, unpublished work or proofs. [OECD fields in the UNESCO glossary](https://databrowser.uis.unesco.org/resources/glossary/2442) · [MSC2020](https://msc2020.org/) · [UAD scope map](COMPRESSION_MATH_SURVEY.md)

**Public project coverage.** We read and hashed every Git-tracked file in the public pre-study revision, 2,924 paths and 41,710,786 bytes including 750 result files. For the generic question “what is this file's length within 256 bytes?”, all 2,924 paths required 132 distinct labels. Also requiring the exact suffix raised the minimum to 226. In the results subtree the corresponding counts were 119 and 159. This tests file-level questions across the entire corpus. The scientific comparisons above use named tables with defined measurement semantics. Private correspondence and missing historical records are outside the public snapshot. [Manifest with paths, content hashes and byte statistics](../results/question_codes/public_file_manifest.tsv.gz) · [Snapshot](https://github.com/DioExodus99/unbounded-aspect-dynamics/tree/be0e59a5ca4c3ba1a18ffc41ab533a370ee27ec6)

## Push the question through time

In the salt-water trajectory we followed 20 sodium ions across 201 saved times. Each record says whether any chloride lay within 3.48 Å. Advancing moves to the next saved frame for that sodium. We separately ordered 500 human reports by original trial number within each participant. Advancing there means the next **archived** report, sometimes many experimental trials later. Each system has one shared end state with its own answer.

| Readout horizon | Sodium contact records (4,021 states including end) | Human visibility records (501 states including end) |
|---|---:|---:|
| Present only | 3 | 3 |
| Present and next | 7 | 7 |
| Present through 4 steps | 57 | 58 |
| Present through 8 steps | 456 | 343 |
| Every remaining recorded step | 3,957 | 435 |

These are certified minimum numbers of exact codes for those retrospective tasks. For the sodium archive, no additional distinctions appeared after depth 40. For the human archive the corresponding depth was 15. A second computation compared every complete remaining sequence, including when it ended. Broadening the questions largely erased the available compression. One pair of sodium checkpoints agreed for 33 answers starting at the present, then disagreed 33 steps later. [Counts at every horizon](../results/question_codes/temporal_codes.tsv) · [Specific records and first disagreement](../results/question_codes/first_disagreements.tsv)

## Challenge the model at its boundaries

- **Exhaustive finite test.** We checked all 19,683 labeled systems with three states, two deterministic actions and one nonempty interval-valued answer on a binary alphabet. Backward failure propagation agreed with forward search on every nonempty state group, for words of any length. In 10,935 systems one code sufficed, 4,056 needed two and 4,692 needed three. In a separate hidden-branch example no code works at all, because the same starting record can yield contradictory answers after an unobserved transition. [Stress checks](../results/question_codes/stress.tsv)
- **Circle versus sphere.** The circular proof has a sharp closed formula at every fixed tolerance. On the full two-sphere, the corresponding sharp maximum conflict size is three at small positive tolerances, four from about 70.53° to below 90°, six at 90° exactly, and unbounded above 90° and below 180°. These are worst cases over allowed measurement configurations. We give proofs and finite constructions. [Circle checks](../results/question_codes/fixed_angle_bounds.tsv) · [Sphere checks](../results/question_codes/sphere_checks.tsv) · [Large equal-cap witnesses](../results/question_codes/sphere_large_witnesses.tsv)
- **Actual pump angles.** The 1,000 earlier rotation readings ranged from 1.992083° to 50.223054°. Five codes sufficed at ±5°, three at ±10°, two at ±20°, and one at ±25°. One code becomes possible at exactly ±24.1154855°, the radius of the smallest arc enclosing these data. Those readings do not exhibit the constructed full-sphere obstruction. [Pump checks](../results/question_codes/pump_angle_codes.tsv)

## What has been achieved?

This supplies a general candidate for reasoning about **which answers survive a change of representation**, with proofs, explicit cases that defeat it, an algorithm for finite histories and tests on data beyond UAD. It does not synthesize every fact ever learned or establish a new branch of mathematics. Close prior work includes functional compression under maximal distortion, classical intersection theorems and finite-state distinguishability. A claim of mathematical priority would require a separate literature comparison and expert scrutiny of the proofs. Nothing in these tests measures an ion's experience or a mechanism of consciousness. [Prior functional coding work](https://arxiv.org/abs/2204.02586) · [Eight perspective questions](../reproducibility/question_codes/QUESTIONS.md) · [Reproduction and source credits](../reproducibility/question_codes/README.md)
