"""Can two opposite phases of a periodic stimulus both appear synchronous."""
import numpy as np
from scipy.stats import spearmanr
from timing_transients import records, by_person, mean, heldout
from perspective_stats import run


def compute(root):
    d=records(root,"pulse")
    def at(a):return by_person(d,np.isclose(d.lag,a))
    return {"Coincident phase":mean(at(0)),"Half-cycle inversion":mean(at(np.pi)),"Quarter-cycle shift":mean(at(np.pi/2)),"Inverted minus quarter-cycle":mean(at(np.pi)-at(np.pi/2))}


if __name__ == "__main__":
    run(compute)
