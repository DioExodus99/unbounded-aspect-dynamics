# How much of the past can one code preserve?

This is a finite mathematical framework motivated by Joe Lewis's UAD question about identity, shape and perspective. Its primitive is an **acceptable answer set**. The same reading may tolerate an error in measured direction, require the exact identity of an ion, or record that a person gave no answer. These choices determine which records can share a code. The formulation is a research synthesis. Several of its ingredients have established mathematical counterparts.

## Objects and one equation

Let $X$ be a finite set of initial and reachable states. Each allowed action is a total relation on $X$ with at least one successor per state. Its outcome can be deterministic or hidden. For any finite action word $w$, $R_w(B)$ contains *all* states reachable from an initial block $B$. The empty word leaves $B$ unchanged. A public question $q$ has a nonempty answer space and an acceptable subset $A_q(z)$ for each reached state $z$. A question outside a state's scope can allow the entire answer space. An obligation to explicitly report missingness instead gets its own answer. These policies are different.

The sender encodes the initial state once. The reader knows its label, the public action sequence and the question, and receives no private information about which path occurred. The minimum number of distinct labels is

$$
K^*=\min_{\mathcal P\text{ a partition of }X}|\mathcal P|
\quad\text{subject to}\quad
\bigcap_{z\in R_w(B)} A_q(z)\ne\varnothing
\quad\text{for every } B\in\mathcal P,\ w\in\mathcal A^*,\ q\in Q .
$$

Set $K^*=\infty$ when no partition works. A code using $K$ labels admits a fixed-length representation in $\lceil\log_2 K\rceil$ bits per state, given a shared codebook, action history and decoder. Storing these also costs space. For exact outcomes, two records can share a code only if all required answers coincide. The action words can be arbitrarily long. Checking every word covers adaptive choices of which public action to take next under this information model. Additional private observations change the model.

**Why the equation is exact.** A decoder must choose one answer for a given label, word and question. If no answer lies in the intersection, some reachable state refutes any proposed answer. Conversely, choose a common answer for every nonempty intersection and use it as the decoder. This is a one-shot code with history available to the reader. Requiring a small machine that updates its own compressed state online adds a transition-consistency requirement.

## The size of a counterexample survives time

A question has *witness bound* $h$ if every finite family of its acceptable sets with empty intersection contains a subfamily of at most $h$ with empty intersection. This is the Helly-number idea. Suppose every question has bound at most $h$. If a group fails at any time, some group of at most $h$ **initial records** already fails along the same public word. To prove it, take at most $h$ conflicting reached states and choose one initial record in the group that reaches each. Repeated initial records only shorten the list. This works even when the transitions branch and the outcome is hidden.

