#!/usr/bin/env python3
"""Phase 43: Weak-field feasibility of a movable laboratory gravity source.

This is a calculation from standard Newtonian gravity / general relativity,
not a new UAD law, a physical experiment, or a demonstration of warp control.

Conditions: a compact spherical 1000 kg source, two static readout locations
on its radial line, outside the source, at 1.0 and 1.1 m from its center.
A far configuration places the same mass 3.0 and 3.1 m from those locations.
Earth, rotations, motion during source repositioning, nearby sources, and
instrumental artifacts are omitted; assume the source rests during each read.
"""
import argparse
import json
from decimal import Decimal, getcontext

getcontext().prec = 60
D = Decimal
G = D("6.67430e-11")  # SI, CODATA 2022
C = D("299792458")  # m/s, exact
DAY = D("86400")
SIGMA_JILA_2022 = D("7.6e-21")  # Nature 2022 result; scale comparison only


def delta_acceleration(mass_kg, r1_m, r2_m):
    """Difference in radial Newtonian acceleration magnitudes, near minus far."""
    m, r1, r2 = map(D, (mass_kg, r1_m, r2_m))
    if m < 0 or r1 <= 0 or r2 <= r1:
        raise ValueError("Require mass >= 0 and 0 < r1 < r2.")
    return G*m*(D(1)/(r1*r1) - D(1)/(r2*r2))


def weak_redshift(mass_kg, r1_m, r2_m):
    """Fractional frequency of far static clock relative to near clock, weak field."""
    m, r1, r2 = map(D, (mass_kg, r1_m, r2_m))
    if m < 0 or r1 <= 0 or r2 <= r1:
        raise ValueError("Require mass >= 0 and 0 < r1 < r2.")
    return G*m*(D(1)/r1 - D(1)/r2)/(C*C)


def schwarzschild_redshift(mass_kg, r1_m, r2_m):
    """Stable static Schwarzschild dτ/dt difference in ideal exterior vacuum.

    This is a consistency check for *each isolated, stationary spherical source*,
    not a full dynamical spacetime describing a mass being physically moved.
    """
    m, r1, r2 = map(D, (mass_kg, r1_m, r2_m))
    if m < 0 or r1 <= 0 or r2 <= r1:
        raise ValueError("Require mass >= 0 and 0 < r1 < r2.")
    q1 = D(2)*G*m/(r1*C*C)
    q2 = D(2)*G*m/(r2*C*C)
    if q1 >= 1:
        raise ValueError("Both static positions must be outside the horizon.")
    a, b = (D(1)-q1).sqrt(), (D(1)-q2).sqrt()
    return (q1-q2)/(a+b)


def calculate():
    mass = D("1000")
    near = (D("1.0"), D("1.1"))
    far = (D("3.0"), D("3.1"))
    a1, a2 = (delta_acceleration(mass, *p) for p in (near, far))
    z1, z2 = (weak_redshift(mass, *p) for p in (near, far))
    sz1, sz2 = (schwarzschild_redshift(mass, *p) for p in (near, far))
    return {
        "model": "standard_gr_newtonian_weak_field_no_UAD_correction",
        "experiment_performed": False,
        "source_mass_kg": str(mass),
        "near_source_radii_m": [str(p) for p in near],
        "far_source_radii_m": [str(p) for p in far],
        "near_differential_acceleration_m_s2": float(a1),
        "far_differential_acceleration_m_s2": float(a2),
        "source_modulated_differential_acceleration_m_s2": float(a1-a2),
        "near_differential_acceleration_microgal": float(a1/D("1e-8")),
        "source_modulated_differential_acceleration_microgal": float((a1-a2)/D("1e-8")),
        "near_clock_fractional_frequency_shift": float(z1),
        "far_clock_fractional_frequency_shift": float(z2),
        "modulated_clock_fractional_frequency_shift": float(z1-z2),
        "near_clock_difference_zeptoseconds_per_coordinate_day": float(z1*DAY/D("1e-21")),
        "near_exact_schwarzschild_rate_difference": float(sz1),
        "far_exact_schwarzschild_rate_difference": float(sz2),
        "clock_2022_JILA_uncertainty_comparison_only": float(SIGMA_JILA_2022/z1),
        "reported_novel_effect": False
    }


def self_test():
    assert delta_acceleration(0, 1, D("1.1")) == 0
    assert weak_redshift(0, 1, D("1.1")) == 0
    assert schwarzschild_redshift(0, 1, D("1.1")) == 0
    assert delta_acceleration(2000, 1, D("1.1")) == 2*delta_acceleration(1000, 1, D("1.1"))
    assert weak_redshift(2000, 1, D("1.1")) == 2*weak_redshift(1000, 1, D("1.1"))
    assert delta_acceleration(1000, 1, D("1.1")) > delta_acceleration(1000, 3, D("3.1")) > 0
    assert weak_redshift(1000, 1, D("1.1")) > weak_redshift(1000, 3, D("3.1")) > 0
    assert abs(schwarzschild_redshift(1000, 1, D("1.1"))/weak_redshift(1000, 1, D("1.1"))-1) < D("1e-20")
    earth = schwarzschild_redshift(D("5.9722e24"), D("6371000"), D("6372000"))*DAY
    assert D("9.4e-9") < earth < D("9.5e-9")
    try:
        delta_acceleration(1, 2, 1)
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid geometry must be rejected")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--self-test", action="store_true")
    args = p.parse_args()
    self_test()
    if args.self_test:
        print("Phase 43 standard-physics checks: PASS")
    else:
        print(json.dumps(calculate(), indent=2))
