# Phase 84 — Recovery after a neuronal spike

Can an identical input produce a different output because the membrane has recently fired? We applied two identical 1 ms current pulses of 20 µA/cm² to a simulated Hodgkin–Huxley membrane, starting at rest. The model tracks sodium activation and inactivation, potassium activation and leakage in a single compartment, using classic squid-axon kinetics at their reference temperature. A spike is an upward crossing of 0 mV. [Original paper](https://doi.org/10.1113/jphysiol.1952.sp004764) · [Model description](https://www.imagwiki.nibib.nih.gov/physiome/jsim/models/webmodel/NSR/hodgkinhuxley1952)

At onset spacings of 2, 4, 6, 8 and 10 ms, the two pulses produced one spike in total. At 12, 15, 20 and 30 ms they produced two. Halving the integration step from .02 to .01 ms preserved every spike count. The tested transition lies between 10 and 12 ms under these parameters. This is a concrete form of recent-history dependence in an excitable membrane. A human cortical circuit can have different channels, temperatures and recovery times.

Run `python reproducibility/phase84_spike_recovery.py` from the repository root. [Calculation](../reproducibility/phase84_spike_recovery.py) · [Numerical results](../results/phase84_spike_recovery.json)
