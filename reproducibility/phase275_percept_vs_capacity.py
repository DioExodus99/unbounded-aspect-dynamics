"""Can the timing effect distinguish an integrated percept from an ability to respond."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"pulse")
    near=d[np.isclose(d.lag,0)|np.isclose(d.lag,np.pi)]
    away=d[np.isclose(d.lag,np.pi/2)|np.isclose(d.lag,3*np.pi/2)]
    return {"Near-peak reported synchrony":mean(near.groupby("person").answer.mean()),"At quadrature":mean(away.groupby("person").answer.mean()),"People providing binary answers at both":len(set(near.person)&set(away.person))}


if __name__ == "__main__":
    run(compute)
