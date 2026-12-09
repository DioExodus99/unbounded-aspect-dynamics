# What changes on the full sphere at one fixed tolerance?

This follow-up pushes the circular result in phase 19171 to directions on the surface of an ordinary sphere. All acceptable regions in any one test now have the **same** angular radius. The derivation was made after the initial protocol. These are mathematical deductions and computational checks. Priority and peer review are unestablished.

For a finite family of measured directions, allow any answer at angular distance at most $\tau$ from each center. A *minimal conflict* is a family with no common answer for which deleting any single record restores at least one answer. Let $H(\tau)$ be the supremum of minimal-conflict sizes over all such families on $S^2$. An unbounded value means finite examples of arbitrarily large size. Write $\tau_0=\arccos(1/3)\approx70.5288^\circ$.

| Closed angular tolerance | Largest possible size of a minimal conflict on the two-sphere |
|---|---:|
| Exactly 0° | 2 |
| Greater than 0° and less than $\tau_0$ | 3 |
| From $\tau_0$ inclusive to below 90° | 4 |
| Exactly 90° | 6 |
| Greater than 90° and below 180° | Unbounded |
| Exactly 180° | No conflicting family |

## 1. Caps smaller than hemispheres

Let the unit center vectors be $v_i$ and $a=\cos\tau>0$. A common unit answer $u$ requires $u\cdot v_i\ge a$ for every $i$. Let $P$ be their ordinary convex hull in three-dimensional space and $p$ its point closest to the origin. Feasibility is equivalent to $\|p\|\ge a$. Necessity follows by applying the inequalities to $p$. For sufficiency, minimum distance gives $p\cdot(v_i-p)\ge0$ for every $i$, so take $u=p/\|p\|$.

If $0<\|p\|<a$, the supporting plane through $p$ shows that at most three centers already have $p$ in their hull. They already contradict a common answer. If $p=0$, Carathéodory's theorem supplies at most four centers with zero in their hull. For four indispensable centers take positive weights adding to one with $\sum_i\lambda_i v_i=0$. Choose an index with $\lambda_i\le1/4$. The other three have $-\lambda_i v_i/(1-\lambda_i)$ in their hull, a vector of norm at most $1/3$. Thus for $a>1/3$, three centers suffice even here. [Convexity and Carathéodory's theorem](https://people.inf.ethz.ch/fukudak/lect/pclect/notes2014/PolyComp2014.pdf)

Both bounds are attained. For three, put three centers 120° apart in longitude at colatitude $\theta$ just greater than $\tau$ and below 90°. The average center vector has norm $\cos\theta<a$, ruling out a common answer. Half the angular separation of each pair is $\arcsin((\sqrt{3}/2)\sin\theta)$. It is strictly less than $\tau$ for sufficiently small $\theta-\tau>0$, so each pair remains feasible. For four, take a regular tetrahedron with unit vertices. They average to zero, and each triple has a common answer at the direction opposite the omitted vertex, with dot product $1/3$ for all three. This attains four exactly when $0<a\le1/3$.

## 2. Closed hemispheres

When $a=0$, a common unit direction exists unless the center vectors positively span all of three-space. A minimal positive spanning set in $\mathbb R^3$ contains at most six vectors by the positive-basis cardinality theorem. The six signed coordinate axes attain the bound. All six constraints force $u=0$, which is not on the unit sphere. Removing the constraint for any one axis allows the opposite unit vector. [Positive-basis bound](https://doi.org/10.1007/s11590-010-0229-3)

## 3. Larger caps at any one fixed tolerance

Fix $90^\circ<\tau<180^\circ$. Work in radians in this proof. The complements are **open** spherical caps with fixed radius $r=\pi-\tau\in(0,\pi/2)$. To obtain an unbounded conflict size, it suffices to find a cover of the sphere from which no small subfamily covers even the equator.

Choose $0<\delta<r$ and permit complement centers only at absolute latitude at least $r-\delta$. These caps cover the sphere. For any point, move along a meridian to the nearest permitted latitude, staying in its hemisphere. The move is at most $r-\delta<r$, so the point lies in an open cap. Compactness gives a finite subcover.

A center at latitude $\ell$ covers an equatorial longitude offset $\phi$ only if $\cos\ell\cos\phi>\cos r$. Consequently each permitted cap covers at most the following equatorial angular length,

$$
2w(\delta)=2\arccos\!\left(\frac{\cos r}{\cos(r-\delta)}\right).
$$

As $\delta$ decreases to zero this length decreases to zero. Every subcover needs at least $\lceil\pi/w(\delta)\rceil$ members. Starting with the finite subcover, remove redundant caps until it is inclusion-minimal. Its cardinality still satisfies that lower bound. Switching back to the closed complements gives arbitrarily large minimal conflicts **at the same tolerance**. Each proper subfamily has a common answer. This construction works for every fixed tolerance strictly between 90° and 180°.

For a directly reproducible example at $\tau=120^\circ$, put equal numbers of centers in two regularly spaced rings of latitude $\pm(60^\circ-\delta)$. Choose slightly more than $\lceil\pi/w(\delta)\rceil$ per ring. The code verifies the coverage inequality at the pole and at the equator. Concavity of the dot product along latitude establishes coverage everywhere in between for the selected ring spacing. The guaranteed number is a lower bound on **every** subcover, including a minimal one. [Finite constructions and numerical margins](../results/question_codes/sphere_large_witnesses.tsv)

## Boundary, verification and novelty

At zero tolerance, two distinct directions give a conflict. At 180° all records admit every direction. Centering a finite set of measurements near one pole, or merely encoding an interval by an invertible sphere map, can prevent these global cases from arising. The experiment with actual pump angles stayed in a narrow range.

We checked the tetrahedron and signed axes at the theoretical boundaries and compared the three- and four-witness criteria against a direct search for supporting directions on 288 seeded seven-center configurations. These checks catch implementation mistakes. The proofs establish the bounds. Equal-radius spherical covering, positive bases and Helly theory have extensive histories. Our independent derivation of this table is a candidate for expert comparison with existing results. It does not certify historical originality. [Checks](../results/question_codes/sphere_checks.tsv) · [Danzer, Grünbaum and Klee on Helly and related theorems](https://users.fmf.uni-lj.si/lavric/Danzer%2C%20Gruenbaum%2C%20Klee%20-%20Helly%27s%20theorem%20and%20its%20relatives.pdf) · [General coding framework](QUESTION_CODES_THEORY.md)
