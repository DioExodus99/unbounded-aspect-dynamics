# Phase 3 — When shared information becomes a unified functional system

**Research question.** When does information shared among individuals become available to a genuinely coordinated group system, rather than merely communicated between distinct systems?

**Answer at the functional level.** There is no universal binary cutoff. A useful sequence of tests asks whether (i) complementary observations can be combined, (ii) the combination reaches the group's decision-making channels, (iii) changing the shared representation changes the members' actions, (iv) relevant information can persist, and (v) group actions affect subsequent shared processing. A group can satisfy these to varying degrees, and can be functionally coordinated without every member accessing every fact. None of these tests establishes a single extra phenomenal subject.

## Definitions and exact task

Two fair, independent bits `X` and `Y` represent private observations, one per member. The group's task is `Z = X XOR Y`.

Under the uniform distribution of `(X,Y)`, `H(Z) = 1` bit, `I(Z;X) = I(Z;Y) = 0`, while `I(Z;(X,Y)) = 1` bit. No member can solve the task alone better than 1/2; combining the relevant bits makes it solvable with certainty. This is a standard synergistic-information example, not evidence of a unified consciousness.

We evaluated six precisely stipulated arrangements. `R_A`, `R_B` are the readable representations of the two members. `a_A`, `a_B` are their actions; a designated group decision is assessed for correctness. In broadcast cases `W = Z` is a shared register. Our `do(W=0)` versus `do(W=1)` intervention holds the private bits fixed and changes only the register.

| Architecture | I(Z;R_A) | I(Z;R_B) | Group task accuracy | Does intervening on W change A/B actions? | Group memory? | Group action affects next shared state? |
| --- | ---: | ---: | ---: | --- | --- | --- |
| Independent members | 0 | 0 | 1/2 | Not applicable | No | No |
| One-way relay to B | 0 | 1 | 1 | Not applicable | No | No |
| Display visible to both, but ignored | 1 | 1 | 1/2 | No / No | No | No |
| Broadcast used by both | 1 | 1 | 1 | Yes / Yes | No | No |
| Shared feedback and group memory | 1 | 1 | 1 | Yes / Yes | Yes | Yes |
| External host implements identical shared loop | 1 | 1 | 1 | Yes / Yes | Yes | Yes |

The final two rows have the same accessible interface and behavior by construction, although we assign the shared processing to different physical boundaries. Observational equivalence **does not** establish that the boundaries are identical or that either forms a conscious subject. Likewise, the relay solves the joint task without making the answer available to all members: broadcast to everyone is **not a necessary condition** for functional group agency.

## Proposed *diagnostic vector*, not a consciousness score

For `n` modules, let `R_i` be each module's accessible state, `A_i` its action, `W` a shared representation, `M` shared later memory, and `Z` a specified target fact. When `H(Z)>0`, define:

`Access = (1/n) sum_i I(Z; R_i) / H(Z)`.

`Causal use = (1/n) sum_i E_private | P(A_i=1 | do(W=1), private) - P(A_i=1 | do(W=0), private) |`.

`Retention = I(Z_t;M_{t+1})/H(Z_t)` where a comparable `M` exists.

`Feedback = E_external |P(W_{t+1}=1 | do(a_group=1), external) - P(W_{t+1}=1 | do(a_group=0), external)|`.

For deterministic Boolean cases these are exact. One can also compare a group's success with the strongest member's solo success. **Keep these dimensions separate.** A high score on any one does not imply high scores on the others, let alone experience. The memory and feedback columns above are explicit architectural features of the thought experiment, not inferred neural or social measurements.

## Exact checks and failure cases

