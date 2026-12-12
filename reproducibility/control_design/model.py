"""Synthetic five-observation experiments. All odds shifts are design assumptions."""
from pathlib import Path
from itertools import combinations
import hashlib
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
START=405205
CAUSE=['cue not recovered','goal not adopted','wrong object selected','change spreads','report unavailable']
SHORT=['cue','goal','selection','spread','report']
PAIRS=list(combinations(range(5),2))
# Latent events are target only, other only, both, no attempt, missed cue, lost scene, unavailable.
FORMATS=['strict hit','any hit','scene detail','attempt history','full account']
CODES=np.array([[0,1,1,1,1,1,2],[0,1,0,1,1,1,2],[0,1,2,3,3,4,5],
                [0,0,0,1,2,3,4],[0,1,2,3,4,5,6]])
READINGS=['selective / everything else / unknown','target changed even if both / other / unknown',
          'target / other / both / neither / lost / unknown',
          'attempt / no attempt / missed cue / lost / unknown',
          'target / other / both / no attempt / missed cue / lost / unknown']
METHODS=['ordinary','conditional','half','joint','log','conditional_log']
WORLDS=['nominal','weak cue','scene loss','spillover','label errors','nonresponse',
        'response reversed','weak interventions','equal availability','null']
# Additive log-odds shifts on cue, goal, selection, containment and report.
# Slot 0 is the shared neutral reference. These are model interventions, not established effects.
PROBES=[
('neutral',0,0,0,0,0),
('repeat cue',1.20,.10,.20,0,-.10),
('short cue',.50,.20,-.30,0,.25),
('preview objects',.70,0,.60,.20,.05),
('change word order',-.45,.05,-.35,.10,.10),
('pair word with tone',.90,-.20,.10,-.25,.05),
('cue distractor',-.75,-.20,-.60,.05,-.15),
('recognition reminder',.80,.40,0,0,.30),
('unpredictable cue',-.50,.35,-.10,.05,-.30),
('repeat color only',.35,-.05,-.10,-.65,.15),
('delayed instruction',-.90,-.30,.15,-.05,-.40),
('rehearse intent',.10,1.25,.20,.10,0),
('passive observation',.05,-1.60,-.20,-.25,.10),
('choose target',-.15,.85,.45,-.10,.15),
('switch intent',-.20,-.75,-.50,-.15,-.10),
('precommit',.25,1.00,.05,0,-.15),
('competing goal',-.20,-1.00,.05,-.35,-.20),
('postpone action',-.35,-.40,.20,.15,-.25),
('signal readiness',.05,.75,.10,.05,.50),
('reverse rule',0,-.45,-.85,.10,-.25),
('no change instruction',.20,-1.15,.05,.60,0),
('separate objects',.05,.05,.85,.55,.10),
('match shapes',0,0,-1.10,-.30,.10),
('shared surface',0,.05,-.20,-1.15,.05),
('protect second object',.10,-.15,.20,1.35,-.10),
('target outline',.05,0,1.25,.25,.05),
('change whole scene',.10,.20,-.15,-1.50,-.10),
('swap object positions',-.05,-.05,-1.20,.10,-.05),
('alternate colors',-.15,.05,.50,-.75,-.25),
('add boundary',0,-.05,.35,1.00,.15),
('remove background',0,.05,.40,-.15,.50),
('immediate probe',0,.05,.05,.05,1.15),
('delayed report',-.10,0,0,-.05,-1.30),
('describe first',0,.15,0,.05,.40),
('object checklist',.15,0,.25,.10,.85),
('split report',0,-.10,0,.15,-.60),
('confidence first',.05,-.20,.10,0,-.55),
('allow uncertain',0,.05,.05,.05,-.85),
('recall goal first',.30,.35,-.10,0,.45),
('one word response',-.05,0,-.30,-.25,1.25),
('retell after distractor',-.30,-.05,-.10,-.20,-1.45)]
SHIFTS=np.array([r[1:] for r in PROBES])
assert SHIFTS.shape==(41,5) and len(np.unique(SHIFTS,axis=0))==41


def family(f):
    return *PAIRS[f//5], f%5


def arms(i):
    return [0,1+i//1000,11+(i//100)%10,21+(i//10)%10,31+i%10]


def worlds(a,b):
    # Each rival has one weak step. Under the neutral arm the selective rate agrees exactly.
    rate=np.full((2,5),.9)
    rate[0,a]=rate[1,b]=.45
    base=np.log(rate/(1-rate))[:,None,:]
    for j in range(10):
        x=base+SHIFTS[None,:,:]*(.25 if j==7 else 1)
        if j==1: x[:,:,0]-=1.4
        if j==3: x[:,:,3]-=1.5
        c,g,s,k,r=np.moveaxis(1/(1+np.exp(-x)),2,0)
        if j==5: r*=.60
        if j==6: r=r[::-1].copy()
        if j==8: r=np.broadcast_to(r.mean(0),r.shape)
        lost=.36 if j==2 else .05
        z=r*(1-lost)
        p=np.stack([z*c*g*s*k,z*c*g*(1-s),z*c*g*s*(1-k),z*c*(1-g),z*(1-c),r*lost,1-r],2)
        if j==4:
            p[:,:,[0,1,2]] = .55*p[:,:,[0,1,2]] + .15*p[:,:,[0,1,2]].sum(-1,keepdims=True)
        if j==9: p[:]=p.mean(0)
        assert np.min(p)>0 and np.allclose(p.sum(2),1,atol=1e-14,rtol=0)
        yield p


def scores(p):
    # Class-specific prototypes; final category is always unreported.
    u=p[...,:-1]/p[...,:-1].sum(axis=-1,keepdims=True)
    zero=np.zeros_like(p[...,-1:])
    conditional=np.concatenate([np.sqrt(u),zero],axis=-1)
    joint=np.sqrt(p)
    return np.stack([p-.5*(p*p).sum(axis=-1,keepdims=True),conditional,
                     .5*(joint+conditional),joint,np.log(p),
                     np.concatenate([np.log(u),zero],axis=-1)],axis=-2)


def tables(f):
    a,b,m=family(f)
    probs=np.array(list(worlds(a,b)))
    codes=CODES[m]
    q=probs[0]@np.eye(codes.max()+1)[codes]
    z=scores(q)
    coeff=np.rint((z[0]-z[1])[:,:,codes]*1000000)
    assert np.max(abs(coeff))<2**28
    cut=np.floor(probs.cumsum(-1)[...,:-1]*2**32)
    assert np.all(np.diff(cut,axis=-1)>0) and np.max(cut)<2**32
    return cut.astype('<u4'),coeff.astype('<i4'),q


def build(path):
    with path.open('wb') as w:
        for f in range(50):
            cut,coeff,q=tables(f)
            w.write(cut.tobytes())
            w.write(coeff.tobytes())
    assert path.stat().st_size==1328400
    print(hashlib.sha256(path.read_bytes()).hexdigest())


if __name__=='__main__':
    import sys
    build(Path(sys.argv[1]))
