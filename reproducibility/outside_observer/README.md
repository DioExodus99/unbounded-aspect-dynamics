# Reproduce the outside-observer series

[Main answer](../../results/outside_observer/README.md) · [All 101 phases](../../phases/outside_observer/README.md) · [Machine-readable collection](../../results/outside_observer/records.json)

The lead question has local index 0. Follow-ups have indices 1 through 100. The public phase ID is 2,609,739,519 plus the local index. Each record includes its question, conclusion, four checks and a limitation. These are units of investigation. Many deliberately use the same data to test different inferences.

## Run the tests

Use a checkout of the repository with Python 3.10 or later. The basic replay uses only the standard library and the archived diagnostic scores. Run from the repository root with assertions enabled.

```sh
python3 -B reproducibility/outside_observer/replay.py
```

The replay checks SHA-256 digests, verifies the archived inputs, runs six calculations in a temporary copy, and checks the outputs against the published records. A separate shortest-path calculation verifies both schedule minima. It also regenerates the seven Markdown pages, the combined JSON and the searchable HTML in memory. The replay does not write to the source tree. Files use UTF-8 with LF line endings. Use a checkout without line-ending conversion for byte comparisons.

| Local questions | Methods and results | Evidence |
|---|---|---|
| Main question | [Memory bound and logical alternatives](central/README.md) | Proof, exhaustive enumeration, synthetic examples |
| 1–20 | [Energy and hidden circulation](pump/README.md) | Archived thermodynamic settings and hypothetical flows |
| 21–40 | [Rotary motor neighborhoods](paths/README.md) | Two previously analyzed simulations |
| 41–60 | [Sensory and report effects](signals/README.md) | Constructed controls with known assumptions |
| 61–80 | [Human reports and choices](people/README.md) | Earlier human behavioral and scalp-recording summaries |
| 81–100 | [Causal and functional perspectives](causal/README.md) | Fully specified finite systems |

See the [input register](inputs/README.md) for provenance. Every chapter has its own run.py and questions.json. The [renderer](render.py) builds the public phase pages and reader. Running it directly rewrites those outputs. The PDF is a typeset reading copy. The JSON and Markdown are the computational record.

## Recompute all paired measurements

The [plan](PLAN.md) and [101 model pairs](registry.json) were [published before scoring](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/a7fbb977c6fbbb3100b9b937b49a524697da29fe). The questions and original analyses came first. Only the supplemental diagnostic has that time ordering.

Install NumPy for the full grid. The implementation uses [integer projections and spherical calculations](grid.py). A [second implementation](check_grid.py) counts arithmetic progressions and checks all 606 triples of correct, wrong and abstained counts. The replay checks the ledger after decompression, so changes to compression alone are immaterial.

```sh
python3 -B reproducibility/outside_observer/replay.py --grid
python3 -B reproducibility/outside_observer/case.py 6900000
```

The second command reads a single example without NumPy. Replace the number with any integer from 0 through 10,099,999. The quotient on dividing by 100,000 gives the local question number, and the remainder gives the position within its grid. Each row of [cases.csv](../../results/outside_observer/cases.csv) stores 100,000 little-endian 16-bit words as compressed bytes with a SHA-256 checksum of the uncompressed bytes. Decode base64, then zlib. The six two-bit fields from least significant upward correspond to clean, ordinary, shared, first, drop and null. Codes 0, 1 and 2 denote A, abstain and B. Both rules gave the same decision for every case.

## Optional supporting study

The [earlier outside-observer calculations](foundation/README.md) provide the energy, time, coding and measurement context. These files keep their original snapshot and count no additional phases. To run their nine scripts as well, install NumPy and SciPy and add `--foundation` to the command above. The original environment used NumPy 2.3.5 and SciPy 1.17.0.

The chapters are retrospective and exploratory. The scripts verify examples, arithmetic and model implications. They cannot establish the correctness of every model assumption. The reporting examples share no person-level linkage to either pump system.
