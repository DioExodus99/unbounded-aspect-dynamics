# Phase 58 — Can a growing cluster replace its parts and keep a pattern?

Joe Lewis described a cluster that makes new particles, remakes earlier kinds, reaches a peak and then declines. We interpret a remade particle as a fresh particle occupying a site an older one vacated. If an existing particle simply ages, no birth or loss is counted. This is a mathematical model of the proposal. Whether a corresponding cluster exists in people, functions as an electrode, or releases particles requires physical observations.

## Why size can fall while production continues

Count four flows over the same interval. $A$ is fresh material at new sites, $R$ is fresh material replacing lost parts, $D$ is internal breakdown and $S$ is release from the cluster. Each loss is counted once, when it leaves the counted population. The balance is

$$N_{t+1}=N_t+A+R-D-S.$$

| Interval | Start | New additions | Replacements | Broken down | Released | End |
|---|---:|---:|---:|---:|---:|---:|
| Growth | 100 | 6 | 8 | 8 | 1 | 105 |
| Peak plateau | 105 | 2 | 10 | 9 | 3 | 105 |
| Decline | 105 | 2 | 8 | 11 | 4 | 100 |

In the example, the cluster makes 12 particles during the peak interval and 10 during decline. Its size falls when losses exceed production. The flows were chosen to illustrate a peak. Predicting *when* a real cluster peaks would require a measured production or loss rate over time.

The same decline would occur with 15 particles broken down internally and zero released. Even knowing production and size exactly fixes only the combined loss. Counts outside the cluster, linked to a source, would be needed to attribute losses to release. The model assumes no autonomous reproduction by the released parts.

## What is converted when a muscle moves?

Joe proposed tracking conversion when an active system's stores decline. The count balance measures the number of intact units. If one breaks down inside the cluster, its pieces can remain there. The count decreases by one, while the energy transferred as work or heat is a separate measurement in joules. A fall in the count alone cannot establish what powered a movement.

