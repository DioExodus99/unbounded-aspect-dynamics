"""Which recordings actually enter the state test?."""
import numpy as np
from perspective_stats import mean
from action_models import sed,pair,state_cv
from perspective_stats import run


def compute(root):
    d=sed(root)
    return {"Awake eyes open recordings":int(d.state.eq("EO").sum()),"Awake eyes closed recordings":int(d.state.eq("EC").sum()),"Pre-awakening sedation recordings":int(d.state.eq("SED").sum()),"People":d.person.nunique(),"Finite prespecified feature cells":int(np.isfinite(d.select_dtypes("number")).sum().sum())}


if __name__ == "__main__":
    run(compute)
