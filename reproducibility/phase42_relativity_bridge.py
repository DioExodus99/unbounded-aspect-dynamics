"""UAD Phase 42: reproducible standard-GR consistency check (not a new physics law).

Schwarzschild static clock comparison: elapsed proper time per common coordinate
interval is sqrt(1-2GM/(r*c**2)). Earth approximated as spherical and nonrotating.
No human consciousness, subjective experience or warp propulsion is modeled.
"""
from math import sqrt, isclose

G_N = 6.67430e-11       # m^3 kg^-1 s^-2, gravitational constant
C = 299_792_458.0      # m/s, exact
EARTH_M = 5.9722e24    # kg, approximate
EARTH_R = 6_371_000.0  # m, approximate
DAY_S = 86400.0        # seconds of common Schwarzschild coordinate time


def redshift_factor(r_m: float, mass_kg: float = EARTH_M) -> float:
    """dτ/dt for a static observer in the Schwarzschild exterior."""
    q = 2.0 * G_N * mass_kg / (r_m * C*C)
    if r_m <= 0 or q >= 1:
        raise ValueError('Radius must lie outside the Schwarzschild horizon.')
    return sqrt(1 - q)


def proper_time_advantage_ns(r_m: float, h_m: float) -> float:
    """Difference between higher and lower static clocks per coordinate day.

    Stable rationalization avoids cancellation of two rates near unity.
    """
    if h_m < 0:
        raise ValueError('Positive altitude separation required.')
    f1 = redshift_factor(r_m)
    f2 = redshift_factor(r_m + h_m)
    delta_q = 2 * G_N * EARTH_M * h_m / (r_m * (r_m+h_m) * C*C)
    return (delta_q / (f1 + f2)) * DAY_S * 1e9


def weak_field_ns(r_m: float, h_m: float) -> float:
    return (G_N * EARTH_M * h_m / (r_m*(r_m+h_m)*C*C)) * DAY_S * 1e9


def run_checks() -> float:
    h = 1000.0
    exact = proper_time_advantage_ns(EARTH_R,h)
    weak = weak_field_ns(EARTH_R,h)
    assert isclose(proper_time_advantage_ns(EARTH_R,0.0),0.0,abs_tol=1e-20)
    assert exact > 0.0
    assert isclose(exact,weak,rel_tol=1e-8)
    assert 9.0 < exact < 10.0
    print('GR static clock difference, 1 km separation: %.9f ns / coordinate day' % exact)
    print('Weak-field approximation: %.9f ns / coordinate day' % weak)
    print('UAD extension reproduces the *same* GR result when using GR dynamics; no novel UAD correction is specified.')
    return exact


if __name__ == '__main__':
    run_checks()
