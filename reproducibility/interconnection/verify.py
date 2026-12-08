"""Independent recount from source trials, bit arrays and exact causal tables."""
import argparse
import csv
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
from random import Random

import numpy as np
from scipy.io import loadmat


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f,delimiter="\t"))


def check_human(out,source):
    tasks={"social":"S","observe":"O"}
    cache={}
    for kind in ("S","O","S-I","O-I"):
        d=loadmat(source/"Data"/f"exp6-{kind}.mat",simplify_cells=True)["data"]
        for pair in np.unique(d["group"]):
            ids=np.unique(d["sbjID"][d["group"]==pair])
            idx=[]
            for person in ids:
                positions=np.flatnonzero((d["group"]==pair)&(d["sbjID"]==person))
                idx.append(positions[np.argsort(d["trial"][positions])])
            cache[kind,pair]=({k:v[idx[0]] for k,v in d.items()},{k:v[idx[1]] for k,v in d.items()})
    def extract_angle_gap(a,b):
        x,y=[np.array([np.mean(v==i) for i in range(1,7)]) for v in (a,b)]
        # Hellinger chord = 2*sin(theta/2) for points on a unit sphere.
        return np.degrees(2*np.arcsin(np.linalg.norm(np.sqrt(x)-np.sqrt(y))/2)), abs(a.mean()-b.mean())
    forecasts={r["phase"]:r for r in read(out/"forward_forecasts.tsv")}
    assert len(forecasts)==72 and sum(int(r["test_ratings"]) for r in forecasts.values())==5760
    for f in ("human_blocks.tsv","human_pairs.tsv"):
        for r in read(out/f):
            pair=int(r["pair"])
            key=tasks[r["task"]]
            n=int(r["trials"])
            start=(int(r.get("block",1))-1)*n
            sl=slice(start,start+n)
            a,b=cache[key,pair]
            ia,ib=cache[key+"-I",pair]
            act,gap=extract_angle_gap(a["sbjConfidence"][sl],b["sbjConfidence"][sl])
            base,igap=extract_angle_gap(ia["sbjConfidence"][sl],ib["sbjConfidence"][sl])
            choices=np.stack([p["sbjChoice"][sl] for p in (a,b)])
            targets=a["stimInterval"][sl]
            levels=a["stimContrast"][sl]
            expectation=0.
            for target in np.unique(targets):
                for level in np.unique(levels):
                    cond=(targets==target)&(levels==level)
                    count=cond.sum()
                    if count:
                        # Enumerate every ordered within-cell cross-person re-pairing.
                        ac,bc=choices[:,cond]
                        expectation+=(ac[:,None]==bc[None,:]).sum()/count
            check={"angle_deg":act,"isolated_angle_deg":base,"angle_delta":act-base,
                   "gap_points":gap,"isolated_gap_points":igap,"gap_delta":gap-igap,
                   "agreement":np.mean(choices[0]==choices[1]),"conditional_expected":expectation/n,
                   "individual_accuracy":np.mean(choices==targets[None,:])}
            def distribution(v):
                return np.bincount(v.astype(int),minlength=7)[1:]/len(v)
            for prefix,first,second in (("",a,b),("isolated_",ia,ib)):
                diff=distribution(first["sbjConfidence"][sl])-distribution(second["sbjConfidence"][sl])
                check[prefix+"tv"]=sum(abs(diff))/2
                check[prefix+"l2"]=sum(diff**2)**.5
            for field in ("l2","tv"):
                check[field+"_delta"]=check[field]-check["isolated_"+field]
            if f=="human_blocks.tsv" and start:
                saved=forecasts[r["phase"]]
                one,two=[distribution(v["sbjConfidence"][:start]) for v in (a,b)]
                empirical=(distribution(a["sbjConfidence"][sl])+distribution(b["sbjConfidence"][sl]))/2
                pooled=(one+two)/2
                # Expand the squared chord midpoint without normalizing a vector.
                spherical=(one+two+2*np.sqrt(one*two))/(2+2*np.sqrt(one*two).sum())
                for name,prob in (("flat",pooled),("sphere",spherical)):
                    assert np.allclose(prob,[float(saved[f"{name}_{i}"]) for i in range(1,7)],rtol=0,atol=1e-12)
                    brier=1+prob@prob-2*(empirical@prob)
                    check[name+"_brier"]=brier
                    assert abs(brier-float(saved[name+"_brier"]))<1e-12
            if key=="S":
                check["team_accuracy"]=np.mean(a["dyadChoice"][sl]==targets)
            else:
                assert r["team_accuracy"]=="NA"
            assert all(abs(float(r[k])-v)<2e-11 for k,v in check.items())


