"""Paired pulses in a canonical single-compartment Hodgkin-Huxley membrane."""
import math
from phase83_ion_gradient import output


def ratio(x):
    return 1.0 if abs(x) < 1e-10 else x / (-math.expm1(-x))


def rates(v):
    return (ratio((v + 40) / 10), 4 * math.exp(-(v + 65) / 18),
            .07 * math.exp(-(v + 65) / 20), 1 / (1 + math.exp(-(v + 35) / 10)),
            .1 * ratio((v + 55) / 10), .125 * math.exp(-(v + 65) / 80))


def derivative(state, current):
    v, m, h, n = state
    am, bm, ah, bh, an, bn = rates(v)
    sodium = 120 * m**3 * h * (v - 50)
    potassium = 36 * n**4 * (v + 77)
    leak = .3 * (v + 54.387)
    return (current - sodium - potassium - leak, am*(1-m) - bm*m,
            ah*(1-h) - bh*h, an*(1-n) - bn*n)


def spikes(pulses, dt=.02):
    am, bm, ah, bh, an, bn = rates(-65)
    state = (-65, am/(am+bm), ah/(ah+bh), an/(an+bn))
    times = []
    end = max(start + width for start, width, _ in pulses) + 25
    for step in range(math.ceil(end / dt)):
        mid = (step + .5) * dt
        current = sum(amp for start, width, amp in pulses if start <= mid < start+width)
        k1 = derivative(state, current)
        half = tuple(v + dt*d/2 for v, d in zip(state,k1))
        k2 = derivative(half, current)
        next_state = tuple(v + dt*d for v,d in zip(state,k2))
        if state[0] < 0 <= next_state[0]:
            times.append(round(dt*(step - state[0]/(next_state[0]-state[0])), 3))
        state = next_state
    return times


def compute():
    intervals = (2, 4, 6, 8, 10, 12, 15, 20, 30)
    return {str(dt): {str(gap): spikes([(5,1,20),(5+gap,1,20)], dt) for gap in intervals}
            for dt in (.02, .01)}


if __name__ == "__main__":
    output(compute())
