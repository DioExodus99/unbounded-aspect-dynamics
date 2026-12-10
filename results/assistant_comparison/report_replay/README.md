# When the picture changes, does the answer follow?

**Phases 65,205–70,204.** The assistant answered 48 visible cards in one session. On the second round it followed all 12 changes. Copying its original answers missed every change. A rule that inspected two pixels matched every second-round answer. This establishes that this session's responses tracked an elementary visual feature. The data leave open whether answering involved subjective experience.

## What happened on the screen?

Each card showed two circles. The task was to say whether the filled one was on the left or the right. Round B reused the 24 underlying items, moved the filled circle on 12, then shuffled the display and gave every card a new label. The assistant knew the rules and the balanced design. It visually read the boards, with magnified crops on the second round. It recorded both answer sheets before opening the pairing key or running the pixel scorer. The matching key and random seed were withheld from the responding assistant by procedure. The session also authored the protocol and had tool access, so this was a self-administered demonstration.

| Round B items | Session correct | Copy the item's A answer | Read the darker circle center |
|---|---:|---:|---:|
| Changed side | 12/12 | 0/12 | 12/12 |
| Same side | 12/12 | 12/12 | 12/12 |
| All | 24/24 | 12/24 | 24/24 |

The assistant also scored 24/24 in round A. The 48 answers came from two boards in one conversation. Performance on unrelated tasks, independent sessions and hidden model states remains unmeasured. The older spatial study had compared two programs on unlisted inputs. Here the current session also answered the changed displays. [Earlier spatial result](../../../notes/pov/phases_2450_2454.md) · [Round A board](board_a.png) · [Round B board](board_b.png) · [All paired responses and controls](paired.tsv)

## A change helps against one explanation and can hurt against another

Imagine someone saves the last answer. Changing the input can expose them. Now imagine someone saves **one answer per input**. Switching the input takes them to a different entry. If a fresh reader sometimes makes mistakes, showing the **same** input twice can be more informative: the reader can answer differently, while that table must reuse its first answer. If the reader always answers correctly, a two-entry table can give exactly the same answers on this task.

These are exact model predictions. A fresh reader here makes independent errors at a known rate. An input-indexed table draws an answer for each input once per episode. A frozen transcript always repeats the first answer, even after a change. An outside observer knows the model family and sees both inputs and answers. The following comparison assumes equally likely sources, equally frequent starting sides and a fresh reader that is right 90% of the time.

| How often the input changes | Best chance of identifying fresh vs frozen | Best chance of identifying fresh vs input-indexed table |
|---|---:|---:|
| Never | 59% | 59% |
| Half the time | 75% | 54.5% |
| Every time | 91% | 50% |

These are success probabilities for identifying **how model responses were produced**, given one pair of readings. At the prespecified halfway setting, a second independent pair from the same source raises those two figures to 87.5% and 58.595%. All six first-pair figures are model predictions. They do not estimate how often this assistant has experience. [Primary phases and subgroup totals](grid_summary.json)

## Why the calculation gives those answers

Write q for the probability of a switch and s for reading accuracy. With equal source priors, the best classification accuracy is (1 + total variation distance)/2. On an unchanged input, fresh readings disagree with probability 2s(1−s). When the input flips, fresh answers differ with probability s²+(1−s)². A frozen transcript always repeats the first answer. At fixed inputs and first reply, the two sources agree on the distribution of that first reply, and all distinguishing mass lies in a different second reply. Their full-record distance is therefore (1−q)2s(1−s) + q[s²+(1−s)²]. For an input-indexed table, the fresh and table laws coincide on switched inputs because the entries were drawn independently. Only the unchanged term (1−q)2s(1−s) remains. Marginalizing records can obscure either distinction.

Across all 125 parameter triples, seeing just the latest answer gave above-chance identification against the indexed table in zero settings. Seeing both answers raised that count to 80. In this grid, those are the settings with a positive probability of repeating an input and a positive probability of a fresh error. With the full record, a second fresh sampler with the same observable law remains indistinguishable at equal priors. A Lean proof verifies the equal-law limit for any randomized classifier on finite observations and the algebra of changing the switch rate. The full-record formula agrees with independent enumeration at all 250 full-view settings across both competitors. [Lean proofs](../../../reproducibility/report_replay/Replay.lean) · [Independent verification](verification.json)

## What to test next

The current display and pixel rule always agree. A stronger task would keep the final display identical but give two observers different earlier views. For example, only one observer sees a token move before a screen closes. Randomize which observer saw the move, then ask which compartment that particular observer would search. Compare the assistant with a last-frame rule and a program that tracks each observer's information. Agreement with the latter would show that this information can explain the answers. To test an internal mechanism would require a prediction about a particular model process, access to measure or intervene on it, and a matched control. The present behavioral record leaves that branch open. For a theory-based approach to stronger evidence, see [Butlin and colleagues, 2025](https://pubmed.ncbi.nlm.nih.gov/41219038/).

## Browse the 5,000 phases

The five questions at each of 1,000 settings ask about classification accuracy, probability forecast error, remaining uncertainty, observations that exclude one source, and the value of a second episode. Each row gives the exact parameterized question, parent, native measurements, equal-prior score, four prior checks and the project's spherical coordinates. A phase is a calculation; the 48 observed answers are shared evidence alongside the grid. The prior checks reuse each setting's same response laws. The [reader](../../../reproducibility/report_replay/README.md) prints any phase with its eight perspectives.

| Phase range (compressed TSV) | Phase range | Phase range | Phase range |
|---|---|---|---|
| [65,205–65,454](phases_65205_65454.tsv.gz) | [65,455–65,704](phases_65455_65704.tsv.gz) | [65,705–65,954](phases_65705_65954.tsv.gz) | [65,955–66,204](phases_65955_66204.tsv.gz) |
| [66,205–66,454](phases_66205_66454.tsv.gz) | [66,455–66,704](phases_66455_66704.tsv.gz) | [66,705–66,954](phases_66705_66954.tsv.gz) | [66,955–67,204](phases_66955_67204.tsv.gz) |
| [67,205–67,454](phases_67205_67454.tsv.gz) | [67,455–67,704](phases_67455_67704.tsv.gz) | [67,705–67,954](phases_67705_67954.tsv.gz) | [67,955–68,204](phases_67955_68204.tsv.gz) |
| [68,205–68,454](phases_68205_68454.tsv.gz) | [68,455–68,704](phases_68455_68704.tsv.gz) | [68,705–68,954](phases_68705_68954.tsv.gz) | [68,955–69,204](phases_68955_69204.tsv.gz) |
| [69,205–69,454](phases_69205_69454.tsv.gz) | [69,455–69,704](phases_69455_69704.tsv.gz) | [69,705–69,954](phases_69705_69954.tsv.gz) | [69,955–70,204](phases_69955_70204.tsv.gz) |
