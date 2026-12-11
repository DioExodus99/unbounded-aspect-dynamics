# Can a retained state support a new prediction after the event is gone?

This is an unnumbered UAD pilot following phase 90,204. In the previous assistant test, the original event and the earlier answer remained in the conversation. Here we trained three small recurrent networks on an event-retention task and controlled exactly what reached the decoder.

A sun or moon event was followed by a string of irrelevant symbols. After the network read the string, the encoder passed eight numbers to a separate decoder process. The decoder received its trained readouts and a routing rule that said which bin belonged to each symbol. Its input contained no earlier answer, episode ID, event or sequence of symbols. It returned its estimate of the original event and the bin. Both decisions were made from the transmitted state. Each set of readouts had been explicitly trained on both routing rules and on reporting the event.

| State supplied to the decoder | Original symbol correct | Bin correct |
|---|---:|---:|
| Intact | 576/576 | 576/576 |
| Same state after a save and reload | 576/576 | 576/576 |
| State from the opposite event with identical intervening symbols | 0/576 | 0/576 |
| All eight numbers set to zero | 288/576 | 288/576 |

Each of the three training seeds produced these counts on the same 576 balanced cases. Swapping reversed **both** answers on every case. The intervention changed the entire retained state, so the results do not locate an individual memory cell. The blank condition checks the scoring and the absence of a side advantage. With both possible events equally represented for every filler sequence and route, any deterministic decoder that receives only the route will be right on half of each binary target.

The training sequences had one to eight fillers. The test used 48 distinct sequences at each of nine, ten and eleven fillers, crossed with both events and routes. These are 144 filler sequences and matched variations of them. The neural networks learned the event-to-output mapping from labeled examples. The tasks all depend on the same event bit. Consequently the two answers provide no independent evidence about subjective experience.

**Decision.** All three training runs passed the criteria committed before training. The apparatus can now be applied to a language model whose retained state can be inspected and edited. A suitable follow-up would separate direct access to the original prompt tokens from access to a later state that might still carry their information, swap that state across matched trials and include the sham and blank controls. This pilot ran on purpose-trained eight-unit networks. ChatGPT's internal state was not accessed or edited.

[Prior UAD study](../event_memory/README.md) · [Protocol fixed before training](https://github.com/DioExodus99/unbounded-aspect-dynamics/commit/15b41f12cff6614633ac617fafa42372604e424b) · [Per-seed and length results](summary.json) · [Scored cases](scores.tsv.gz)

## Reproduce

From the repository root use Python 3 with NumPy. The decoder subprocess communicates through standard input and output. The independent verification script uses only the standard library and reads the scored rows.

```sh
OPENBLAS_NUM_THREADS=1 python -B reproducibility/retained_state_pilot/pilot.py
python -B reproducibility/retained_state_pilot/verify.py
```
