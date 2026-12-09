# Does hydration still matter in a vacuum?

**Yes. An ion can carry water with it into a vacuum, and the number of attached waters can change how readily the cluster loses one.** The common-cause simulation in phases 26173–29172 tested an analysis with the hydration effect deliberately set to zero. Its apparent effect illustrates confounding. The experiment below provides independent physical evidence about a different outcome, water loss from an isolated cluster. This is a literature follow-up after the registered series. [Registered simulation](../results/experience_bridge/browse/phases_26173.md#phase-26177) · [Cooper, Chang & Williams, 2013](https://pubmed.ncbi.nlm.nih.gov/23808387/)

## A physical comparison with an answer

Cooper and colleagues prepared hydrated ions, cooled the ion cell to 133 K and let its pressure fall below $10^{-8}$ Torr. They selected clusters with specific numbers of waters and measured how readily radiation from the surroundings made them lose water. Potassium with 20 attached waters lost water more slowly than potassium with 21. Sodium did not show the same special stability at 20. These observations distinguish the effects of cluster size and ion species without a bulk liquid, a membrane or a human observer supplying a sensory report. [Paper](https://doi.org/10.1021/jp405147h) · [Author's methods and Figure 2.2, chapter 2](https://escholarship.org/uc/item/8s68p6d9)

For sodium clusters carrying 17–21 waters, the authors describe first-order loss rates of roughly 0.20–0.35 per second under their instrument conditions. At three seconds, the ordinary exponential survival model gives a fraction of parent clusters remaining of **0.350–0.549**. The corresponding probability angles in the project's spherical representation span **36.27°–47.80°**. The inverse transform recovers both endpoint probabilities. This calculation translates the published rate range into an observable quantity. It does not estimate an individual's water residence time in a living cell. [Rate range, section 2.3.2](https://escholarship.org/uc/item/8s68p6d9) · [Project's spherical probability representation](../reproducibility/experience_bridge/README.md)

```python
from math import asin, degrees, exp, isclose, radians, sin, sqrt

for loss_rate in (0.20, 0.35):
    survival = exp(-loss_rate * 3.0)
    angle = degrees(asin(sqrt(survival)))
    assert isclose(sin(radians(angle)) ** 2, survival)
    print(f"{loss_rate:.2f}/s  {survival:.3f} remaining  {angle:.2f} degrees")
```

## The eight questions

| Perspective | Question | Answer or discriminating observation |
| --- | --- | --- |
| Who | Which ions show the effect? | Potassium and sodium both carry water in the instrument. They differ in which cluster sizes resist water loss. |
| What | What does “hydration has an effect” mean here? | Changing the initial number of waters can change the measured rate of losing a water molecule. |
| Where | Where did the comparison take place? | In a cold, evacuated ion cell with size-selected clusters and residual gas. |
| Why | Why compare 20 waters with 21? | With the same central ion, the change tests whether one extra water alters cluster stability. Sodium provides a separate ion comparison. |
| When | When can a truly isolated cluster acquire a fresh external water? | Only when a water from outside reaches it. A bare ion with no water available has no water to attach. |
| How | How could we distinguish losing one from replacing one? | Measure the parent and daughter masses. To test replacement, supply oxygen-isotope-labeled water and identify labeled clusters at the original water count. |
| If | If the final water count stays the same, did the same waters stay? | Count alone leaves that unknown. A newly incorporated oxygen label at the same count identifies net replacement, subject to controls for residual label and competing reactions. |
| Can | Can the vacuum result tell us what someone tastes? | It establishes a measurable property of an isolated cluster. Connecting hydration to a person's report requires measurements on the same sensory trial. |

## A follow-up on detachment and replacement

A controlled gas-phase comparison could hold the central ion, initial water count, temperature and observation time fixed. Compare matched preparations in a dry background, ordinary water vapor and oxygen-18-labeled water vapor at matched water exposures in the two vapor arms. Measure three fractions separately over time: surviving parent with original isotopes, smaller clusters, and clusters with the original count carrying a new oxygen label. Include an initially bare-ion control and measure background water and natural isotope abundances. A dry cluster can lose water by absorbing energy. An incoming labeled water at unchanged count demonstrates turnover under the exposure. A single endpoint cannot determine whether loss or arrival occurred first. Prior work has already tested evaporation and reactions with heavy water in size-selected clusters. [Prior gas-phase evaporation and isotope work](https://doi.org/10.1016/j.ijms.2012.07.017)

A parallel sensory question is whether local hydration adds predictive information about perceived saltiness when salt dose and carrier are held fixed. The vacuum experiment shows that the proposed physical variable can matter in isolation. The missing observation in the sensory study remains a validated local readout on the person's own trial. [Prospective sensory test](../reproducibility/experience_bridge/PAIRED_STUDY.md)
