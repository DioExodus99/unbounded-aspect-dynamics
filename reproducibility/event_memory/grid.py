"""Exact grid for the two outputs and the outside observer."""
from fractions import Fraction as F
from itertools import product

from deck import DATA, write

ACCESS = tuple(F(i, 4) for i in range(5))
ACCURACY = tuple(F(i, 8) for i in range(4, 9))
LINK = ("minimum", "independent", "midpositive", "maximum")
QUESTIONS = (
    "How often does using the working log for prediction recover the bin compared with following the note?",
    "When does using the note for recall recover the original compared with following the working log?",
    "Could multiplying the two error rates misstate how often both answers are wrong?",
    "Which policy can an observer identify from both answers, compared with guessing?",
    "Beyond the more informative single answer, how much does seeing both improve identification?",
)


def components(access, p, q, relation, visible):
    lo, independent, hi = max(0, p+q-1), p*q, min(p,q)
    t = {"minimum":lo, "independent":independent,
         "midpositive":(independent+hi)/2, "maximum":hi}[relation]
    missing = 1-access
    log_success, note_success = 1-missing*(1-p), 1-missing*(1-q)
    gap = missing*abs(q-p)
    solo = (1+gap)/2
    joint = (1+missing*(p+q-2*t))/2 if visible else solo
    return [(log_success, note_success), (note_success, log_success),
            (missing*(1-p-q+t), (1-log_success)*(1-note_success)),
            (joint, F(1,2)), (joint, solo)]


def coordinates(u, v):
    den = 1+u*u+v*v
    xyz = (2*u/den, 2*v/den, 1-2/den)
    x,y,z = xyz
    assert x*x+y*y+z*z == 1 and (x/(1-z),y/(1-z)) == (u,v)
    return xyz


def generate():
    fields = ["phase","parent","access","log_accuracy","note_accuracy","error_law",
              "observer_route","node","question","first","second","difference","X","Y","Z"]
    group = []
    phase = 85205
    for a,p,q,k,visible in product(ACCESS,ACCURACY,ACCURACY,LINK,(False,True)):
        visibility = "visible" if visible else "hidden"
        setting = f"Original access {a}, log accuracy {p}, note accuracy {q}, joint correctness {k}, route {visibility}."
        root = phase
        for node, (u,v) in enumerate(components(a,p,q,k,visible),1):
            group.append((phase, "design" if node==1 else root, a,p,q,k,visibility,node,
                          QUESTIONS[node-1]+" "+setting, u,v,u-v,*coordinates(u,v)))
            phase += 1
        if len(group)==250:
            write(f"phases_{phase-250}_{phase-1}.tsv",fields,group)
            group.clear()
    assert not group and phase==90205


if __name__ == "__main__":
    generate()
