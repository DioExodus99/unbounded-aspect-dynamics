"""Does the order of the two stroking sessions matter?."""
import numpy as np
from perspective_body import hands
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    d=hands(root)
    a=d.loc[d.Firstcondition=="A","change3"].dropna().to_numpy()
    s=d.loc[d.Firstcondition=="S","change3"].dropna().to_numpy()
    rng=np.random.default_rng(119)
    delta=rng.choice(s,(3000,len(s))).mean(1)-rng.choice(a,(3000,len(a))).mean(1)
    return {"Synchronous-first ownership change":mean(s),"Asynchronous-first ownership change":mean(a),
            "Synchronous-first minus asynchronous-first":float(s.mean()-a.mean()),"Difference lower 95% bootstrap bound":float(np.quantile(delta,.025)),"Difference upper 95% bootstrap bound":float(np.quantile(delta,.975))}


if __name__ == "__main__":
    run(compute)
