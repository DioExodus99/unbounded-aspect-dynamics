"""Compare light-driven pump coordinate models with the neutral dark reference."""
from itertools import combinations
import gzip
import hashlib
from urllib.request import urlopen

import numpy as np
from scipy.stats import spearmanr

from shared import decode_sphere, width


STAGES = {"6TK5":"800fs_and_2ps", "6TK4":"1ns_and_16ns", "6TK3":"30us_and_150us",
          "6TK2":"1ms", "6TK1":"20ms", "6TK6":"neutral_dark_self", "6TK7":"acidic_dark"}
HASHES = dict(zip(("6TK1","6TK2","6TK3","6TK4","6TK5","6TK6","6TK7"), (
    "ef971b6bd958eee672abcc961cf1c26bcf6b8652883d87f74f5f86ea74cf0f67",
    "3fc9553da48df040f9c06a6fd81b4f5883a326221b425570f8447f35472bde90",
    "df507b31a7a35b1fdce865116d56245b2eb652076982f9430ac9265f4a2acab7",
    "b5c40a02d62fd714edfc253531819598abf634cb7438c3226e239da7e1a9e770",
    "dce02dcea9f455022ca616bcdb1e963c39b157ca92f4511876647b86589c4cf0",
    "ba6f4d5b3cf4113821ce5a6351236975278666b22fb187819f9b828138a50031",
    "e9a2dc2e4654e8725d112e418a3e3ab2b3e20339d77011d5ca414244e6ed028f")))


def coordinates(code,pdb_dir):
    if pdb_dir:
        data = (pdb_dir/(code+".pdb")).read_bytes()
    else:
        with urlopen(f"https://files.rcsb.org/download/{code}.pdb.gz",timeout=60) as r:
            data = gzip.decompress(r.read())
    if hashlib.sha256(data).hexdigest()!=HASHES[code]:
        raise ValueError(f"Coordinate digest mismatch: {code}")
    best = {}
    for line in data.decode("ascii").splitlines():
        if line[21:22]!="A" or not line.startswith(("ATOM  ","HETATM")):
            continue
        atom, res = line[12:16].strip(), line[17:20].strip()
        if line.startswith("ATOM  ") and atom=="CA":
            key = (int(line[22:26]),line[26].strip(),res)
        elif res=="RET" and atom in ("C5","C10","C15"):
            key = atom
        else:
            continue
        priority = (-float(line[54:60]),line[16])
        if key not in best or priority<best[key][0]:
            best[key]=(priority,np.array([float(line[s:s+8]) for s in (30,38,46)]))
    ca={k:v[1] for k,v in best.items() if isinstance(k,tuple)}
    landmarks = np.array([best[a][1] for a in ("C5","C10","C15")])
    return ca,landmarks


def geometry(ca,ret):
    d = np.linalg.norm(ca-ret,axis=1)
    sphere=(1/d)/np.linalg.norm(1/d)
    widths=np.array([width(ca,ret[i],ret[j]) for i,j in combinations(range(3),2)])
    return d,sphere,widths


def structural(pdb_dir):
    scans={k:coordinates(k,pdb_dir) for k in STAGES}
    ca0,ret0=scans["6TK6"]
    common=set.intersection(*(set(ca) for ca,_ in scans.values()))
    selection=sorted(common,key=lambda k:(np.linalg.norm(ca0[k]-ret0[1]),k))[:200]
    if len(selection)!=200: raise ValueError("Fewer than 200 common residue landmarks")
    rows,control,summary=[],[],[]
    for code,stage in STAGES.items():
        ca,ret=scans[code]
        block=[]
        for rank,k in enumerate(selection,1):
            d0,h0,w0=geometry(ca0[k],ret0)
            d,h,w=geometry(ca[k],ret)
            radial=np.sqrt(np.mean((d-d0)**2))
            angle=2*np.arcsin(np.clip(np.linalg.norm(h-h0)/2,0,1))
            delta_w=np.sqrt(np.mean((w-w0)**2))
            block.append(dict(phase=12059+len(rows)+rank-1 if code not in ("6TK6","6TK7") else "",
                              pdb=code,stage=stage,dark_rank=rank,resid=k[0],insertion=k[1],residue=k[2],
                              dark_C10_A=d0[1],radial_rms_A=radial,sphere_angle_rad=angle,
                              width_rms_A=delta_w))
        data=np.array([[r["radial_rms_A"],r["sphere_angle_rad"],r["width_rms_A"]] for r in block])
        decode_sphere(data[:,1:3])
        if code=="6TK6" and np.any(data!=0):
            raise ArithmeticError("Non-zero dark self-comparison")
        if code in ("6TK6","6TK7"):
            control.extend(block)
        else:
            rows.extend(block)
        near,far,overall=(np.median(v,axis=0) for v in (data[:50],data[-50:],data))
        stats=dict(pdb=code,stage=stage)
        for j,name in enumerate(("radial_A","sphere_rad","width_A")):
            stats.update({f"{name}_near50":near[j],f"{name}_far50":far[j],f"{name}_all":overall[j]})
        for col,name in ((1,"sphere"),(2,"width")):
            stats["rho_radial_"+name]=float(spearmanr(data[:,0],data[:,col]).statistic) if code!="6TK6" else ""
        stats["comparison"] = "dark_control" if code in ("6TK6","6TK7") else "light_vs_dark"
        summary.append(stats)
    return rows,control,summary
