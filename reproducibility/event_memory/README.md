# Replay the prediction and recollection study

The numerical replay uses Python 3 and its standard library. From the repository root run the following commands.

```sh
python -B reproducibility/event_memory/session.py
python -B reproducibility/event_memory/grid.py
python -B reproducibility/event_memory/verify.py
python -B reproducibility/event_memory/transfer.py
```

The session checker regenerates the masked forms in a temporary directory and checks the seed digest before scoring the previously committed responses. It makes no model requests. The grid generator writes twenty TSV files of 250 phase rows. For each row, the verifier independently enumerates the event, routing, access and two error bits, compares observational distributions and reconstructs the exact rational results. It checks the native pair, difference, spherical inverse and unit norm, phase order, support of the probability laws and uniqueness of the labeled questions. The test of the two rival implementations also covers all 16 matched worlds under sham and actual edits.

For the Lean proofs use the project's existing pinned Lean 4.19.0 environment. From its directory run `lake build UADSphericalDNE`, then `lake env lean ../event_memory/EventMemory.lean`. The two Boolean intervention theorems have no axioms. The real-valued probability identities use standard mathlib axioms. The proof concerns the programmed mechanisms.

The form, responses and supplementary protocol were committed in sequence locally. The first three commits were made with online access paused and later mirrored to GitHub. The GitHub timestamps show when those copies were uploaded. [Design and forms](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/11d82a430e9346220ba3aadbecd7064232047912) · [Predictions](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/2c1a12a8ac70ce26a01080603df37a5e15294349) · [Recollections](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/cfa4d264c8cb64d1cfb6f091fd5ebe5216e7bfbb) · [Supplementary design](TRANSFER.md)

## Score fields

Each row gives the phase, parent setting, five design parameters, question, two native probability-scale components, their signed difference and three exact spherical coordinates. For nodes 1 and 2 a positive difference means higher accuracy for the split policy. In node 3 it means the naive product underestimates joint error. In nodes 4 and 5 it means higher identification accuracy. For the hidden-route condition the evaluator cannot interpret the bin without knowing how that episode was wired. The acting program always knows the route. All exact probabilities derive from the stated assumptions. [Results and limitations](../../results/assistant_comparison/event_memory/README.md)
