"""Human tracer reconstruction, pump work and paired ion selection."""
import csv
from itertools import product,combinations_with_replacement
from math import acos,atan2,comb,cos,degrees,exp,factorial,log,sin,sqrt
from pathlib import Path

import numpy as np
from scipy.linalg import expm

HERE=Path(__file__).resolve().parent
TIMES=[m/1440 for m in (5,10,15,30,60,120,240,360,480,720)]+[1,1.5,2,3,4,5,6,7,8,10,12,14,17,20]
POOLS=("pool1","pool2","pool3","pool4","urine","endogenous_fecal","slow_bone")


def source():
    with (HERE/"neer_table_iv.tsv").open() as f:
        return [{k:float(v) for k,v in r.items()} for r in csv.DictReader(f,delimiter="\t")]


def angle(p,q):
    # Chord evaluation is stable even when the two probability vectors coincide.
    return np.degrees(2*np.arcsin(np.clip(np.linalg.norm(np.sqrt(p)-np.sqrt(q))/2,0,1)))


def centroid(training):
    direct=training.mean(axis=0)
    root=np.sqrt(training).mean(axis=0)**2
    return direct,root/root.sum()


def human():
    data=source()
    curves=[]
    grams=[]
    for subject in data:
        Q=np.zeros((7,7))
        for key,origin,dest in (("lambda21",0,1),("lambda12",1,0),("lambda32",1,2),
                                ("lambda23",2,1),("lambda43",2,3),("lambda34",3,2),
                                ("urine_rate",0,4),("gut_rate",0,5),("bone_rate",3,6)):
            Q[dest,origin]=subject[key]
            Q[origin,origin]-=subject[key]
        curves.append(np.stack([expm(t*Q)[:,0] for t in TIMES]))
        grams.append([subject["urine_g_day"],subject["feces_g_day"]])
    curves=np.array(curves)
    grams=np.array(grams)
    actual=grams/grams.sum(axis=1,keepdims=True)
    cases,measured=[],[]
    for i,r in enumerate(data):
        train=[j for j in range(10) if j!=i]
        ordinary,sphere=centroid(actual[train])
        measured.append(dict(column=i+1,group="reference" if i<10 else "pilot",urine_g_day=grams[i,0],
                             feces_g_day=grams[i,1],intake_g_day=r["intake_g_day"],
                             urine_share=actual[i,0],standard_prediction=ordinary[0],sphere_prediction=sphere[0],
                             standard_error=abs(ordinary[0]-actual[i,0]),sphere_error=abs(sphere[0]-actual[i,0])))
        for k,t in enumerate(TIMES):
            p=curves[i,k]
            a,s=centroid(curves[train,k])
            assert (p>=0).all() and abs(p.sum()-1)<1e-12
            cases.append(dict(phase=7056+len(cases),column=i+1,group=measured[-1]["group"],days=t,
                              **dict(zip(POOLS,p)),**{"standard_"+z:v for z,v in zip(POOLS,a)},
                              **{"sphere_"+z:v for z,v in zip(POOLS,s)},
                              standard_tv=abs(a-p).sum()/2,sphere_tv=abs(s-p).sum()/2,
                              sphere_from_start_deg=degrees(acos(sqrt(min(1,p[0]))))))
    return cases,measured


def pump():
    cases=[]
    for na,k,v,atp,T in product((4,8,12,16),(8,16,32,48),(-90,-70,-50,-30),(0,40,50,60),(293.15,303.15,310.15)):
        R=.00831446261815324
        F=96.48533212
        parts=np.array([3*R*T*log(na),2*R*T*log(k),-F*v/1000])
        w=parts.sum()
        root=np.sqrt(parts/w)
        cases.append(dict(phase=8640+len(cases),na_ratio=na,k_ratio=k,vm_mV=v,ATP_kJ_mol=atp,T_K=T,
                          sodium_work=parts[0],potassium_work=parts[1],electrical_work=parts[2],
                          total_work=w,margin=atp-w,forward_feasible=int(atp>w),
                          root_sodium=root[0],root_potassium=root[1],root_electric=root[2],
                          angle_from_electric_deg=degrees(acos(root[2]))))
    return cases


