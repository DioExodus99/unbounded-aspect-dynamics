# Phase 1353 · The equation is the answer

Joe Lewis's premise for this extension of Dual Numerical Equivalency (DNE) is **“the equation is the answer.”** The object to keep is a relation. A point illustrates it, a path traces it, and a prediction tests an extra assumption about it. The relation requires no preferred final point and no assignment of one reading to the role of output.

## A relation on the sphere

Let $a$ and $b$ be the two direct DNE readings after dividing each by a declared scale in its own units. Let $(X,Y,Z)$ describe a point in three-dimensional space. A candidate spherical form of DNE is

$$
\boxed{\quad X^2+Y^2+Z^2=1,\qquad (X,Y)=(1-Z)(a,b),\qquad Z<1.\quad}
$$

The first equality gives the surface. The second binds both readings to the same point. We exclude the north pole because all finite pairs would otherwise satisfy the second equality there. The origin of the DNE plane corresponds to the south pole. Every other finite pair also has a unique place on the surface. The sphere has two independent coordinates, just like the original pair. The three displayed coordinates obey a constraint.

Read in one direction, the relation gives the standard inverse stereographic map. Read in reverse, it recovers both DNE readings.

$$
S(a,b)=\frac{(2a,\;2b,\;a^2+b^2-1)}{1+a^2+b^2},
\qquad
(a,b)=\left(\frac{X}{1-Z},\frac{Y}{1-Z}\right).
$$

For instance, $(0,0)$, $(1,0)$ and $(0,1)$ correspond to the south pole and two distinct points on the equator. All three satisfy the same equation. Earlier DNE records sometimes store the second reading as $2^b$. Take its base-2 logarithm before using the direct reading here. To preserve the earlier addition rule on the sphere, decode the two points, add their corresponding readings in the same units, and map the new pair back. Ordinary addition of two three-dimensional vectors generally leaves the sphere. The projection is established geometry. The choice in this project is how to bind the readings and which relationships on that surface to investigate. [Phase 52 DNE definition](PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md) · [Stereographic projection and its inverse](https://people.math.wisc.edu/~jwrobbin/Do_Carmo/stereo.pdf)

## What an equation says without choosing an endpoint

Consider an additional rule, $Y=c$. Any change that obeys it stays on a circle around the $Y$-axis. The same rule has three possible geometric consequences on the *full* unit sphere.

| Value of $c$ | Geometry satisfying the rule |
| --- | --- |
| $-1<c<1$ | A circle of radius $\sqrt{1-c^2}$, possibly traversed in either direction or left stationary |
| $c=-1$ or $c=1$ | A single point |
| $\lvert c\rvert>1$ | No real point |

In the finite DNE chart the north pole is omitted from the $c=0$ circle. The example separates two ideas. A relation can be the intended mathematical result even when it admits many states. A constraint can also be inconsistent with every state on the sphere. Giving the rule does not require selecting a numerical root or claiming that a physical system follows it.

For a differentiable path $\mathbf{s}$ on the unit sphere, $\mathbf{s}\cdot d\mathbf{s}=0$. Any displacement to first order must be tangent to the surface. The sphere itself leaves room to move in any tangent direction. Requiring $Y$ to stay fixed imposes an additional, falsifiable restriction. It is our illustrative hypothesis for the data below.

## What happened when we tested the extra restriction?

The earlier word experiment supplies two readings per observer and cue condition. Here $a$ is the fraction of masked words named exactly, and $b$ is the fraction with correctly identified letter case. Both use the scale of one full probability unit and zero accuracy as origin. All 18 observers in experiment 3 contributed data in both the related- and unrelated-clue conditions. The observations summarize different trials under each cue condition, with equal weight for each target duration. No within-trial trajectory was recorded. [Input table](../results/after_display/word_by_observer.tsv) · [Original analysis](AFTER_DISPLAY_1253_1352.md) · [Source study](https://doi.org/10.1038/s44271-026-00478-9)

We asked two questions. First, could each observer's pair of cue conditions lie on the same $Y=c$ circle, even if observers moved different amounts? The second condition had lower spherical $Y$ in **16 of 18** observers. The median shortest angular distance from an observed endpoint to its own starting circle was **7.37°**. The calculation uses the absolute difference in spherical latitude measured around the $Y$-axis. It compares estimated rates subject to sampling error. It does not establish a biological trajectory. The two *group-mean* points on the chosen map were 13.58° apart on the sphere. That is a different distance.

Second, how well would one common rotation angle predict another person's change? We used

$$
(X',Y',Z')=(X\cos\theta-Z\sin\theta,\;Y,\;X\sin\theta+Z\cos\theta).
$$

The flat comparison uses one shift, $(a',b')=(a+\delta,b)$. A third comparison keeps both readings unchanged. In each of 18 folds we learned one angle or one shift from the other 17 observers, used the held-out observer's unrelated-clue readings to predict their related-clue readings, and scored both outcomes in their original probability units. We minimized the same mean squared error for both fitted models. Predicted fractions were restricted to the interval from zero to one. No held-out prediction needed clipping. The rotation search covered −90° to +90° and the flat shift covered −1 to +1. The axes and candidate rules are exploratory choices made with knowledge of the earlier aggregate result.

| Rule | Mean predicted word change | Mean predicted case change | Held-out RMSE across both readings |
| --- | ---: | ---: | ---: |
| Observed paired change | +18.84 pp | +0.17 pp | — |
| Unchanged | 0.00 pp | 0.00 pp | 14.79 pp |
| Flat word shift | +18.84 pp | 0.00 pp | 6.71 pp |
| Fixed-axis sphere rotation | +9.70 pp | +7.46 pp | 11.26 pp |

Here pp means percentage points and smaller root mean squared error (RMSE) is better. The flat model's mean word prediction matches the overall average by construction in this leave-one-out design. Its individual predictions still make errors. The spherical rule improved on predicting no change and beat the flat shift for 3 of 18 observers. It predicted a larger improvement in case accuracy than occurred. The local geometry explains why. With the chosen rotation sign, $db/d\theta=ab$ at zero rotation in direct, unit-scale coordinates. When both readings are positive, rotating to raise word accuracy near these starting values also tends to raise case accuracy.

![Two observed cue conditions on a sphere, the circle permitted by the added rule, and the changes forecast by each model](../results/phase1353_spherical_dne/cue_rotation.png)

Changing the scale changes the geometric hypothesis. Using half, one, or two full probability units per chart unit produced spherical errors of **14.30, 11.26 and 7.17 pp**. The flat error stayed at **6.71 pp**. The measured outcomes and their exact recovery are the same at every scale. A fixed-angle rule, a fixed-latitude rule, and distances in degrees carry meaning only with the chosen chart and scale.

**What survives the test.** Spherical DNE supplies a reversible relation between two readings and one place on a surface. The proposed rotation made an observable claim about how the readings should move together. These data favor a change concentrated in word accuracy. Whether neural or perceptual processes follow another rule on this surface remains open.

## Reproduce the calculation

From the repository root, run the following commands with Python, NumPy, SciPy and Matplotlib. The analysis checks the defining equation on the observed and signed example pairs, exact recovery within numerical tolerance and preservation of the spherical constraints under rotation.

```sh
python reproducibility/phase1353_spherical_dne.py
python reproducibility/phase1353_figure.py
```

[Analysis](../reproducibility/phase1353_spherical_dne.py) · [Fold-by-fold predictions and circle deviations](../results/phase1353_spherical_dne/predictions.tsv) · [Summary by scale](../results/phase1353_spherical_dne/summary.json) · [Figure code](../reproducibility/phase1353_figure.py)
