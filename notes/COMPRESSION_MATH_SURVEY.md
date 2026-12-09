# Where can one equation replace many?

We used the 63 top-level areas in the 2020 Mathematics Subject Classification as a scope check. Each code appears once below. The groupings and examples are our reading guide. They do not imply that every theorem, equation or paper inside each area has been reviewed. [MSC2020 and its downloadable classification](https://msc2020.org/)

| Areas considered (MSC two-digit codes) | A way to simplify a problem | Condition for keeping the answer |
|---|---|---|
| General works, history and teaching (00, 01, 97) | Separate equivalent notations from independent results. | A new name or visualization needs a comparison with existing definitions. |
| Logic, algorithms and information (03, 68, 94) | Encode a family with a program, grammar or reversible code. | The decoder and input have a size. Some inputs grow on compression. Some questions have no general decision algorithm. |
| Combinatorics and order (05, 06) | A generating function encodes a whole sequence of counts. | Extracting a particular coefficient can still require substantial work. |
| Algebraic systems, polynomials, rings and algebraic geometry (08, 12, 13, 14, 16, 17) | Use polynomial identities or eliminate variables. Over the reals a sum of squared residuals is zero precisely when they all vanish. | A compact equality may conceal a difficult search for any zero. The domain matters. |
| Number theory (11) | Use congruence classes to eliminate impossible candidates. | In full generality no terminating algorithm decides whether an integer polynomial has an integer zero. |
| Matrices, categories, invariants and symmetry (15, 18, 19, 20, 22) | Block diagonalization or a symmetry quotient can combine equivalent cases. | A quotient preserves an observable only if it takes the same value on the cases identified. |
| Real and complex functions, integration and special functions (26, 28, 30, 32, 33) | A function, integral or recurrence describes a family with few parameters. | A closed expression may require approximation and an error bound. |
| Potentials, series, approximation and transforms (31, 40, 41, 42, 43, 44) | Fourier modes separate a periodic translation-invariant linear operator. | Boundary conditions and the coefficient structure determine which modes work. This is used in the grid demonstration. |
| Differential, functional and integral equations, dynamics and operators (34, 35, 37, 39, 45, 46, 47) | A recurrence or evolution operator combines many time steps. | Nonlinearity can couple modes. The accuracy of a numerical trajectory and existence of an exact smooth solution are different questions. |
| Optimization and decisions (49, 90, 91, 93) | Dynamic programming combines partial problems with the same sufficient state. | Any discarded history must be irrelevant to the objective and future transitions. |
| Geometry, topology and analysis on spaces (51, 52, 53, 54, 55, 57, 58) | Invariants remove arbitrary translations and rotations. | Some geometrically distinct shapes have the same low-order moments. Bond angles give an additional check. |
| Probability, statistics and numerical methods (60, 62, 65) | For a fixed state-based probability, the state count and number of successes suffice to compute its Brier score. | Different times, individuals or outcomes may require richer records. This is used for the water-exchange analysis. |
| Mechanics, waves, heat and matter (70, 74, 76, 78, 80, 81, 82) | Shared local laws can replace millions of separately written grid equations. | A linear model on a periodic uniform grid permits a different reduction from a general interacting quantum system or a nonlinear fluid. |
| Gravity, astronomy, geophysics and biology (83, 85, 86, 92) | Symmetry or separation of scales can yield reduced models. | The preserved observables must be specified and checked against measurements. A small residual checks the chosen equation only. |

## Three hard examples set different limits

- **Periodic discrete field.** Fourier transformation diagonalizes the neighbor coupling. Dividing by each nonzero eigenvalue and transforming back solves every site. A positive identity term in the UAD benchmark keeps every denominator positive. [Three-dimensional discrete spectrum](https://cseweb.ucsd.edu/~alchern/projects/PhDThesis/thesis.pdf)
- **Three-dimensional Navier–Stokes.** The convective term couples the velocity to its own gradient. A numerical solution for specified conditions is a different accomplishment from the Millennium Problem on existence and smoothness. The grid calculation here addresses a linear scalar operator. [Clay Mathematics Institute](https://www.claymath.org/millennium/navier-stokes-equation/)
- **Diophantine equations.** Even the question “does this polynomial have an integer solution?” has no algorithm that always halts with the correct answer for every integer polynomial. So a proposed universal solver must narrow its domain. [MIT notes on Hilbert's tenth problem](https://math.mit.edu/classes/18.782/2013fa/Lecture1Slides.pdf)

For project purposes the practical question is what can be discarded while preserving a specified answer. We verified exact recovery of the public files, exact aggregation of one forecast score up to rounding, and a fast solution of a specified linear system. Each has its own verification. [Results and equations](ION_SHAPE_COMPRESSION_19168_19170.md)
