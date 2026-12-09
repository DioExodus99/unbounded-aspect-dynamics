"""Post-registration design diagnostic for smaller effects and an imperfect assay."""
import argparse
from pathlib import Path
import numpy as np
from scipy.stats import t
from plan import OUT,write

def calculate():
    rows=[];crit=t.ppf(.975,31)
    for effect in (0.,.05,.10,.24):
        rng=np.random.default_rng(29173+round(100*effect))
        values={error:[] for error in (0.,.15,.30)}
        for batch in range(8):
            shape=(64,32,2,16);pr=np.array([.2,.8])[None,None,:,None]
            true=(rng.random(shape)<pr)
            report=(rng.random(shape)<(.5+np.array([-.15,.15])[None,None,:,None]+effect*(true-pr)))
            flip=rng.random(shape)
            for error,summary in values.items():
                observed=np.logical_xor(true,flip<error)
                n=observed.sum(3); y=report.sum(3); both=(observed&report).sum(3)
                per_num=(both-n*y/16).sum(2);per_den=(n-n*n/16).sum(2)
                den=per_den.sum(1);b=per_num.sum(1)/den
                se=np.sqrt(32/31*((per_num-b[:,None]*per_den)**2).sum(1))/den
                summary.extend(zip(b,b-crit*se,b+crit*se))
        for error,summary in values.items():
            a,lo,hi=np.array(summary).T
            rows.append(dict(true_effect=effect,symmetric_assay_error=error,replicates=len(a),
                             mean_estimate=f"{np.mean(a):.9f}",fraction_detected=f"{np.mean((lo>0)|(hi<0)):.9f}",
                             coverage_of_latent_effect=f"{np.mean((lo<=effect)&(effect<=hi)):.9f}"))
    return rows

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--output",type=Path,default=OUT/"design_sensitivity.tsv")
    write(p.parse_args().output,calculate())
