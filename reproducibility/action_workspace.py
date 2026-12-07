"""Group-level source spreadsheets of Luppi et al.; no independence assumed for edges."""
from functools import lru_cache
import numpy as np
import pandas as pd
from perspective_stats import checked

HASH={2:"f4797117c8567e452f945eff3d7970264a22b185a237d0ff533ec5d2561900f2",
      4:"00e9d1b99825dfc2305e1efbb04dd6e61a0426ddd02f718929f30adbae54677a",
      5:"4f95e95d78300d957d226fd9d76172a6576713ae5867e3074491703cb35c3163"}


@lru_cache(maxsize=18)
def sheet(root,figure,number):
    file=checked(root,f"elife-88173-fig{figure}-data1.xlsx",HASH[figure])
    v=pd.read_excel(file,sheet_name=number,header=None).to_numpy(float)
    assert np.isfinite(v).all()
    return v.ravel() if v.shape[1]==1 else v


def edges(a):
    assert a.shape[0]==a.shape[1] and np.allclose(a,a.T)
    return a[np.triu_indices(len(a),1)]


def overlap(a,b):
    return float((a&b).sum()/(a|b).sum())
