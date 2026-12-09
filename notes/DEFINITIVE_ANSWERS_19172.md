# Phase 19172 · Can a question have a definitive answer?

Yes, relative to stated evidence and assumptions. One question about an experiment may have a definite answer while another question about the same records remains open. Changing the opening word is rarely the crucial move. Asking for an example, a counterexample, a range, a guarantee or the next discriminating observation changes what would count as an answer.

## A rule for deciding when to stop asking

Let $W(E)$ contain the states consistent with evidence $E$ and the rules of the model. For a single-valued question $q$, define its possible answers by

$$
V(q,E)=\{q(w):w\in W(E)\}.
$$

When $W(E)$ is nonempty, the answer to $q$ is definitive exactly when $V(q,E)$ has one member. Two compatible states with different answers certify ambiguity. If $W(E)$ is empty, the premises conflict. If the question presupposes something false, such as “Which single water was replaced?” when two were replaced, the presupposition must be addressed before giving a name.

This extends the previous phase in one important respect. For an allowed answer set in each state, a reader may give one reply acceptable in *every* state even when several such replies exist. That is sufficient for a useful decoder. A unique value demands more. A set or range can itself be a definitive answer to “Which values are possible?” even though the underlying value is unresolved. A question whose answer follows by definition needs no observation. An empirical question needs evidence capable of distinguishing its alternatives. [Previous phase](QUESTION_CODES_THEORY.md) · [Semantics of questions](https://plato.stanford.edu/archives/Win2023/entries/questions/) · [Related work on partial identification](https://tamer.scholars.harvard.edu/sites/g/files/omnuum7756/files/tamer/files/klinetamer-are-aug2022.pdf)

## The same pair of ions gives opposite answers

In each line, sodium 667 and chloride 690 define the direction of the same cone. Its water oxygen IDs were read from two saved frames 10 ps apart. Waters within 3.2 Å and 60° of the direction to that named chloride count. The term “replacement” counts exchanges beyond the net change in occupancy.

| Ending frame | Before (water oxygen IDs) | After | How many before and after? | How many were replaced? |
|---|---|---|---|---:|
| 124 | 218, 572 | 374, 464 | 2 and 2 | 2 |
| 126 | 218, 464 | 218, 464 | 2 and 2 | 0 |

Here “Show me two compatible histories that disagree” gives a conclusive answer to “Can counts alone establish replacement?” Both histories occurred in the archive. “How many of the original IDs remained?” supplies exactly the missing quantity. Without tracking IDs between snapshots, even an unchanged pair of endpoint sets can conceal intermediate movements. [Witness records](../results/definitive_answers/water_witness.tsv)

For $N$ available identities and occupancies $a,b$, the retained count $k$ can take every integer from $\max(0,a+b-N)$ through $\min(a,b)$. To realize any such $k$, choose $k$ common waters, $a-k$ exclusive to the first set and $b-k$ exclusive to the second. The number replaced is $m=\min(a,b)-k$. Its sharp range is therefore

$$
0\le m\le M=\min(a,b)-\max(0,a+b-N).
$$

This is a statement about the evidence consisting **only of two counts and the identity pool**. Geometry or an independently known motion law could impose further constraints. We checked every ordered pair of subsets for pool sizes 0 through 7 (21,845 configurations) and reconstructed the endpoint identities in all 1,173 late ion checkpoints from the original coordinates.

| Previously defined sample | Cases | Exact replacement count forced by counts alone | Multiple answers compatible with the counts | Exact after observing overlap |
|---|---:|---:|---:|---:|
| Primary | 500 | 44 | 456 | 500 |
| Other late checkpoints | 673 | 52 | 621 | 673 |
| All late checkpoints | 1,173 | 96 | 1,077 | 1,173 |

There were 222 water oxygen identities in the source trajectory. In the primary sample the answer was already fixed for 44 cases, one adaptive binary answer sufficed in the worst case for 332, and two sufficed for the remaining 124. All 44 count-only determinations were zero. Shared waters are revealed by the records in this analysis. The inference does not predict a future visit or identify a conscious experience. [All cases](../results/definitive_answers/water_cases.tsv) · [Summary](../results/definitive_answers/water_summary.tsv) · [Small-universe verification](../results/definitive_answers/finite_controls.tsv)

## One set of pump readings, three different kinds of answer

Suppose a single angle must lie within a stated tolerance of each of the 1,000 previously recorded pump rotation angles. This hypothetical representative angle is a summary of measurements that vary over time. The observed angles lie in a narrow common chart of the circle, away from any ambiguity from a full rotation. If their minimum is $l$ and maximum is $h$, the acceptable interval at tolerance $t$ is $[h-t,l+t]$ when the lower endpoint does not exceed the upper. We verified this by intersecting all 1,000 individual intervals.

| Tolerance | Does any angle fit? | Which angles work? | Is 26° allowed? |
|---|---|---|---|
| ±20° | No | None | No |
| ±24.1154855° | Yes | Exactly 26.1075685° | No |
| ±25° | Yes | Every angle from 25.223054° to 26.992083° inclusive | Yes |

At ±25°, “Is 26° allowed?” is settled. “Must it be 26°?” is also settled, with answer no. “What is the unique angle?” has a false presupposition. Changing the question to “What is the smallest tolerance at which one angle first fits?” yields exactly half the observed span. This numerical precision refers to the **archived decimal readings** and supplies no extra precision about the physical motor. [Calculated answers and the two extreme phase IDs](../results/definitive_answers/angle_answers.tsv)

## Ways to ask beyond Who, What, Where, Why, When, How, If and Can

| Form | Ask it this way | What would settle it? |
|---|---|---|
| Demonstration | “Show me one angle that works.” | One candidate checked against all constraints. |
| Exclusion | “Rule out 26° at the minimum tolerance.” | A single violated reading suffices. |
| Range | “Give the tightest possible range of replacements.” | Bounds together with examples attaining the values. |
| Contrast | “Give me two histories consistent with my counts that lead to different answers.” | Two compatible records with different target values. |
| Guarantee | “Must every fitting direction equal 26°?” | Proof for all directions, or one different feasible direction. |
| Measurement design | “Which missing observation would settle the number replaced?” | An overlap measurement that separates every still-possible replacement count. |
| Presupposition check | “Does a unique common direction even exist?” | Determine existence and uniqueness before naming a direction. |
| Change the quantifier | “Does every pair agree somewhere?” versus “Does one direction work for all three?” | At ±60°, the directions 0°, 120°, 240° give yes to the first and no to the second. [Circle check](../results/definitive_answers/circle_quantifiers.tsv) |

Joe's original prompts remain useful in a different role. **Who** provides the reading? **What** is the target? **Where** is the reference frame? **Why** is the proposed inference licensed? **When** does the guarantee apply? **How** is the claim checked? **If** an assumption changes, does the answer change? **Can** we construct a counterexample? Each of those prompts can ask for a witness, a range or a test.

## How expensive is a clarifying question?

If $m$ can be any integer from 0 through $M$, at most $\lceil\log_2(M+1)\rceil$ truthful adaptive yes/no comparisons recover it. Repeatedly ask whether $m$ is at least the midpoint of the remaining possibilities. A binary decision tree of smaller depth has too few leaves. A single instrument returning the numerical overlap can reveal the same information in one **multi-valued** answer. An instrument restricted to reading individual water IDs may require more work.

For a fixed, nonadaptive questionnaire allowing only thresholds “Is $m\ge j$?”, adjacent values $j-1$ and $j$ differ on that threshold alone. If up to $f$ replies can flip and $e$ more be marked missing, the exact minimum questionnaire length is $M(2f+e+1)$. Each boundary needs enough copies to distinguish its adjacent values. Repetition attains this bound because the minimum distance of two valid reply strings is then $2f+e+1$. With one lie and one erasure, for example, distinguishing 0, 1, 2, or 3 replacements requires twelve fixed threshold readings under this restricted design. We enumerated all permitted reply corruptions and checked that deleting one copy creates a collision, for up to eight possible values. This assumes actual measurements with the stated error budget. Rephrasing a guess cannot manufacture an independent measurement. [Costs and checks](../results/definitive_answers/probe_costs.tsv) · [Decision-tree background](https://homepages.cwi.nl/~rdewolf/publ/other/tcs.pdf) · [Error and erasure decoding](https://sites.math.rutgers.edu/~zeilberg/akherim/Coding%20Theory.pdf)

## What about a human first-person report?

Of 229 selected trials with a recorded “seen” response, 227 had a target and two were catch trials. A seen response by itself therefore cannot certify target presence in this archive. The stimulus log gives a definite answer about the trial design. The button record gives a definite answer about which response was recorded. Identifying what the person privately experienced, or which ionic activity contributed to it, requires different evidence. [Cross-tabulation with example phases](../results/definitive_answers/visibility_answers.tsv) · [Original visual experiment](https://doi.org/10.1111/psyp.14525)

[Registered plan](../reproducibility/definitive_answers/PROTOCOL.md) · [Reproduce Phase 19172](../reproducibility/definitive_answers/README.md)
