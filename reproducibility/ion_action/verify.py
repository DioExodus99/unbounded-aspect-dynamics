"""Independent reading of all phase outputs and optional adaptive membrane cross-check."""
import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import acos, comb, degrees, exp, sqrt
from pathlib import Path
import re

import numpy as np
import pandas as pd


def data(out,name):
    return pd.read_csv(out/(name+".tsv"),sep="\t")


def pages(out,notes):
    manifest=data(out,"phase_manifest")
    assert list(manifest.phase)==list(range(3955,5555))
    count=0
    for file in sorted(notes.glob("phases_*.md")):
        text=file.read_text()
        for n,block in re.findall(r"## Phase (\d+)\n(.*?)(?=## Phase |\Z)",text,re.S):
            row=manifest[manifest.phase==int(n)].iloc[0]
            assert row.path.endswith(file.name+"#phase-"+n)
            sequence=re.findall(r"^- (\w+) .*\?$",block,re.M)
            assert sequence==["Who","What","Where","Why","When","How","If"]
            count+=1
    assert count==1600


def forecasts(out):
    inp=data(out,"eeg_inputs").set_index("phase")
    preds=data(out,"forecasts")
    assert len(preds)==554*18 and preds.groupby("phase").size().eq(18).all()
    scores=data(out,"scores").set_index(["target","endpoint","model"])
    for key,rows in preds.groupby(["target","endpoint","model"]):
        v=rows.join(inp[["report","group"]],on="phase").dropna(subset=["report"]).copy()
        y=(v.report==2) if key[1]=="detail" else (v.report>=1)
        losses=((v.p-y)**2).groupby(v.group).mean()
        sc=scores.loc[key]
        assert len(v)==sc.n and len(losses)==sc.people and abs(losses.mean()-sc.brier)<2e-11
        if key[2].endswith("_signed"):
            assert abs(((v.reversed_target_p-y)**2).groupby(v.group).mean().mean()-sc.reverse_target_brier)<2e-11
    for x in data(out,"contrasts").itertuples():
        assert abs(scores.loc[(x.target,x.endpoint,x.first),"brier"]-scores.loc[(x.target,x.endpoint,x.second),"brier"]-x.delta)<2e-11


