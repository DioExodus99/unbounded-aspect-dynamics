#!/usr/bin/env python3
"""Phase 44: phasing counterexamples and WKB barrier sanity calculations.

All cases are analytic/toy models. No EEG, brain, human subject, or physical
tunneling experiment is analyzed. Uses only the Python standard library.
"""
import cmath
import json
import math

HBAR = 1.054571817e-34  # J s
ELECTRON_MASS = 9.1093837139e-31  # kg
EV = 1.602176634e-19  # J, exact by definition


def phase_order_parameter(phases):
    """Kuramoto order magnitude: |mean(exp(1j * phase))|."""
    if not phases:
        raise ValueError("Need at least one phase")
    return abs(sum(cmath.exp(1j*p) for p in phases)/len(phases))


def phase_locking_value(phase_differences):
    """PLV across a set of time samples or trials."""
    return phase_order_parameter(phase_differences)


def toy_wpli(phase_differences):
    """wPLI for unit-amplitude cross-spectra; NOT an EEG estimator.

    Return None for exact zero imaginary cross-spectrum: 0/0 is undefined.
    """
    if not phase_differences:
        raise ValueError("Need phase differences")
    imaginary = [math.sin(p) for p in phase_differences]
    denominator = sum(abs(v) for v in imaginary)
    if denominator < 1e-12:
        return None
    return abs(sum(imaginary))/denominator


def wkb_attenuation_exponent(mass_kg, width_m, barrier_minus_energy_j):
    """Leading rectangular-barrier WKB exponent 2 L sqrt(2 m DeltaE)/hbar.

    Valid only under a specified one-dimensional, approximately coherent,
    nonrelativistic particle/barrier approximation. This is NOT a body model.
    """
    if mass_kg <= 0 or width_m <= 0 or barrier_minus_energy_j <= 0:
        raise ValueError("Mass, width, and energy difference must be positive")
    return 2*width_m*math.sqrt(2*mass_kg*barrier_minus_energy_j)/HBAR


def calculate():
    synchronized = [0.0]*4
    balanced = [0.0, math.pi/2, math.pi, 3*math.pi/2]
    common_source_lags = [0.0]*64
    shifted_lags = [math.pi/4]*64
    balanced_lags = balanced*16

    electron_exponent = wkb_attenuation_exponent(
        ELECTRON_MASS, 1e-9, EV)
    artificial_macro_exponent = wkb_attenuation_exponent(
        1.0, 0.1, 1.0)

    return {
        "status": "analytical_toy_checks_only",
        "human_eeg_evaluated": False,
        "consciousness_mechanism_established": False,
        "synchronized_four_phase_order": phase_order_parameter(synchronized),
        "balanced_four_phase_order": phase_order_parameter(balanced),
        "common_source_exact_zero_lag_plv": phase_locking_value(common_source_lags),
        "common_source_exact_zero_lag_toy_wpli": toy_wpli(common_source_lags),
        "fixed_nonzero_lag_plv": phase_locking_value(shifted_lags),
        "fixed_nonzero_lag_toy_wpli": toy_wpli(shifted_lags),
        "balanced_lag_plv": phase_locking_value(balanced_lags),
        "balanced_lag_toy_wpli": toy_wpli(balanced_lags),
        "electron_1nm_1eV_wkb_attenuation_exponent": electron_exponent,
        "electron_1nm_1eV_wkb_exp_only": math.exp(-electron_exponent),
        "artificial_1kg_10cm_1J_exponent": artificial_macro_exponent,
        "artificial_1kg_10cm_1J_log10_exp_only": -artificial_macro_exponent/math.log(10),
        "macroscopic_barrier_model_physically_appropriate": False,
        "interpretation": (
            "Perfect synchrony can arise from identical common input without "
            "demonstrated direct interaction or awareness. WKB's one-body "
            "barrier model must not be treated as a human-walking-through-walls model."
        ),
    }


def self_test():
    values = calculate()
    assert abs(values["synchronized_four_phase_order"]-1) < 1e-12
    assert values["balanced_four_phase_order"] < 1e-12
    assert abs(values["common_source_exact_zero_lag_plv"]-1) < 1e-12
    assert values["common_source_exact_zero_lag_toy_wpli"] is None
    assert abs(values["fixed_nonzero_lag_plv"]-1) < 1e-12
    assert abs(values["fixed_nonzero_lag_toy_wpli"]-1) < 1e-12
    assert values["balanced_lag_plv"] < 1e-12
    assert values["balanced_lag_toy_wpli"] < 1e-12
    assert 10 < values["electron_1nm_1eV_wkb_attenuation_exponent"] < 11
    assert values["artificial_1kg_10cm_1J_exponent"] > 1e30
    for f in (phase_order_parameter, phase_locking_value, toy_wpli):
        try:
            f([])
        except ValueError:
            pass
        else:
            raise AssertionError("Empty input must be rejected: "+f.__name__)
    try:
        wkb_attenuation_exponent(1, -1, 1)
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid barrier must be rejected")
    return True


if __name__ == "__main__":
    self_test()
    print(json.dumps(calculate(), indent=2))