In human movement research, an electrode can record voltage differences from active muscle, as in electromyography, or deliver a pulse from a stimulator to excite a motor nerve. For voluntary movement the motor neuron supplies the initiating signal. Electrical excitation of the muscle fiber triggers calcium release. Myosin uses ATP to pull on actin and generate force, and ATP-dependent pumps help reset the system. Metabolism replenishes ATP. The recording electrodes in the dream experiment measured the electrical changes associated with eye rotation. [NINDS on electromyography](https://www.ninds.nih.gov/health-information/disorders/neurological-diagnostic-tests-procedures) · [NICE on functional electrical stimulation](https://www.nice.org.uk/guidance/htg178) · [Skeletal muscle energetics](https://www.ncbi.nlm.nih.gov/books/NBK537139/) · [Dream-tracking experiment](https://doi.org/10.1038/s41467-018-05547-0)

Lifting a bag increases its gravitational potential energy. Holding it motionless at the same height still costs the active muscles ATP and produces heat, even though the mechanical work on the stationary bag is zero. Both actions involve electrical signaling. The energy budget depends on the task. To attribute a movement's energy to the proposed cluster would require identifying its physical store, measuring its change in joules, and accounting for other energy inputs and outputs over the same interval. [Energetics of contraction](https://pubmed.ncbi.nlm.nih.gov/25880520/)

## What if the cluster is always doing something?

Joe added that the cluster could be in constant action. Interpret this as some part of the cluster carrying out a specified process throughout each phase. Different particles can take turns, and the rate can change. For a concrete calculation, use material turnover as the candidate activity. Model the earlier flows as continuous rates over one hour per phase. Fractions of a particle in the rate model describe aggregate flow.

During growth, peak and decline, the continuous version makes 14, 12 and 10 particles per hour and loses 9, 12 and 15 per hour, respectively. There is activity in all three phases. For comparison, carry out the same amount of production and loss at twice those rates for the first half of each hour and pause both for the second half. The two histories have the same hourly endpoints. At the plateau they have the **same size at every instant**, including during the pause:

| Peak interval starting at 105 | Production and loss per hour, first half | Production and loss per hour, second half | Size throughout | Fraction of hour with turnover |
|---|---|---|---:|---:|
| Continuous turnover | 12 made, 12 lost | 12 made, 12 lost | 105 | 100% |
| Turnover in a burst | 24 made, 24 lost | 0 made, 0 lost | 105 | 50% |

A perfect size record, even with an exact total of particles made and lost during the hour, cannot separate these two histories at the plateau. Time-resolved evidence of exchange could. These are stipulated rates. Real particles change in discrete events, so a biological test must say what counts as ongoing action, how long a pause would matter, and how reliably it could be detected. If the proposed activity is internal electrical signaling, that process needs its own measure: material turnover might pause while signaling continues.

This gives the original thing-or-action question a concrete candidate. A core could be a persistent organization maintained by the activity of changing parts. The count example shows that this arrangement is possible. To claim that this particular activity is necessary for experience would require a separate observation of experience and a test during a verified interruption of that activity. [Temporal sampling limits](PHASE_56_CONTINUITY_LIMITS.md)

## What can remain after the original material is gone?

Suppose a site holds a binary state such as left or right. It has probability $r$ of getting a new particle in a step. At replacement, the new particle takes its predecessor's current state with probability $c$. Otherwise it takes the opposite state. Unreplaced particles retain their state. Copying here is an assumption that some local mechanism passes information across replacement.

After $t$ steps the probability that the *original particle* remains is $M_t=(1-r)^t$. The probability that the *current state agrees with the initial state* is

$$F_t=\frac{1+[1-2r(1-c)]^t}{2}.$$

This follows because a site's state flips with probability $r(1-c)$ each step. Two flips restore the original value. For a pattern across $m$ independent maintained sites, the probability that every final state matches is $F_t^m$. This calculation applies to sites that remain in the cluster. Removing a site altogether can destroy its contribution sooner unless the information is duplicated elsewhere.

| Chance a replacement copies its predecessor | Original material after 10 steps | Individual states matching the initial state | Chance all 20 states match |
|---|---:|---:|---:|
| 100% | 10.74% | 100% | 100% |
| 99% | 10.74% | 98.04% | 67.25% |
| 50% (random replacement state) | 10.74% | 55.37% | 0.00073% |

The replacement probability was 20% per site per step in all three rows. These are exact model probabilities, rounded for display. In Joe's dual numerical convention, the direct readings are $[M_t\mid F_t]$ and the encoded form is $[M_t\mid 2^{F_t}]$. For the 99% copying example, $[0.10737\mid 1.97295]$ decodes to 10.74% original material and 98.04% state agreement. [Dual arithmetic](PHASE_52_DUAL_NUMERICAL_EQUIVALENCY.md)

## What would matter for the memory hypothesis?

Two clusters with the same size, production and loss can retain very different amounts of information. The missing quantity is how faithfully a replacement inherits a state that distinguishes one past event from another. A test would have to track both the turnover of the original material and the recovery of a specific, previously assigned detail. A count of new particles or a measure of energy alone cannot supply that comparison.

There is also a difference between **renewing an existing trace** and **recreating one after it was completely erased**. If two histories leave identical states in the entire cluster and its surroundings, any reader given only those states must make identical predictions for both histories. A surviving template elsewhere would change that conclusion. This is why rebuilding a familiar kind of particle, by itself, cannot explain retrieving a particular memory. [Phase 57 energy and information comparison](PHASE_57_ELECTRODES_ENERGY_AND_MEMORY.md)

[Recorded plan](https://github.com/DioExodus99/unbounded-aspect-dynamics/blob/65fdba05a2efb00229a27cc1df738e01c3fe4f8b/notes/PHASE_58_TURNOVER_PLAN.md) · [Python reproducer](../reproducibility/phase58_turnover.py) · [Full-precision results](../results/phase58_turnover.json)

The reproducer checks the closed form against an exact three-state recurrence. Run with Python 3:

```bash
python3 reproducibility/phase58_turnover.py
```
