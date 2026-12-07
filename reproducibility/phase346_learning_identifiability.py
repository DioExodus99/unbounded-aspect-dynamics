"""Can learned response selection and changed sensory encoding give exactly the same reports."""
import numpy as np
from perspective_stats import run


def compute(root):
    p=np.array([.1,.7]);rng=np.arange(100)/100
    # One model changes the latent percept; the other uses the same condition-specific
    # probabilities at the reporting stage, with an unchanged latent sensory channel.
    sensory=(rng[None,:]<p[:,None]).astype(int)
    learned_report=(rng[None,:]<p[:,None]).astype(int)
    stable_latent=(rng[None,:]<np.array([.1,.1])[:,None]).astype(int)
    return {"Ordinary report agreement across both conditions":float(np.mean(sensory==learned_report)),"Sensory model change on independent ideal latent readout":float(np.diff(sensory.mean(1))[0]),"Report-only model change on ideal latent readout":float(np.diff(stable_latent.mean(1))[0])}


if __name__ == "__main__":
    run(compute)