def check_wiring(out):
    rows=read(out/"wiring.tsv")
    for block in range(8):
        words={k:[] for k in ("A","B","common","common-mask","AB-mask","BA-mask")}
        for j in range(256):
            for label,values in words.items():
                key=f"UAD/interconnection/v1/{block}/{j}/{label}".encode()
                digest=sha256(key).digest()
                if label.endswith("-mask"):
                    perm=Random(int(digest.hex(),16)).sample(range(256),256)
                    values.append(np.argsort(perm))
                else:
                    values.append(np.unpackbits(np.frombuffer(digest[::-1],np.uint8),bitorder="little"))
        arrays={k:np.array(v) for k,v in words.items()}
        for r in rows[block*48:(block+1)*48]:
            assert int(r["seed_block"])==block
            common=arrays["common-mask"]<int(r["common_bits"])
            a,b=[np.where(common,arrays["common"],arrays[k]) for k in ("A","B")]
            route,width=r["wiring"],int(r["width"])
            ab=(arrays["AB-mask"]<width)&(route in ("A_to_B","both"))
            ba=(arrays["BA-mask"]<width)&(route in ("B_to_A","both"))
            ya=np.where(ba,b,a)
            yb=np.where(ab,a,b)
            table=np.bincount((2*ya+yb).ravel(),minlength=4)
            assert list(table)==[int(r["n"+p]) for p in ("00","01","10","11")]
            delta_b=np.mean(np.where(ab,1-a,b)!=yb)
            delta_a=np.mean(np.where(ba,1-b,a)!=ya)
            assert delta_b==float(r["effect_ab"]) and delta_a==float(r["effect_ba"])
            assert np.mean(ya==yb)==float(r["agreement"])
            p=(table/65536).reshape(2,2)
            product=p.sum(axis=0)[None,:]*p.sum(axis=1)[:,None]
            angle=np.degrees(2*np.arcsin(np.linalg.norm(np.sqrt(p)-np.sqrt(product))/2))
            assert abs(angle-float(r["dependence_deg"]))<2e-6
            assert abs(float(r["dependence_tv"])-np.abs(p-product).sum()/2)<1e-12
            assert (float(r["observed_angle_deg"])<=60+1e-12)==(np.mean(ya==yb)>=.75)
            assert abs(float(r["observed_angle_deg"])-np.degrees(2*np.arcsin(np.sqrt(np.mean(ya!=yb)))))<1e-10
            for delta,k in ((delta_b,"ab_angle"),(delta_a,"ba_angle")):
                assert abs(np.degrees(2*np.arcsin(np.sqrt(delta)))-float(r[k]))<1e-11


def check_release(out,notes):
    for line in (out/"SHA256SUMS").read_text().splitlines():
        h,name=line.split("  ")
        assert sha256((out/name).read_bytes()).hexdigest()==h
    records=[json.loads(line) for line in (out/"phase_records.jsonl").read_text().splitlines()]
    manifest=read(out/"phase_manifest.tsv")
    assert [r["phase"] for r in records]==list(range(3455,3955))==[int(r["phase"]) for r in manifest]
    for start,file in ((0,"human_blocks.tsv"),(96,"wiring.tsv")):
        for i,row in enumerate(read(out/file),start):
            for field,value in row.items():
                actual=records[i][field]
                if actual is None:
                    assert value=="NA"
                elif isinstance(actual,(int,float)):
                    assert float(value)==actual
                else:
                    assert value==actual
    for row in manifest:
        link,anchor=row["path"].split("#")
        assert anchor=="phase-"+row["phase"]
        assert ("## Phase "+row["phase"]+"\n") in (notes/Path(link).name).read_text()
    for j,row in enumerate(records[480:496]):
        q=Fraction(j,32)
        p=[(1-q)/2,q/2,q/2,(1-q)/2]
        assert row["observational_sphere_angle_deg"]==0
        for k in ("channel","common"):
            obs,force0,force1=[[Fraction(x) for x in vals] for vals in row["tables"][k]]
            assert obs==p
            expected0=q if k=="channel" else Fraction(1,2)
            expected1=1-q if k=="channel" else Fraction(1,2)
            assert force0==[1-expected0,expected0,0,0] and force1==[0,0,1-expected1,expected1]
            assert Fraction(row[k+"_effect"])==expected1-expected0
    aggregate=json.loads((out/"summary.json").read_text())
    for task in ("social","observe"):
        rows=[r for r in read(out/"forward_forecasts.tsv") if r["task"]==task]
        summary=aggregate["standard_and_sphere"][task]
        assert len(rows)==36
        assert sum(float(r["sphere_minus_flat"]) < -1e-12 for r in rows)==summary["sphere_wins"]
        for key in ("flat_brier","sphere_brier","sphere_minus_flat"):
            assert abs(sum(float(r[key]) for r in rows)/36-summary[key])<1e-12
    sim=read(out/"wiring.tsv")
    for method in ("agreement","intervention"):
        predictions=[float(r["agreement"])>=.75 if method=="agreement" else max(float(r["effect_ab"]),float(r["effect_ba"]))>0 for r in sim]
        truth=[int(r["width"])>0 and r["wiring"]!="none" for r in sim]
        for flag,condition in (("tp",(True,True)),("fp",(True,False)),("fn",(False,True)),("tn",(False,False))):
            assert list(zip(predictions,truth)).count(condition)==aggregate["detectors"][method][flag]
    print("500 indexed phases, 16 exact observational equivalences, checksums and detector counts verified.")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ("out","notes","source"):
        parser.add_argument(k,type=Path)
    args=parser.parse_args()
    check_release(args.out,args.notes)
    check_human(args.out,args.source)
    check_wiring(args.out)
    print("120 human summary rows, 72 forward comparisons and 25,165,824 bit-pair observations independently recounted.")
