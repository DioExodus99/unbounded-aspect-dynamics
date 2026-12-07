"""Compare same-contact switch/maintenance categories across two different images."""
import h5py
import numpy as np
from phase86_constant_image import command, checked
from phase91_switch_activity import contact_data


def overlap(a, b):
    return int(np.sum((a==b) & (a!=0)))


def compute(root):
    with h5py.File(checked(root,"Data.mat")) as f:
        result = {}
        for alpha in (.05,.01):
            ids, lobes, a = contact_data(f,"Cube",alpha)
            _, _, b = contact_data(f,"FaceVase",alpha)
            strata = [np.where((ids==i) & (lobes==l))[0] for i,l in set(zip(ids.tolist(),lobes.tolist()))]
            observed = overlap(a,b)
            rng = np.random.default_rng(9297)
            null = []
            for _ in range(2000):
                perm = b.copy()
                for idx in strata:
                    perm[idx] = rng.permutation(b[idx])
                null.append(overlap(a,perm))
            result[str(alpha)] = {"observed_same_active_category":observed,
                "switch_on_both":int(np.sum((a==1)&(b==1))),"maintain_on_both":int(np.sum((a==-1)&(b==-1))),
                "classified_on_both":int(np.sum((a!=0)&(b!=0))),"contacts":len(a),
                "null_mean":float(np.mean(null)),"null95":np.quantile(null,[.025,.975]).tolist(),
                "permutation_tail":(1+int(np.sum(np.array(null)>=observed)))/(1+len(null))}
    return result


if __name__ == "__main__":
    command(compute)