def outcome_counts(n):
    for a in range(n+1):
        for b in range(n-a+1):
            for c in range(n-a-b+1):
                yield np.array([a,b,c,n-a-b-c])


def pump_controls():
    rows,select,ions=[],[],[]
    for rate,correct,n in product((.1,.3,.5,.8),(.5,.75,.9,1.),(1,4,16)):
        channel=np.array([[correct,1-correct],[1-correct,correct]])
        joint=np.diag([1-rate,rate])
        p=(channel @ joint @ channel.T).ravel()
        observed=channel @ np.array([1-rate,rate])
        q=np.outer(observed,observed).ravel()
        affinity=np.clip(np.sqrt(p*q).sum(),0,1)
        exact=0.
        for k in outcome_counts(n):
            ways=factorial(n)
            for v in k: ways//=factorial(int(v))
            exact+=ways*min(np.prod(p**k),np.prod(q**k))/2
        mass=affinity**n
        rows.append(dict(event_probability=rate,readout_correct=correct,windows=n,
                         **{f"paired_{i:02b}":x for i,x in enumerate(p)},**{f"independent_{i:02b}":x for i,x in enumerate(q)},
                         one_channel_error=.5,joint_tv_single=sum(abs(p-q))/2,sphere_deg_single=angle(p,q),
                         joint_exact_error=exact,sphere_lower=mass**2/(2*(1+sqrt(max(0,1-mass**2)))),
                         sphere_upper=mass/2))
    for s,x,y in product((1,2,5,20,100),(.2,.5,.8),(.2,.5,.8)):
        p=s*x/(1-x+s*x);q=s*y/(1-y+s*y)
        yield_=p**3*q**2
        select.append(dict(selectivity=s,Na_target_fraction=x,K_target_fraction=y,Na_correct=p,K_correct=q,
                           packet_yield=yield_,attempts_per_success=1/yield_,toy_ATP_per_success=1/yield_,
                           sphere_deg_to_ideal=degrees(acos(sqrt(yield_)))))
    for (a,z),(b,w) in combinations_with_replacement((("Na",1),("K",1),("Ca",2),("Cl",-1)),2):
        for r in (.5,2,6):
            val=z*w*exp(-r)/r
            # Encode the two signed, screened readings at r and 2r using original DNE.
            other=z*w*exp(-2*r)/(2*r)
            den=1+val**2+other**2
            ions.append(dict(ion_a=a,ion_b=b,r_in_screening_lengths=r,reduced_potential=val,
                             second_probe=other,dne_x=2*val/den,dne_y=2*other/den,dne_z=1-2/den))
    return rows,select,ions


def plotted_fecal():
    # Center coordinates read on p. 1368, Fig. 3C. Axis calibration is on
    # the original log scale and the table reports marker-width sensitivity.
    s=source()[7]
    Q=np.zeros((7,7))
    for i,j,k in [(0,1,"lambda21"),(1,0,"lambda12"),(1,2,"lambda32"),(2,1,"lambda23"),
                  (2,3,"lambda43"),(3,2,"lambda34"),(0,4,"urine_rate"),(0,5,"gut_rate"),(3,6,"bone_rate")]:
        Q[i,j]=s[k]
    np.fill_diagonal(Q,-Q.sum(axis=1))
    conv=lambda y:.01*10**((402-y)/(402-118))
    rows=[]
    with (HERE/"figure3c_points.tsv").open() as f:
        for p in csv.DictReader(f,delimiter="\t"):
            x,y=int(p["x_px"]),int(p["y_px"])
            days=(x-78)*18/(1121-78)
            obs=conv(y);fit=expm(Q*days)[0,5]
            rows.append(dict(day_label=int(p["day_label"]),days=days,plotted_fraction=obs,
                             minus_3px=conv(y+3),plus_3px=conv(y-3),series_fraction=fit,
                             difference_pp=100*(fit-obs),
                             sphere_error_deg=angle(np.array([obs,1-obs]),np.array([fit,1-fit]))))
    return rows