- All four possible `(X,Y)` states were enumerated for all six architectures.
- All 256 pairs of local deterministic policies (16 mappings per member from its own bit and the shared bit to an action) were enumerated. **Every single policy receives the same perfectly informative shared bit**, yet only one policy pair yields two perfectly accurate members who always agree. There are **16** policy pairs with perfect agreement, including **one** in which both members are always wrong and one in which both are perfect.
- A shared broadcast flipped with probability 0.1 makes each member correct with probability 0.9, and makes their answers agree 100% of the time—even on the jointly wrong trials. Independent 0.1 flips yield 82% member-to-member agreement and a 97.2% correct majority among three independently noisy copies. Agreement and reliability are not interchangeable.
- A shared memory that survives with probability `r` and becomes a fair independent guess otherwise has delayed accuracy `(1+r)/2`: at `r=0.8`, this is 0.9. This calculation does not prove a continuing self; it illustrates one operational form of persistence.
- Feedback was tested using a stipulated two-step world rule `W_(t+1) = a_group,t XOR U_(t+1)`, with the exogenous bit `U` held fixed under interventions. Setting the group action to opposite values changes the next state in every case. A 1-bit automaton also passes this test, so feedback alone cannot establish consciousness.
- A second architecture assigns the same shared computations to an external host. Its trial outcomes and intervention response traces are identical to the internal-host version under the allowed interface. Distinguishing the physical implementation requires measurements of **where** the process runs, not just its actions.

## Interpretation and scientific limits

We can call a group's information **functionally unified for a specified task** when the information participates in coordinated decision-making and an ongoing, causally connected group process, not merely because several people know the same fact. This is a pragmatic, task-relative criterion, not a theorem selecting a unique metaphysical group boundary. It is not necessarily binary: collective agency may be hierarchical, distributed, one-way for some decisions, or temporally limited.

Actual human groups also have expertise directories and transactive memory, not necessarily a single central broadcast. List and Pettit argue that groups can constitute functional agents; Christian List's separate analysis argues against automatically attributing phenomenal consciousness to group agents. Global workspace theories study information availability as a possible ingredient of conscious access in individual brains. We must not silently transfer neural claims to groups without validation.

**Key falsification for our earlier intuition:** Access alone fails as a criterion. The passive display has 1 bit of information for each member yet only chance-level group task performance. Agreement alone also fails, because both agents can agree perfectly while being wrong. Task synergy alone fails, because a one-way relay solves the task without sustained common feedback. Strong feedback is not enough either: a tiny deterministic circuit can implement it.

## Research design for a real comparison (not conducted here)

Randomly assign teams or software agent collectives to (1) independent processing, (2) one-way relay, (3) passive shared display, (4) active shared workspace without history, (5) active workspace with persistent feedback. Keep total information, time and communication budget comparable. Use pre-registered tasks that require combining disjoint information, new tasks requiring memory, and surprise changes to the environment. Measure correct decisions, propagation latency, response to interventions on a shared belief, performance after removing a member or breaking a link, and whether a group-level state predicts future actions beyond comparable individual-state summaries. Include a central external coordinator condition to test boundary claims. For human participants obtain informed consent and record subjective reports separately. These data could establish collective functional organization; they would not alone establish a single group feeling.

## Sources for scientific context

- List & Pettit, *Group Agency* (2011): https://academic.oup.com/book/3619/chapter-abstract/144917918
- List, *What is it Like to be a Group Agent?* (2016): https://onlinelibrary.wiley.com/doi/full/10.1111/nous.12162
- Woolley & Gupta, *Understanding Collective Intelligence* (2024): https://pubmed.ncbi.nlm.nih.gov/37642156/
- Global Neuronal Workspace review: https://pmc.ncbi.nlm.nih.gov/articles/PMC8770991/
- Emergence and Causality review: https://pmc.ncbi.nlm.nih.gov/articles/PMC10887681/
- Transactive memory and communication review: https://onlinelibrary.wiley.com/doi/full/10.1111/tops.12359

## Reproduction

Run `python study.py` with Python 3.9+. Standard library only. It writes `architecture_results.csv`, `policy_grid.csv` and `results.json`. `checks_passed` counts consistency assertions, **not independent human experiments**. The calculations are exact for finite Boolean events and rational probabilities, except information expressed through floating-point `log2( )`.