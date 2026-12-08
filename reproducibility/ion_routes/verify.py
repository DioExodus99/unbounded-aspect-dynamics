"""Independent numerical and file checks on the public release."""
import argparse
import csv
import hashlib
import math
import re
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.stats import binom,hypergeom

ROOT=Path(__file__).resolve().parents[2]


def read(path):
    with path.open() as f:return list(csv.DictReader(f,delimiter="\t"))


def close(a,b,tol=2e-9):
    np.testing.assert_allclose(a,b,rtol=tol,atol=tol)


def publication(out):
    for l in (out/"SHA256SUMS").read_text().splitlines():
        h,p=l.split("  ",1);assert hashlib.sha256((out/p).read_bytes()).hexdigest()==h
    rows=read(out/"phase_manifest.tsv")
    assert [int(r["phase"]) for r in rows]==list(range(7056,10056))
    heads=set()
    for path in (out/"phases").glob("*.md"):
        items=re.findall(r"## Phase (\d+)\n(.*?)(?=\n## Phase |\Z)",path.read_text(),re.S)
        assert len(items)==50
        for n,body in items:
            assert re.findall(r"^- (\w+)",body,re.M)==["Who","What","Where","Why","When","How","If"]
            heads.add((n,"phases/"+path.name))
    assert heads=={(r["phase"],r["file"]) for r in rows}
    for name in ("human","links","energy","futures"):
        assert [r["phase"] for r in read(out/(name+".tsv"))]==[r["phase"] for r in rows if r["family"]==name]


def calcium(out):
    src=read(ROOT/"reproducibility/ion_routes/neer_table_iv.tsv")
    measured=read(out/"measured.tsv");rows=read(out/"human.tsv")
    cols=["pool1","pool2","pool3","pool4","urine","endogenous_fecal","slow_bone"]
    obs=[]
    for i,r in enumerate(src):
        rate=[float(r[k]) for k in ("lambda21","lambda12","lambda32","lambda23","lambda43","lambda34","urine_rate","gut_rate","bone_rate")]
        def rhs(t,y):
            a,b,c,d=y[:4];u,v,w,x,z,s,l,m,g=rate
            ab=a*u-b*v;bc=b*w-c*x;cd=c*z-d*s
            return [-ab-a*(l+m),ab-bc,bc-cd,cd-d*g,a*l,a*m,d*g]
        part=rows[24*i:24*i+24]
        t=[float(r["days"]) for r in part]
        ans=solve_ivp(rhs,[0,20],[1,0,0,0,0,0,0],t_eval=t,method="Radau",rtol=3e-12,atol=1e-14)
        assert ans.success
        values=np.array([[float(k[n]) for n in cols] for k in part])
        close(values,ans.y.T);obs.append(values)
        ur,fe=map(float,(r["urine_g_day"],r["feces_g_day"]))
        close(ur/(ur+fe),float(measured[i]["urine_share"]))
    obs=np.array(obs)
    for i in range(12):
        train=obs[[j for j in range(10) if j!=i]]
        root=np.sum(np.sqrt(train),axis=0)**2
        root/=root.sum(axis=1,keepdims=True)
        part=rows[24*i:24*i+24]
        for mode,pred in (("standard_tv",train.mean(axis=0)),("sphere_tv",root)):
            close(abs(obs[i]-pred).sum(axis=1)/2,[float(r[mode]) for r in part])


