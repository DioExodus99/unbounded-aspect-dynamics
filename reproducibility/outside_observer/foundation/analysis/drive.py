"""Synthetic inference over archived force settings. Run from any directory."""
from pathlib import Path
from collections import defaultdict
from itertools import combinations, product
from math import inf, isclose
import csv
import numpy as np
from scipy.optimize import linprog

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'results'
DEST.mkdir(exist_ok=True)
def write(name,keys,rows):
    with (DEST/name).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(keys.split())
        for row in rows:w.writerow([f'{x:.10g}' if isinstance(x,(float,np.floating)) else x for x in row])
with (ROOT/'inputs/energy.tsv').open() as f:
    src={int(t['phase']):t for t in csv.DictReader(f,delimiter='\t')}
def forces(i):
    r=src[i]
    e=float(r['electrical_work'])
    return np.array([float(r['sodium_work'])/3+e,float(r['potassium_work'])/2-e])
def synthetic(D,p,g):
    return np.array(p)[:,None]*np.array([3,2])-D*np.array(g)
def inverse(D):
    # net measurement order (a1,b1,a2,b2). m dot y = 3b-2a.
    m=np.kron(np.eye(2),[[-2.,3.]])
    M=D*np.array([2.,-3.])
    L=np.linalg.solve(M,m)
    A=(np.eye(4)[[0,2]]+D[:,[0]]*L[[0]])/3
    B=(np.eye(4)[[1,3]]+D[:,[1]]*L[[1]])/2
    assert np.allclose(A,B,atol=1e-10,rtol=0)
    return L,A
def invert(D,y):
    L,P=inverse(D[:2])
    g=L@y[:2].ravel()
    c=(y[:,0]+D[:,0]*g[0])/3
    assert np.allclose(c[:2],P@y[:2].ravel())
    return g,c,2*c-D[:,1]*g[1]
def limits(D,y,err,rho=None,marker=False):
    # Unknowns of length 3h+2 are p, u, v per chemical condition then gNa, gK.
    h=len(D); n=3*h+2
    I=np.eye(n)
    rows=[];vals=[]
    def upper(w,c):rows.append(w);vals.append(c)
    def obs(w,value,e):upper(w,value+e);upper(-w,e-value)
    for i,(d,z) in enumerate(zip(D,y)):
        for k,fac in enumerate([3,2]):
            leak=I[(1+k)*h+i]
            obs(fac*I[i]-leak,z[k],err)
            if rho is not None:
                a=d[k]*I[3*h+k]
                upper(leak-(1+rho)*a,0)
                upper((1-rho)*a-leak,0)
    if marker:obs(I[h],15,.3)
    ans=[];witness=[]
    for sign in (1,-1):
        sol=linprog(sign*I[0],A_ub=rows,b_ub=vals,bounds=(0,None),method='highs')
        if sol.status==2:return 'inconsistent',None,None,[]
        if sol.status==3:ans.append(inf);continue
        assert sol.success and min(sol.x)>-1e-7 and np.max(np.array(rows)@sol.x-np.array(vals))<1e-7
        ans.append(sol.x[0]);witness.append(sol.x)
    return ('unbounded' if inf in ans else 'bounded'),*ans,witness
def fitpairs():
    group=defaultdict(list); rec=[]
    for i,r in src.items():
        if int(r['forward_feasible']) and min(forces(i))>0:
            group[tuple(r[k] for k in ['na_ratio','k_ratio','T_K','ATP_kJ_mol'])].append(i)
    assert sum(map(len,group.values()))==398
    corners=.1*np.array(list(product([-1,1],repeat=4)))
    for arr in group.values():
        for i,j in combinations(arr,2):
            D=np.array([forces(i),forces(j)])
            g=np.array([1.2,2.1]);p=np.array([8.,7.])
            y=synthetic(D,p,g)
            L,P=inverse(D)
            assert np.allclose(L@y.ravel(),g,atol=1e-8,rtol=0)
            assert np.allclose(P@y.ravel(),p,atol=1e-8,rtol=0)
            worst=np.sum(np.abs(P),axis=1)*.1
            corner=np.max(np.abs((y.ravel()+corners)@P.T-p),axis=0)
            assert np.allclose(corner,worst,atol=1e-8,rtol=0)
            rec.append([i,j,src[i]['vm_mV'],src[j]['vm_mV'],abs(np.linalg.det(D*[2,-3])),*worst,max(worst)])
    write('pairs.csv','phase1 phase2 Vm1_mV Vm2_mV abs_determinant p1_worst p2_worst max_worst',rec)
    print(len(rec),'eligible pairs. Confirmed exact recovery and all',len(rec)*16,'corners.')
    for r in rec:
        if r[0] in (9128,9140,9152) and r[1] in (9140,9152,9164):print(r[0],r[1],round(r[7],6))
