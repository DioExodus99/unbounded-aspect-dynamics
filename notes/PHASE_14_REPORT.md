# UAD Phase 14 — Sequence semantics, causal interventions, and subject-boundary ambiguity

**Status:** Completed reproducible mathematical toy-model investigation, 5 December 2026. **Not** a biological experiment or a test of subjective experience.

## Objective

Compare (1) one scalar observable, (2) the provisional dual/multi-aspect notation motivated by the user's concept, and (3) full ordinary vector mathematics using identical physical systems and input sequences. The user's exact original dual-mathematics rules have not been recovered. The particular operators below are experimental formalizations, not recovered authorship.

## Test 1 — Same external sequence, different internal dynamics

Binary alphabet with XOR `^`, two physical units, and binary intervention input `u`.

**A (independent auxiliary register)**: physical `(m,h)` with `m'=m^u`, `h'=h`; output `y=m`.

**B (cross-coupled physical registers)**: physical `(a,b)` with `a'=b^u`, `b'=a`; output `y=a^b`.

Define an invertible dual-coordinate map for B:

`phi(a,b)=(m=a^b,h=b)`, so `phi^{-1}(m,h)=(a=m^h,b=h)`.

Under this map, B updates according to the dual sequence `m'=m^u, h'=m^h`. A's dual sequence is `m'=m^u, h'=h`.

The scalar output in both obeys `y'=y^u` exactly, for arbitrarily long input sequences. For the initial states A=`(1,0)` and B=`(a=1,b=0)`, inputs `[1,0,1,1,0,1]` give:

| t | Previous input | Scalar y | A as [m\|h] | B as [m\|h] | B physical [a\|b] |
|---:|---:|---:|---|---|---|
|0|—|1|[1\|0]|[1\|0]|[1\|0]|
|1|1|0|[0\|0]|[0\|1]|[1\|1]|
|2|0|0|[0\|0]|[0\|1]|[1\|1]|
|3|1|1|[1\|0]|[1\|1]|[0\|1]|
|4|1|0|[0\|0]|[0\|0]|[0\|0]|
|5|0|0|[0\|0]|[0\|0]|[0\|0]|
|6|1|1|[1\|0]|[1\|0]|[1\|0]|

The equality of outputs follows analytically by XOR cancellation and was also exhaustively verified on all `2^0+...+2^10=2047` binary input sequences and all four initial register combinations.

### Physical-intervention fingerprints

Intervene by **flipping a physically specified register**, keeping the other physical register fixed; compare instantaneous output changes:

| Intervention | A: output changes? | B: output changes? |
|---|---:|---:|
| Flip first physical register | Yes | Yes |
| Flip second physical register | No | Yes |
| Flip both physical registers | Yes | No |

Caution: in B, `do(h <- 1-h)` **while holding m fixed** means flipping *both* physical registers `a` and `b` simultaneously. It is not the same physical intervention as flipping `b` alone. This distinction is essential when translating between symbolic coordinate systems.

## Test 2 — Active sensing of a hidden aspect

Let `A_t=[m_t|h_t]`, `m' = m ^ (u & h)`, `h'=h`, with action `u=1` indicating a probe. Start with m=0 and unknown hidden bit h.

| Hidden bit | Input sequence | Output sequence including t=0 |
|---:|---|---|
|0|0,0,1,0,1|0,0,0,0,0,0|
|1|0,0,1,0,1|0,0,0,1,1,0|

All passive observations `u=0` leave h unidentifiable; the first active probe reveals h without error in this noiseless model. With uniform prior, `H(m_{t+1}|m_t,u_t=1)=1` bit, but `H(m_{t+1}|m_t,h_t,u_t=1)=0` bits.

This is a benefit of having (or inferring) a richer state, **not** of changing the notation. Conventional full-state vector mathematics makes the same prediction.

## Test 3 — Multiple mathematical operations in one symbol

Define an illustrative operator on `Z_2 x Z`:

`[a|b] ★ [c|d] := [a XOR c | b+d]`.

This is associative and commutative, with identity `[0|0]` and inverse `[a|-b]`. It is simply the product group `Z_2 x Z` in dual notation.

Sequentially applying `[1|1]` from `[0|0]` gives:

`[0|0] -> [1|1] -> [0|2] -> [1|3] -> [0|4] -> [1|5]`.

The dual symbolism represents different simultaneous operations elegantly, but the coordinate pair `(a,b)` with XOR/addition operations is mathematically identical.

## Test 4 — Does a closed macrostate identify the boundary of a subject?

Enumerate all `4^4=256` deterministic transition maps on the four physical states `(0,0),(0,1),(1,0),(1,1)`. A Boolean projection `g(x)` is dynamically closed if any two physical states with the same value of `g` have the same projected next state.

Results:

- 64/256 dynamics have exact closure for projection `x`.
- 64/256 have exact closure for projection `y`.
- 64/256 have exact closure for projection `x XOR y`.
- 8/256 have exact closure for **all three simultaneously**.

Thus, exact causal macrostate closure is a legitimate mathematical property, but it is not a sufficient uniqueness criterion for selecting a conscious subject. Several overlapping state descriptions can satisfy it in the same physical dynamics.

## Test 5 — How many independent aspects are actually present?

For a fair bit X, a two-aspect object `[X | 1-X]` has entropy **1 bit**; the second aspect is completely determined by the first. For independent fair bits X,Y, `[X|Y]` has entropy **2 bits**. Therefore, number of displayed aspects is not number of independent state degrees of freedom. The same caution applies to arbitrarily long lists of deterministically related aspects.

## Interpretation for the consciousness inquiry

- **Proved for these models:** different physical circuits can have equal observable sequences; physically grounded interventions can distinguish them; active sensing reveals otherwise hidden states; multiple macrostate descriptions can be equally closed; dual notation can concisely combine distinct operations.
- **Not proved:** a unique conscious boundary, phenomenality of a circuit, a consciousness threshold, or a general mathematical advantage of dual notation over ordinary full vector mathematics.
- **Strong next empirical strategy:** specify physical brain variables and intervention procedures independently of their symbolic representation; preregister predictions that distinguish rival neural mechanisms under matched subjective content reports; control reporting, attention, memory and performance.

## Connections to established research

1. **Strong lumpability and macrostate closure:** https://www.sciencedirect.com/science/article/abs/pii/S0167715203001263 .
2. **Physical interventions and the do operator:** https://escholarship.org/uc/item/36w8n7pg .
3. **2025 preregistered consciousness theory comparison (n=256), results challenging aspects of both IIT and GNWT:** https://www.nature.com/articles/s41586-025-08888-1 .
4. **Current research on human circuit-level consciousness mechanisms:** https://doi.org/10.1016/j.tics.2025.08.012 .

## Replication

Run `python phase14_verify.py` in this directory (Python standard library only). This produces `results.json` and the five exact CSV tables. The execution completed **165,866 passed assertions**, with no failures.