def causal(out):
    from causal import thresholds
    # Independent two-sided enumeration of a conditional null at each
    # threshold boundary, plus a direct unconditional sampling calculation.
    for n in (16,64,256,1024):
        thresholds_n=thresholds(n)
        for k in range(0,n+1,max(1,n//27)):
            for a in {min(n,int(thresholds_n[k])),max(0,int(thresholds_n[k])-1)}:
                probs=hypergeom.pmf(np.arange(n+1),2*n,a+k,n)
                obs=probs[a]
                pv=probs[probs<=obs*(1+1e-9)].sum()
                assert (pv<=.05 and a>k)==(a>=thresholds_n[k])
    rows=read(out/"links.tsv")
    for r in rows:
        d=float(r["blocked_effect"]);n=int(r["n_arm"])
        phi=math.atan2(math.sqrt((1+d)/2),math.sqrt((1-d)/2))
        close(float(r["blocked_sphere_deg"]),math.degrees(2*phi-math.pi/2))
        if r["mechanism"]!="injected":assert d==0
        if n==16:
            counts=np.arange(n+1)
            x,y=np.meshgrid(counts,counts,indexing="ij")
            crit=(x>y)&(2*hypergeom.sf(x-1,2*n,x+y,n)<=.05+1e-13)
            probs=np.outer(binom.pmf(counts,n,(1+d)/2),binom.pmf(counts,n,(1-d)/2))
            close(probs[crit].sum(),float(r["blocked_detection"]))


def energy_and_families(out):
    for r in read(out/"energy.tsv"):
        v=float(r["vm_mV"])/1000;T=float(r["T_K"]);F=96485.33212;rt=8.31446261815324*T
        w=3*(rt*math.log(float(r["na_ratio"]))-F*v)+2*(rt*math.log(float(r["k_ratio"]))+F*v)
        close(w/1000,float(r["total_work"]))
        u=np.array([float(r["root_"+k]) for k in ("sodium","potassium","electric")])
        close(sum(u**2),1)
    rows=read(out/"ion_families.tsv");best={}
    for r in rows:
        a,b,s,n=map(float,(r["family_A_Na"],r["family_B_Na"],r["pump_species_accuracy"],r["ions"]))
        n=int(n);mode=r["observation"]
        pa,pb=float(r["positive_A"]),float(r["positive_B"])
        ma,mb=(.8,.2) if mode=="pump_and_marker" else (0,0)
        pm=lambda x,k:math.comb(n,k)*x**k*(1-x)**(n-k)
        error=sum(min(pm(pa,k)*pm(ma,l),pm(pb,k)*pm(mb,l)) for k in range(n+1) for l in range(n+1))/2
        acc=float(r["likelihood_accuracy"]);close(1-error,acc)
        assert float(r["error_lower"])-1e-10<=error<=float(r["error_upper"])+1e-10
        for key in ("root_accuracy","dne_accuracy"):assert float(r[key])<=acc+1e-9
        if mode=="perfect_species":best[a,b,s,n]=acc
        if mode=="pump":
            assert acc<=best[a,b,s,n]+1e-9
            if a==b:close(acc,.5)
    for r in read(out/"paired_pump.tsv"):
        err=float(r["joint_exact_error"]);assert float(r["sphere_lower"])-1e-9<=err<=float(r["sphere_upper"])+1e-9
        if r["event_probability"]=="0.5" and r["readout_correct"]=="1":close(err,.5**(int(r["windows"])+1))


def future(out):
    rows=read(out/"futures.tsv")
    for r in rows:
        assert float(r["generator_tv"])<1e-12 and float(r["relabelled_tv"])<1e-12
        if r["rule"]=="hold" or r["readout_correct"]=="0.5":close(float(r["intervention_tv"]),0)
        if r["readout_correct"]=="0.5":
            close(float(r["best_observed_path"]),2**(-int(r["horizon"])))
        if r["readout_correct"]=="1":
            close(float(r["best_latent_path"]),(1-float(r["flip"]))**int(r["horizon"]))
        if r["rule"]=="copy" and r["readout_correct"]=="1" and r["flip"]=="0":
            close(float(r["intervention_tv"]),1)
        assert float(r["playback_intervention_tv"])==0


if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("out",nargs="?",type=Path,default=ROOT/"results/ion_routes")
    out=ap.parse_args().out
    publication(out);calcium(out);causal(out);energy_and_families(out);future(out)
    print("Verified all 3,000 indexed phases and 21,000 questions, independent human-trajectory integration, conditional detection boundaries, pump work, family discrimination and trajectory controls.")
