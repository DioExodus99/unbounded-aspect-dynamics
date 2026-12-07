"""Measure latency from a displayed pure replay state to the first newly reported pure state."""
import hashlib
import re
from zipfile import ZipFile

import numpy as np
from scipy.io import loadmat
from phase86_constant_image import command, summary


def compute(root):
    path = root / "Behavioral.zip"
    with path.open("rb") as f:
        if hashlib.file_digest(f,"sha256").hexdigest() != "638386b5ec84e86d7cba5f824f34b971b82118f8b1fa4a57b9a42a7b51ff3ceb":
            raise ValueError("Unexpected replay dataset")
    subjects = []
    with ZipFile(path) as archive:
        for name in sorted(archive.namelist()):
            match = re.fullmatch(r"Behavioral/Alternation_Sub_Isoluminant_BR(\d+)_\d+\.mat",name)
            if not match or int(match[1]) == 12:
                continue
            with archive.open(name) as f:
                blocks = loadmat(f,simplify_cells=True)["SimulatedData"]
            latencies = []
            eligible = wrong = missing = 0
            for block in blocks if isinstance(blocks,list) else [blocks]:
                events = np.asarray(block["Simulated_key_press_stored"]).ravel()
                flips = np.asarray(block["Actual_flip_latencies"]).ravel()
                keys = np.asarray(block["key_press_stored"]).ravel()
                times = np.asarray(block["T_alternation"]).ravel()
                if len(flips)!=len(events) or len(times)!=len(keys) or (np.diff(flips)<0).any() or (np.diff(times)<0).any():
                    raise ValueError("Unaligned replay events")
                for i in range(1,len(events)-1):
                    if events[i-1]!=4 or events[i] not in (1,2):
                        continue
                    eligible += 1
                    in_window = (times>=flips[i]) & (times<flips[i+1]) & np.isin(keys,[1,2])
                    hits = np.flatnonzero(in_window)
                    if not len(hits):
                        missing += 1
                    elif keys[hits[0]] != events[i]:
                        wrong += 1
                    else:
                        latencies.append(times[hits[0]]-flips[i])
            subjects.append((eligible,wrong,missing,len(latencies),float(np.median(latencies)) if latencies else np.nan))
    items = np.asarray(subjects)
    medians = items[:,4]
    return {"people":len(subjects),"eligible":int(items[:,0].sum()),"wrong_first_pure":int(items[:,1].sum()),
            "no_new_pure_report":int(items[:,2].sum()),"correct_first_pure":int(items[:,3].sum()),
            "mean_personal_median_seconds":summary(medians[np.isfinite(medians)]),
            "median_of_personal_medians_seconds":float(np.nanmedian(medians))}


if __name__ == "__main__":
    command(compute)