- **Ordered scalar readings.** Closed real intervals have witness bound two. The maximal lower endpoint and minimal upper endpoint provide the witness. For tolerances around a scalar, sort the intervals by right endpoint. Choose the earliest right endpoint and cover every still-unassigned interval containing it. Repeat. The intervals that triggered successive choices are pairwise disjoint, so the constructed codebook attains the lower bound. If a category must be recovered exactly, add the minima for its separate values.
- **Convex answers in ordinary space.** Helly's theorem gives at most $d+1$ witnesses in $d$ dimensions. Geodesically convex answer regions inside one common open hemisphere of the unit sphere admit a gnomonic projection to convex sets in a plane, so three suffice there. Each word may admit its own common chart. A reversible change of coordinates that also maps all acceptable sets preserves the answer to the compression question. [Helly's theorem](https://ti.inf.ethz.ch/ew/courses/Geo22/lecture/gca22-5.pdf) · [Gnomonic projection](https://geodesy.noaa.gov/library/pdfs/Special_Publication_No_68.pdf)
- **Hidden branches.** Even a single initial record can fail if a hidden action can take it to two states requiring contradictory answers. Increasing the initial code length cannot identify which later transition occurred. Revealing that outcome changes the available information.
- **Computational boundary.** A small witness bound makes local failures easier to certify. Globally choosing the fewest labels can still encode graph coloring. Give each graph edge its own public binary question. Its endpoints require opposite answers and all other vertices accept either. A group can share a label exactly when it contains no whole edge. For a five-cycle every failure is witnessed by a pair, yet three labels are needed. Asking all possible identity-separating questions on $n$ immediately observable records can force $n$ labels.

## A sharp bound for circular readings with fixed angular tolerance

Consider any finite collection of directions on a continuous circle. Each allows its closed arc within $\pm\tau$ of the reading, with $0<\tau<180^\circ$. Among all minimally incompatible collections, the greatest possible size is exactly

$$
h(\tau)=\left\lfloor\frac{360^\circ}{180^\circ-\tau}\right\rfloor .
$$

**Proof.** The complement of each acceptable arc is an open arc of radius $r=180^\circ-\tau$ about its opposite direction. A family has no common answer precisely when these complements cover the circle. Consider a minimal cover of size $m$. Sort its centers around the circle and call the successive gaps $g_i$. Every gap is strictly smaller than $2r$. Removing center $i$ must uncover a point, hence $g_{i-1}+g_i\ge 2r$. Adding these inequalities counts every gap twice and gives $2rm\le720^\circ$. For sharpness, take $m=\lfloor360^\circ/r\rfloor$ equally spaced centers. Their gap $360^\circ/m$ is strictly below $2r$, and removing one creates a gap of at least $2r$. This proves both directions, including the equality cases for closed acceptable arcs. At zero tolerance two distinct directions already conflict. At 180° all directions are acceptable and no conflict exists.

For readings 0°, 120°, 240° at ±60°, each pair has one shared answer and the triple has none. At ±90° four readings can be minimally incompatible. At ±170° the corresponding maximum is 36. Larger tolerances make individual questions easier. They can also make a *remaining* contradiction harder to expose. We checked every nonempty subset of 12 equally spaced centers using an independent algorithm intersecting closed arcs, and separately verified the sharp regular construction even when the 12-center grid is too coarse. The continuous bound follows from the proof. This derivation followed the registered geometry study and is exploratory regarding priority. Prior literature studies fixed-length circular arcs and the Helly property. [Computational checks](../results/question_codes/fixed_angle_bounds.tsv) · [Circular-arc and Helly graph literature](https://www.sciencedirect.com/science/article/pii/S0166218X15004308)

![Three closed arcs of radius 60 degrees, with three different pairwise meeting points and no common point](../results/question_codes/three_angles.png)

## The unrestricted sphere can require arbitrarily large witnesses

Here is an explicit construction on the continuous unit two-sphere. Fix $n\ge4$ centers spread equally around the equator, with gap $s=2\pi/n$. Take open caps of angular radius $3s/4$ at these centers and two open polar caps of radius $\pi/2-s/8$. The polar caps cover everything beyond latitude $\pm s/8$. Within that belt, the angular distance to the closest equatorial center is at most $s/8+s/2<3s/4$ by traveling to the equator and along it. Every center has a private point, its center, so removal of any of the $n+2$ caps destroys the cover.

Take the complements as the **closed acceptable caps**. The entire family has no common answer, yet every proper subfamily has one. As $n$ increases there is no uniform witness bound. This example uses unrestricted cap radii that vary with $n$ and between the equator and poles. It does not settle the extremal question for equal caps of one fixed radius on the two-sphere. Nor does it imply that sodium hydration physically has this geometry.

## When can an arbitrarily long history be checked?

For a finite system, start with the subsets that fail an immediate question. Repeatedly mark a subset if some public action sends it to a marked subset. Terminate when no new subset is marked. Equivalently, do breadth-first search on reachable subsets, storing predecessor actions for a shortest counterexample. There are at most $2^{|X|}-1$ nonempty subsets. Enumerating every partition for the smallest codebook can add substantial cost. With exact deterministic outcomes, successive partition refinement supplies a much faster method. [State minimization and distinguishing continuations](https://cs.stanford.edu/people/trevisan/cs154-12/notemindfa.pdf)

Small witnesses in records do not guarantee short witnesses in time. In an $n$-state chain with only the last state reporting 1, adjacent starts 0 and 1 first differ after $n-2$ steps. On 256 states this is 254 steps. An infinite-state system or an unrestricted new question language requires additional assumptions or proofs.

## What is already known, and what remains open here?

Functional compression already asks what a receiver must know to answer a specified question. Work on maximal distortion already uses hypergraphs to handle acceptable errors. Intersections, geometric witness bounds and finite-state distinguishability all have precedents. Our candidate combines them in one explicit specification driven by UAD's recurring choice of observer, partner, tolerance and future question. The fixed-radius formula is derived here with a sharp construction. We have not established priority for it or for the combined framework. [Basu, Seo and Varshney](https://arxiv.org/abs/2204.02586) · [Doshi, Shah, Médard and Jaggi](https://ieeexplore.ieee.org/document/5508627/) · [Related circular-arc model literature](https://arxiv.org/abs/2404.00416)

We then tested the stronger restriction that **every cap has the same angular radius**. The linked follow-up derives separate regimes below, at and above a hemisphere and supplies a construction at one fixed tolerance. A next empirical problem is whether real directional uncertainties in an independently measured system span any regime where a higher-order conflict actually occurs. [Equal-radius sphere derivation](QUESTION_CODES_SPHERE.md) · [Measured applications and reproducible outputs](QUESTION_CODES_19171.md)
