"""Numerical source checks on 1992 Tables 3/5 and 1995 Figure 3/Table 1 at 25 C."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from model import rate_fit
from run import HERE,OUT,tsv


def digitize(xy):
    # Pixels at (0,5), (1,5), (0,15) in the documented 3x Figure 3 crop.
    origin=np.array([76.,497.])
    basis=np.column_stack(([473.,2.],[-2.,-340.]))
    uv=np.linalg.solve(basis,(xy-origin).T).T
    return 2*uv[:,0],5+10*uv[:,1]


def run(out):
    out.mkdir(parents=True,exist_ok=True)
    salts=pd.read_csv(HERE/"source_aqueous.tsv",sep="\t")
    salts["lifetime_1992_ns"]=salts.K_1992_per_M/salts.kon_1992_per_M_ns
    salts["lifetime_1995_ns"]=1/salts.koff_1995_per_ns
    salts["ratio_1992_to_1995"]=salts.lifetime_1992_ns/salts.lifetime_1995_ns
    # These substitute literature K ranges for sensitivity only. The alternative
    # K estimates can refer to different operational definitions of association.
    lit={"MgSO4":(161,174),"CdSO4":(239,250),"Na2SO4":(4.5,5.3)}
    salts["alternative_K_low"]=[lit[s][0] for s in salts.salt]
    salts["alternative_K_high"]=[lit[s][1] for s in salts.salt]
    salts["lifetime_alternative_low_ns"]=salts.alternative_K_low/salts.kon_1992_per_M_ns
    salts["lifetime_alternative_high_ns"]=salts.alternative_K_high/salts.kon_1992_per_M_ns
    tsv(salts,out/"aqueous_check.tsv")
    pts=pd.read_csv(HERE/"figure3_markers.tsv",sep="\t")
    pts["free_sum_M"],pts["observed_rate_per_ns"]=digitize(pts[["pixel_x","pixel_y"]].to_numpy())
    systems=pd.read_csv(HERE/"source_systems.tsv",sep="\t").set_index("system")
    rows,held=[],[]
    for system,group in pts.groupby("system",sort=True):
        src=systems.loc[system]
        K=src.kon_per_M_ns/src.koff_per_ns
        xy=group[["pixel_x","pixel_y"]].to_numpy()
        x,r=digitize(xy)
        for geo in ("ordinary","sphere"):
            full=rate_fit(x,r,K,geo)
            errors=[]
            for j,row in enumerate(group.itertuples()):
                use=np.arange(len(x))!=j
                fit=rate_fit(x[use],r[use],K,geo)
                guess=fit["intercept"]+fit["kon"]*x[j]
                errors.append(abs(guess/r[j]-1))
                held.append(dict(system=system,geometry=geo,marker=row.marker,
                                 free_sum_M=x[j],observed_rate_per_ns=r[j],held_out_rate_per_ns=guess,
                                 abs_relative_error=errors[-1],boundary=fit["boundary"]))
            rng=np.random.default_rng(1995)
            jitter=[]
            for _ in range(1000):
                xj,rj=digitize(xy+rng.uniform(-2,2,size=xy.shape))
                jitter.append(rate_fit(xj,rj,K,geo)["lifetime_ns"])
            jl,jh=np.quantile(jitter,[.025,.975])
            rows.append(dict(system=system,geometry=geo,markers=len(x),K_from_1995_fit=K,
                             fitted_kon_per_M_ns=full["kon"],table_kon_per_M_ns=src.kon_per_M_ns,
                             conditional_lifetime_ns=full["lifetime_ns"],table_lifetime_ns=1/src.koff_per_ns,
                             mean_holdout_absolute_relative_rate_error=np.mean(errors),
                             digitization_low_ns=jl,digitization_high_ns=jh))
    tsv(pts,out/"figure3_points.tsv")
    tsv(pd.DataFrame(rows),out/"figure3_fits.tsv")
    tsv(pd.DataFrame(held),out/"figure3_holdout.tsv")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,default=OUT)
    run(p.parse_args().out)
