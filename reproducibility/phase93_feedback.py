"""Compare temporal-to-occipital and reverse modulation with participant-level denominators."""
import h5py
import numpy as np
from phase86_constant_image import command, checked, summary
from phase90_prior_stability import IMAGES


def compare(file, image, field, upper=975):
    base = file["Data/Subjects"]
    ids, lobes = (base["Electrodes/"+k][:].ravel().astype(int) for k in ("SubjectID","Lobe"))
    # MATLAB array is [to, from]. HDF5 stores the dimensions reversed.
    ranks = base[f"Granger/{field}/{image}/Temporal/Rank_PreferredMinusNonPreferred_IndividualBias"][:].T
    per_person = []
    for i in np.unique(ids):
        temporal = np.where((ids==i) & (lobes==2))[0]
        occipital = np.where((ids==i) & (lobes==4))[0]
        feedback = ranks[np.ix_(occipital,temporal)].ravel()
        forward = ranks[np.ix_(temporal,occipital)].T.ravel()
        valid = np.isfinite(feedback) & np.isfinite(forward)
        if valid.any():
            a, b = feedback[valid], forward[valid]
            per_person.append([valid.sum(), (a>upper).sum(), (b>upper).sum(),
                               (a<1000-upper).sum(), (b<1000-upper).sum()])
    data = np.array(per_person)
    n, pf, pu, nf, nu = data.T
    # Positive signed differences favor the direction proposed in the paper.
    preferred = (pf-pu)/n
    nonpreferred = (nu-nf)/n
    return {"people":len(n),"pairs":int(n.sum()),"max_person_share_pairs":float(n.max()/n.sum()),
            "counts_pref_feedback_pref_forward_nonpref_feedback_nonpref_forward":data[:,1:].sum(axis=0).tolist(),
            "preferred_feedback_excess":summary(preferred),"nonpreferred_forward_excess":summary(nonpreferred),
            "pooled_preferred_excess":float((pf-pu).sum()/n.sum()),
            "pooled_nonpreferred_excess":float((nu-nf).sum()/n.sum()),
            "people_with_positive_excess":[int(sum(preferred>0)),int(sum(nonpreferred>0))]}


def compute(root):
    with h5py.File(checked(root,"Data.mat")) as f:
        return {image:compare(f,image,"Preferred_NonPreferred") for image in IMAGES}


if __name__ == "__main__":
    command(compute)
