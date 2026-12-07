"""Forward-session prediction of which interpretation a person favors."""
import h5py
import numpy as np
from scipy.stats import spearmanr
from phase86_constant_image import command, checked

IMAGES = ("Cube","FaceVase")


def compute(root):
    result = {}
    with h5py.File(checked(root,"Data.mat")) as f:
        for image in IMAGES:
            first, second, last = f[f"Data/Longitudinal/{image}Bias/z"][:]
            history = (first + second)/2
            valid = np.isfinite(history) & np.isfinite(last) & (last != 0) & (history != 0)
            history, last = history[valid], last[valid]
            target = last > 0
            # Population baseline learned only from earlier sessions of OTHER participants.
            baseline = np.array([np.mean(np.delete(history,i)>0)>.5 for i in range(len(history))])
            result[image] = {"people":len(last),"correct_own_past":int(((history>0)==target).sum()),
                             "correct_population_baseline":int((baseline==target).sum()),
                             "rank_correlation":float(spearmanr(history,last).statistic),
                             "actual_positive_fraction":float(target.mean())}
    return result


if __name__ == "__main__":
    command(compute)