def relay_cluster(out):
    for r in data(out,"transport").itertuples():
        count={"single":1,"pair":2,"periodic":4,"irregular":4}[r.pattern]
        assert r.activity_events==(r.hops+1)*count and r.cut_events==(r.hops//2+1)*count
        assert r.first_arrival==1+r.hops*r.delay and r.carrier_source_labels==count and r.relay_source_labels==0
    frame=data(out,"clusters")
    assert len(frame)==100
    for r in frame.itertuples():
        xs=[r.halfwidth_nm*(2*i/19-1) for i in range(20)]
        charges=[(2 if r.composition in ("Mg","Ca") else (-1 if r.composition=="KCl" and i>=10 else 1)) for i in range(20)]
        for probe,col in ((-8,r.left),(8,r.right)):
            lam=.304*(1000/r.background_mM)**.5
            v=sum(q*exp(-abs(probe-x)/lam)/abs(probe-x) for x,q in zip(xs,charges))
            assert abs(v-col)<1e-10
        assert np.allclose(np.array([r.left_unit,r.right_unit])*r.vector_norm,[r.left,r.right],atol=1e-11)
        d={"K":1.960,"Na":1.330,"Ca":.793,"Mg":.705,"KCl":(1.960+2.030)/2}[r.composition]
        assert abs(12*d-r.free_pair_growth_nm2)<1e-10
    sites=data(out,"lineage_sites")
    for r in data(out,"parent_daughter").itertuples():
        local=sites[(sites.composition==r.composition)&(sites["size"]==r.size)&(sites.mechanism==r.mechanism)]
        assert len(local)==16 and local.groupby("daughter").size().eq(4).all()
        labels={"fragmentation":r.size,"mixed":r.size//4,"recruitment":0,"common_drive":0}[r.mechanism]
        assert local["count"].sum()==r.size and local.charge_e.sum()==r.source_charge_e==r.child_charge_e
        assert local.parent_labeled.sum()==r.parent_labels_gen1==r.parent_labels_gen2==labels
        assert local.after_label_intercept.sum()==r.size-labels==r.intercept_survivors
        assert local.with_parent_off.sum()==r.parent_off_survivors==(r.size if r.mechanism=="common_drive" else 0)
        assert abs(float(Fraction(comb(r.size-labels,4),comb(r.size,4)))-r.miss_parent_in_four)<1e-11
        assert r.sphere_deg_from_fragmentation==r.tv_from_fragmentation==0


def membrane(out):
    table=data(out,"membrane")
    coarse=table[table.dt==.02].set_index("phase")
    fine=table[table.dt==.01].set_index("phase")
    assert list(fine.index)==list(range(4509,5277))==list(coarse.index)
    counts=[k+str(i) for k in ("spikes","sham") for i in range(8)]
    different=int((fine[counts]!=coarse[counts]).any(axis=1).sum())
    assert (fine.loc[fine.coupling==0,"peak_mV7"]==0).all()
    arr=fine[["peak_mV"+str(i) for i in range(8)]].to_numpy()
    assert np.allclose(np.linalg.norm(arr,axis=1),fine.peak_vector_norm_mV)
    return fine,different


def independent_ode(row):
    from scipy.integrate import solve_ivp
    graph=np.zeros((8,8))
    if row.graph in ("line","ring"):
        edges=[(j,j+1) for j in range(7)]+([(0,7)] if row.graph=="ring" else [])
    elif row.graph=="star": edges=[(0,j) for j in range(1,8)]
    else: edges=[(j,k) for j in range(8) for k in range(j) if j//4==k//4]+[(3,4)]
    for j,k in edges:graph[j,k]=graph[k,j]=1
    lap=graph-np.diag(graph.sum(axis=1))
    w={"source":[8]+[0]*7,"receiver":[0]*7+[8],"even":[2,0]*4,"uniform":[1]*8}[row.profile]
    ek=-77+1000*8.314462618*279.45/96485.33212*np.log((3.5+row.mean_K_mM*np.array(w))/3.5)
    def rates(v):
        def f(z):
            with np.errstate(invalid="ignore"):
                return np.where(abs(z)<1e-8,1+z/2,-z/np.expm1(-z))
        return f((v+40)/10),4*np.exp(-(v+65)/18),.07*np.exp(-(v+65)/20),1/(1+np.exp(-(v+35)/10)),.1*f((v+55)/10),.125*np.exp(-(v+65)/80)
    def solve(state,duration,amp):
        def rhs(_,st):
            v,m,h,n=st.reshape(4,8)
            am,bm,ah,bh,an,bn=rates(v)
            dv=row.coupling*(lap@v)-120*m**3*h*(v-50)-36*n**4*(v-ek)-.3*(v+54.387)
            dv[0]+=amp
            return np.r_[dv,am*(1-m)-bm*m,ah*(1-h)-bh*h,an*(1-n)-bn*n]
        sol=solve_ivp(rhs,(0,duration),state,method="DOP853",max_step=.3,atol=3e-10,rtol=1e-8,
                      t_eval=np.linspace(0,duration,1+round(duration/.04)))
        assert sol.success
        return sol.y
    v=np.full(8,-65.)
    a,b,c,d,e,f=rates(v)
    start=solve(np.r_[v,a/(a+b),c/(c+d),e/(e+f)],40,0)[:,-1]
    for stim,prefix in ((18,"spikes"),(0,"sham")):
        chunks=[]; state=start
        for length,amp in ((2,0),(1,stim),(row.gap-1,0),(1,stim),(43-row.gap,0)):
            chunk=solve(state,length,amp);chunks.append(chunk[:8,1:]);state=chunk[:,-1]
        trace=np.column_stack([start[:8],*chunks])
        values=np.sum((trace[:,:-1]<0)&(trace[:,1:]>=0),axis=1)
        assert list(values)==[int(row[prefix+str(i)]) for i in range(8)]


def verify(out,notes,adaptive):
    pages(out,notes); forecasts(out); relay_cluster(out)
    fine,differences=membrane(out)
    if adaptive:
        for n in (4681,4755,5000,5251):
            independent_ode(fine.loc[n])
    for line in (out/"SHA256SUMS").read_text().splitlines():
        h,file=line.split("  ")
        assert sha256((out/file).read_bytes()).hexdigest()==h
    print(f"1,600 phase records, 11,200 ordered questions, 9,972 forecasts, 768 paired-resolution network settings "
          f"({differences} spike-count disagreements), 128 relay cases, 100 cluster cases and 1,280 granddaughter records verified.")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("out",type=Path);p.add_argument("notes",type=Path);p.add_argument("--adaptive",action="store_true")
    a=p.parse_args();verify(a.out,a.notes,a.adaptive)
