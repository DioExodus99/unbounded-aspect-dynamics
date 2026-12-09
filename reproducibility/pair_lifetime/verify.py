"""Independent checks of the released numerical inversion, ledger, and paper conversions."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar, nnls

OUT=Path(__file__).resolve().parents[2]/"results/pair_lifetime"
HERE=Path(__file__).resolve().parent


def check_spectrum(f,y,stored):
    w=1/np.maximum(abs(y),.05)
    def score(logtau):
        u=2*np.pi*f*np.exp(logtau)
        A=np.column_stack((u/(1+u*u),1/f))*w[:,None]
        coef,_=nnls(A,y*w)
        return np.sum((A@coef-y*w)**2)
    grid=np.linspace(np.log(.002),np.log(10.),601)
    loss=[score(x) for x in grid]
    j=int(np.argmin(loss))
    best=loss[j]
    if 0<j<len(grid)-1:
        best=min(best,minimize_scalar(score,bounds=(grid[j-1],grid[j+1]),method="bounded").fun)
    assert score(np.log(stored)) < best + 1e-7


def verify(out):
    read=lambda name:pd.read_csv(out/(name+".tsv"),sep="\t")
    phase=read("phases").set_index("phase")
    assert list(phase.index)==list(range(15159,16159))
    assert not phase.duplicated(["system","condition","max_free_M","draw"]).any()
    fits=read("relaxation_fits").set_index(["phase","index"]).sort_index()
    assert len(fits)==6000 and fits.index.is_unique
    flags=[]
    for salt,group in phase.groupby("system"):
        with np.load(out/f"spectra_{salt}.npz") as archive:
            np.testing.assert_array_equal(archive["phase"],group.index)
            observed=archive["loss"]
            freqs=archive["frequency_GHz"]
            assert observed.shape==(200,6,48) and np.all(np.isfinite(observed))
            for condition,cells in group.groupby("condition"):
                ph=cells.index[0]
                i=group.index.get_loc(ph)
                check_spectrum(freqs,observed[i,2],fits.loc[(ph,2),"fitted_tau_ip_ns"])
    for ph,r in phase.iterrows():
        f=fits.loc[ph]
        x=f.free_M.to_numpy()
        rot=r.true_rot0_ns*(1+.75*x) if r.condition=="rotation_changes" else r.true_rot0_ns
        expect=1/(1/rot+r.true_koff_per_ns+r.true_kon_per_M_ns*x)
        np.testing.assert_allclose(f.true_tau_ip_ns,expect,rtol=2e-10)
        rates=1/f.fitted_tau_ip_ns.to_numpy()
        K=r.K_input_per_M
        slope,intercept=np.polyfit(x,rates,1)
        assert r.spectrum_boundary==f.boundary.any()
        ordinary_slope=np.clip(slope,0,rates.mean()/(x.mean()+1/K))
        if ordinary_slope>1e-8:
            np.testing.assert_allclose(K/ordinary_slope,r.ordinary_ns,rtol=5e-7)
        point=np.array([r.dne_x,r.dne_y,r.dne_z])
        np.testing.assert_allclose(np.linalg.norm(point),1,atol=2e-10)
        mean,shape=point[:2]/(1-point[2])
        np.testing.assert_allclose(mean,rates.mean(),rtol=1e-8)
        np.testing.assert_allclose(shape,r.fitted_shape_g,atol=1e-8)
        # Independent angle optimum by direct constrained, scalar minimization.
        raw=np.sqrt(rates/rates.sum())
        centered=x-x.mean()
        def chord(s):
            modeled=rates.mean()+s*centered
            return np.sum((raw-np.sqrt(modeled/modeled.sum()))**2)
        cap=rates.mean()/(x.mean()+1/K)
        opt=minimize_scalar(chord,bounds=(0,cap),method="bounded")
        fit_slope=0 if np.isinf(r.sphere_ns) else K/r.sphere_ns
        assert chord(fit_slope)<=min(chord(0),chord(cap),opt.fun)+1e-10
        for geo in ("ordinary","sphere"):
            val=r[geo+"_ns"]
            interior=(val>0 and np.isfinite(val) and not r[geo+"_unresolved"])
            assert r[geo+"_success"]==bool(interior and .5<=val/r.true_lifetime_ns<=2)
        if r.condition=="clean":
            for geo in ("sphere","ordinary"):
                assert abs(r[geo+"_ns"]/r.true_lifetime_ns-1)<1e-4
        if r.condition=="moderate":
            flags.append(int(r.sphere_success)-int(r.ordinary_success))
    assert abs(np.mean(flags)-read("primary").paired_success_difference.iloc[0])<1e-10
    control=read("same_signal")
    assert len(control)==200
    np.testing.assert_allclose(control.lifetime_a_ns/control.lifetime_b_ns,3,rtol=1e-10)
    assert control[["max_rate_delta","max_loss_delta","max_dne_delta","max_root_profile_delta"]].max().max()<1e-11
    a=read("aqueous_check")
    np.testing.assert_allclose(a.lifetime_1992_ns,a.K_1992_per_M/a.kon_1992_per_M_ns)
    np.testing.assert_allclose(a.lifetime_1995_ns,1/a.koff_1995_per_ns)
    pts=read("figure3_points"); ho=read("figure3_holdout")
    assert len(pts)==8 and len(ho)==16
    for salt,df in pts.groupby("system"):
        for r in ho[(ho.system==salt)&(ho.geometry=="ordinary")].itertuples():
            train=df[df.marker!=r.marker]
            slope,b=np.polyfit(train.free_sum_M,train.observed_rate_per_ns,1)
            np.testing.assert_allclose(b+slope*r.free_sum_M,r.held_out_rate_per_ns,rtol=1e-10)
    q=pd.read_csv(out/"questions.tsv.gz",sep="\t")
    assert len(q)==7000 and q.phase.nunique()==1000
    for _,rows in q.groupby("phase"):
        assert rows.question.str.split().str[0].tolist()=="Who What Where Why When How If".split()
    print("Verified 1,000 cases, 6,000 spectral-fit records, 25 independent spectral optimizations, 200 non-identifiability controls, paper conversions, and 7,000 questions.")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,default=OUT)
    verify(p.parse_args().out)
