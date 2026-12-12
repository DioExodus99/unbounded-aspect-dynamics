"""Computed models. All concentrations are illustrative mM. No participant inputs."""
from itertools import product
from math import exp, log
import numpy as np

R, T, F = 8.314462618, 310.15, 96485.33212
mv = 1000 * R*T / F


def voltage(k, na, p):
    return mv * log((k+p*na)/(140+p*12))


def work(k, na, v):
    # Positive reversible work required, kJ/mol of transport cycles.
    return (R*T*(3*log(na/12)+2*log(140/k))-F*v/1000)/1000


def ion(k, d, p, n, length, tau):
    base = voltage(k, n, p)
    high = voltage(k+d, n, p)
    alt = voltage(k, n+d/p, p)
    dv = high - base
    peak = dv*(1-exp(-length/tau))
    tail = peak*exp(-20/tau)
    ek = voltage(k+d,n,0)-voltage(k,n,0)
    wk, wn = work(k+d,n,high), work(k,n+d/p,alt)
    return np.array([
        (high, base),
        (ek, dv),
        (peak, dv),
        (tail, peak),
        (tail, dv*(1-exp(-(length+20)/tau))),
        (peak, (voltage(k,n+d,p)-base)*(1-exp(-length/tau))),
        (high, alt),
        (wk, wn),
        (wk, work(k,n,base)),
        (work(k+d,n,base+peak), wk)
    ])


def ions():
    for z in product([2.5,3,3.5,4,4.5],[.1,.2,.4,.6,.8],
                     [.01,.02,.04,.06,.08],[130,140,145,150],[5,10,20,40]):
        yield z, np.stack([ion(*z,t) for t in (10,5,20)])


def register(a, r, t, length, gap):
    # leaky integrator x' = r*x+(1-r)*u, input block then silence
    peak = a*(1-r**length)
    end = peak*r**gap
    hit = lambda x: int(x >= t - 1e-12)
    latch = hit(peak)
    gate = hit(end)
    # Current input is removed. A symmetric detector fires on either sign.
    # Reverse block order, spread same input mass, erase state, add a negative pulse.
    uniform = a*length/(length+gap)*(1-r**(length+gap))
    reverse_last = end*r-(1-r)*a
    return np.array([
        (peak, t),
        (end, t),
        (latch, gate),
        (end, peak),
        (end, uniform),
        (2*end, 0.),  # difference of signed traces vs unsigned threshold outputs
        (end, 0.),    # integrator after silence vs reset at cue offset
        (latch, 0.),  # register retained vs explicitly cleared
        (reverse_last, end*r),
        (hit(abs(reverse_last)),gate)
    ])


def memory():
    for z in product([.2,.4,.6,.8,1],[.2,.4,.6,.8,.95],
                     [.1,.25,.4,.55,.7],[1,2,4,8],[1,3,6,12]):
        yield z, np.stack([register(*z[:-1],z[-1]+i) for i in (0,-1,1)])
