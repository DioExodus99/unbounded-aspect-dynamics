"""Test temporal summation with equal injected charge at each spacing."""
from phase83_ion_gradient import output
from phase84_spike_recovery import spikes


def compute():
    results = {}
    for amplitude in (3, 4, 5, 6):
        trials = {"single": spikes([(5, 1, amplitude)])}
        for gap in (1, 2, 3, 5, 10, 20):
            pulses = [(5, 1, amplitude), (5 + gap, 1, amplitude)]
            coarse, fine = spikes(pulses), spikes(pulses, .01)
            if len(coarse) != len(fine):
                raise ValueError("Spike count changed at finer resolution")
            trials[str(gap)] = fine
        results[str(amplitude)] = trials
    return results


if __name__ == "__main__":
    output(compute())
