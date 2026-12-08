"""Source-family discrimination under a calibrated, species-selective reporter."""
from itertools import product
import numpy as np
from scipy.stats import binom


def project(x,y):
    den=1+x*x+y*y
    return np.stack([2*x/den,2*y/den,1-2/den],axis=-1)


def evaluate(n,probs,tag):
    k=np.arange(n+1)
    obs1=k[:,None]/n
    obs2=(k[None,:]/n if tag else np.zeros((1,1)))
    x,y=np.broadcast_arrays(obs1,obs2)
    target=(.8,.2) if tag else (0.,0.)
    masses=[];sphere=[];dne=[]
    for p,m in zip(probs,target):
        prob=binom.pmf(k,n,p)[:,None]
        if tag:prob=prob*binom.pmf(k,n,m)[None,:]
        masses.append(prob)
        # Product distributions have multiplicative square-root affinities.
        aff=(np.sqrt(x*p)+np.sqrt((1-x)*(1-p)))*(np.sqrt(y*m)+np.sqrt((1-y)*(1-m)))
        sphere.append(aff)
        dne.append(-np.linalg.norm(project(x,y)-project(np.asarray(p),np.asarray(m)),axis=-1))
    def accuracy(score):
        delta=score[0]-score[1]
        win=np.where(abs(delta)<=1e-12,.5,(delta>0).astype(float))
        return np.sum(win*masses[0]+(1-win)*masses[1])/2
    p,q=probs;u,v=target
    aff=np.clip((np.sqrt(p*q)+np.sqrt((1-p)*(1-q)))*(np.sqrt(u*v)+np.sqrt((1-u)*(1-v))),0,1)
    if p==q and u==v: aff=1.
    repeated=aff**n
    return dict(likelihood_accuracy=np.maximum(*masses).sum()/2,
                root_accuracy=accuracy(sphere),dne_accuracy=accuracy(dne),
                single_angle_deg=np.degrees(np.arccos(aff)),
                error_lower=repeated**2/(2*(1+np.sqrt(max(0,1-repeated**2)))),error_upper=repeated/2)


def families():
    rows=[]
    for (a,b),s,n in product(((.5,.5),(.8,.2),(.65,.35),(.8,.6),(1.,0.)),(.5,.75,.9,1.),(1,4,16)):
        response=lambda p:(1-s)+(2*s-1)*p
        for mode,probs,tag in (("blind",(.5,.5),False),("perfect_species",(a,b),False),
                               ("pump",(response(a),response(b)),False),
                               ("pump_and_marker",(response(a),response(b)),True)):
            rows.append(dict(family_A_name="Aster",family_B_name="Birch",family_A_Na=a,family_B_Na=b,pump_species_accuracy=s,ions=n,observation=mode,
                             positive_A=probs[0],positive_B=probs[1],**evaluate(n,probs,tag)))
    return rows