def main():
    labels=[9140,9152,9164]
    D=np.array([forces(i) for i in labels])
    p=np.array([8.,7.,9.25])
    g=np.array([15.,12.])/D[0]
    y=synthetic(D,p,g)
    assert np.allclose(y[0],[9,4])
    fit,calc,b_pred=invert(D,y)
    assert np.allclose(calc,p) and np.allclose(fit,g) and np.allclose(y[:,1],b_pred)
    # Revealing only the final sodium reading is sufficient for our K prediction.
    masked=y.copy();masked[-1,1]=np.nan
    assert np.allclose(invert(D,masked)[2],y[:,1])
    changed=y.copy();changed[-1,1]+=1
    assert np.isclose(changed[-1,1]-invert(D,changed)[2][-1],1.)
    g2=g+np.array([15.,10.])/D
    y2=synthetic(D,p+5,g2)
    assert np.allclose(y,y2,rtol=0,atol=1e-12)
    # Minimum symmetric tolerance about an adjustable shared value for positive coefficients.
    spread=(g2.max(0)-g2.min(0))/(g2.max(0)+g2.min(0))
    assert np.allclose(np.max(abs(g2/((g2.max(0)+g2.min(0))/2)-1),axis=0),spread)
    print('constant slopes',*g,'alternative minimum relative tolerances',*spread)
    rec=[]
    for k,z in enumerate(labels):
        rec.append([z,*D[k],*y[k],*g,p[k],*calc[k:k+1],b_pred[k],p[k]+5,*g2[k]])
    write('recovery.csv','phase Na_drive K_drive Na_net_out K_net_in gNa gK true_p fit_p predicted_K alternative_p alt_gNa alt_gK',rec)
    print('K3 prediction and comparison',b_pred[2],y[2,1],changed[2,1])
    obs=[];wit=[]
    for e in (0,.02,.1,.25):
        for rho in (None,0,.02,.05,.1,.25,1):
            for marker in (0,1):
                state,lo,hi,ww=limits(D,y,e,rho,marker)
                assert state!='inconsistent' and lo<=8+1e-7 and hi>=8-1e-7
                if rho==0 and e==0:assert abs(lo-8)<1e-7 and abs(hi-8)<1e-7
                if rho in (None,1) and not marker:assert hi==inf
                if rho is None and marker:assert np.allclose([lo,hi],[8-(e+.3)/3,8+(e+.3)/3])
                rho_name='free' if rho is None else rho
                obs.append([e,rho_name,marker,state,lo,hi,lo*50,hi*50])
                for end,x in zip(['low','high'],ww):wit.append([e,rho_name,marker,end,*x])
    write('bounds.csv','abs_error relative_tolerance marker status min_p max_p min_ATP_power_pW max_ATP_power_pW',obs)
    write('endpoints.csv','abs_error relative_tolerance marker end p1 p2 p3 u1 u2 u3 v1 v2 v3 gNa gK',wit)
    fail=[]
    for e in [0,.02,.1,.25]:
        for rho in (0,.02,.05,.1,.25,None):
            state,lo,hi,_=limits(D,changed,e,rho,False)
            if rho==0 and e==0:assert state=='inconsistent'
            fail.append([e,'free' if rho is None else rho,state,lo,hi])
    write('one_wrong.csv','abs_error relative_tolerance status min_p max_p',fail)
    assert len(obs)==56 and len(fail)==24
    print('56 bounds and 24 changed-record tests passed.')
    fitpairs()
if __name__=='__main__':main()
