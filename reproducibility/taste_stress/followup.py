"""Post-grid sensitivity checks. No extra phase numbers or new human observations."""
from pathlib import Path
import json
import sys
import numpy as np
from inputs import PANELS, RECIPES, OUT, sample, load_live
from models import forecasts, filt
from scipy.stats import t


def followup(data):
    result={}
    for panel in PANELS:
        recipes=[]
        for recipe in RECIPES:
            z,cut=sample(data,8,(recipe,panel,"Salty",10,2))
            recipes.append(z)
        def mean_gain(drop=None):
            vals=[]
            for z in recipes:
                use=z if drop is None else np.delete(z,drop,axis=0)
                y,_,_,r,s,_=forecasts(use,.2,.25)
                vals.append(np.mean((y-r)**2-(y-s)**2))
            return np.mean(vals)
        gain=mean_gain()
        deletes=np.array([mean_gain(i) for i in range(50)])
        se=np.sqrt(49*np.mean((deletes-deletes.mean())**2))
        half=t.ppf(.975,49)*se
        result[panel]=dict(gain=gain,refit_jackknife_se=se,
            refit_interval=[gain-half,gain+half],deleted_range=[deletes.min(),deletes.max()])
    result["carry_intervals"]=[]
    for lower,upper in [(.1,.9),(.3,.7),(.4,.6),(.45,.55)]:
        l,u=lower**2,upper**2
        c=2*l*u/(l+u)
        bound=(u-l)/(u+l)
        simulated=[]
        for r in np.linspace(lower,upper,2001):
            sym=filt([1,-1,0,0],r)[-1]
            value=filt([1,-1,-c,c],r)[-1]
            assert abs(value-(1-r)**2*(c-r*r))<1e-12
            simulated.append(abs(value/sym))
        assert abs(max(simulated)-bound)<1e-11
        result["carry_intervals"].append(dict(lower=lower,upper=upper,coefficient=c,
            max_relative_residue=bound,min_fraction_removed=1-bound))
    return result


if __name__=="__main__":
    folder=Path(sys.argv[2])/OUT
    info=followup(load_live(sys.argv[1]))
    prior=json.loads((folder/"summary.json").read_text())
    for name in PANELS:
        assert abs(prior[name]["raw_minus_chord"][0]-info[name]["gain"])<1e-12
    (folder/"followup.json").write_text(json.dumps(info,indent=1)+"\n")
