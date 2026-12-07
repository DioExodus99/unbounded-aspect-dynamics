"""Classify recorded cortical contacts by their published high-gamma switch contrast."""
import h5py
import numpy as np
from phase86_constant_image import command, checked, summary
from phase90_prior_stability import IMAGES


def contact_data(file, image, alpha=.05):
    base = file["Data/Subjects"]
    person = base["Electrodes/SubjectID"][:].ravel().astype(int)
    lobe = base["Electrodes/Lobe"][:].ravel().astype(int)
    table = base[f"SwitchMaintainAnalysis/{image}"]
    p, t = (table[k][:].ravel() for k in ("pValue","tStat"))
    if not np.all(np.isfinite(p) & np.isfinite(t)):
        raise ValueError("Missing contact statistics")
    return person, lobe, np.where(p < alpha, np.sign(t), 0).astype(int)


def compute(root):
    result = {}
    with h5py.File(checked(root,"Data.mat")) as f:
        for image in IMAGES:
            ids, lobes, category = contact_data(f,image)
            result[image] = {}
            for label, value in (("switch",1),("maintain",-1),("unclassified",0)):
                flag = category == value
                result[image][label] = {"contacts":int(flag.sum()),
                    "person_fraction":summary([flag[ids==i].mean() for i in np.unique(ids)])}
    return result


if __name__ == "__main__":
    command(compute)
