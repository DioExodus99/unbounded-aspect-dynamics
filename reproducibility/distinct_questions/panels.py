"""Build auditable seven-bit measurements from pinned scientific records and finite models."""
import csv
import gzip
import hashlib
from itertools import permutations, product
from math import isfinite
from pathlib import Path
from statistics import median
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[2]


def read(path):
    p = ROOT/path
    with (gzip.open(p,"rt") if p.suffix==".gz" else p.open()) as f:
        return list(csv.DictReader(f,delimiter="\t"))


def bucket(name, key):
    return "cal" if hashlib.sha256(f"{name}/{key}".encode()).digest()[-1]%2==0 else "eval"


def case(key, split, observations, outcomes):
    return (str(key),split,tuple(map(int,observations)),tuple(map(int,outcomes)))


def time_split(t):
    return "cal" if t<=158 else "eval"


def contacts():
    result = []
    for r in read("results/focal_view/phases.tsv"):
        if r["branch"]!="ion":
            continue
        t = int(r["index"])
        if 158<t<162:
            continue
        named = bool(int(r["y"]))
        x = [float(r["distance"])<=5, float(r["change_distance"])<0,int(r["prior_nearest"])>=2,
             int(r["competitors"])>0,float(r["angle"])>=0.5]
        result.append(case(r["phase"],time_split(t),x,[named,int(r["any_contact"]) and not named]))
    return result,{}


def water():
    r0 = [r for r in read("results/ion_shape/cases.tsv.gz")
          if float(r["cutoff_A"])==3.2 and not 158<int(r["frame"])<162]
    cut = median(float(r["spread"]) for r in r0 if int(r["frame"])<=158)
    result = []
    for r in r0:
        x = [int(r["past_count"])>=2,int(r["present_count"])>=2,int(r["water_count"])>=6,
             float(r["facing"])>0,float(r["spread"])>cut]
        result.append(case(f"{r['sodium']}/{r['frame']}",time_split(int(r["frame"])),x,
                           [int(r["replacement"])>0,int(r["stayed"])>0]))
    return result,{"calibration_spread_median":cut}


def motor():
    result = []
    for r in read("results/pump_state/phases.tsv"):
        x = [int(r["water"])>0,int(r["protein"])>=2,int(r["state_age_samples"])>=10,
             float(r["angle_deg"])>=25,float(r["q"])>=.5]
        assert r["run"] in ("5","35")
        result.append(case(r["phase"],"cal" if r["run"]=="5" else "eval",x,
                           [int(r["y"]),float(r["delta_3ns_deg"])>0]))
    return result,{}


def vision(cache):
    trials = []
    for meta in read("results/focal_view/public_inputs.tsv"):
        src = cache/meta["path"]
        if not src.is_file():
            url = ("https://raw.githubusercontent.com/OpenNeuroDatasets/ds006171/"
                   "6e95574c171bed376b9e1c0c1507a7bd556a787c/"+meta["path"])
            content = urlopen(url,timeout=45).read()
            if hashlib.sha256(content).hexdigest()!=meta["sha256"]:
                raise ValueError("Vision source mismatch")
            src.parent.mkdir(parents=True,exist_ok=True)
            src.write_bytes(content)
        assert hashlib.sha256(src.read_bytes()).hexdigest()==meta["sha256"]
        designs = {}
        with src.open(encoding="utf-8-sig") as f:
            for r in csv.DictReader(f,delimiter="\t"):
                code = int(r["trial_type"])
                if code in (11,12,21,22,31,32):
                    designs.setdefault(int(r["trial_number"]),[]).append(r)
        for t, group in sorted(designs.items()):
            prev = designs.get(t-1,[])
            if t<2 or t>400 or t==201 or len(group)!=1 or len(prev)!=1:
                continue
            now, prior = group[0],prev[0]
            code, last = int(now["trial_type"]),int(prior["trial_type"])
            y, before = float(now["subjective_r"]),float(prior["subjective_r"])
            c = float(now["gabor_contrast"])
            if code<30 and y in (0,1) and before in (0,1) and isfinite(c):
                trials.append((f"{meta['who']}/{t}",t,code,last,c,y,before))
    cut = median(c for _,t,_,_,c,_,_ in trials if t<=200)
    result = []
    for key,t,code,last,c,y,before in trials:
        right,prior_right = code in (21,22),last in (21,22,32)
        result.append(case(key,"cal" if t<=200 else "eval",
                           [right,code in (12,22),c>cut,right!=prior_right,last<30],[y,y!=before]))
    return result,{"calibration_signed_contrast_median":cut}


def sleep():
    data = [r for r in read("results/dream_probe/features.tsv.gz") if r["length"]=="8" and r["report"] in ("0","1","2")]
    keys = ("O1_early_slow","C3_early_alpha","eye_early_slow")
    cuts = {k:median(float(r[k]) for r in data if r["study"]=="oudiette") for k in keys}
    result = []
    for r in data:
        assert r["study"] in ("oudiette","turku")
        x = [float(r[k])>cuts[k] for k in keys]+[float(r["O1_late_alpha"])>float(r["O1_early_alpha"]),
                                                float(r["C3_late_slow"])>float(r["C3_early_slow"])]
        result.append(case(f"{r['study']}/{r['episode']}","cal" if r["study"]=="oudiette" else "eval",
                           x,[r["report"]=="2",r["report"]=="1"]))
    return result,cuts


def lifetime():
    data = read("results/pair_lifetime/phases.tsv")
    keys = ("true_rot0_ns","true_kon_per_M_ns")
    cuts = {k:median(float(r[k]) for r in data if int(r["draw"])%2) for k in keys}
    result = []
    for r in data:
        x = [float(r["max_free_M"])>=.5,r["condition"]=="strong_mask",
             *[float(r[k])>cuts[k] for k in keys],r["condition"]=="biased_K"]
        result.append(case(r["phase"],"cal" if int(r["draw"])%2 else "eval",x,
                           [r["ordinary_success"]=="True",r["sphere_unresolved"]=="True"]))
    return result,cuts


def membrane():
    result = []
    for r in read("results/ion_action/membrane.tsv"):
        if float(r["dt"])!=.01:
            continue
        key = "/".join(r[k] for k in ("graph","profile","mean_K_mM","coupling","gap"))
        x = [float(r["coupling"])>=1,float(r["mean_K_mM"])>=.4,int(r["gap"])==18,
             r["graph"]=="ring",r["profile"]=="receiver"]
        result.append(case(key,bucket("membrane",key),x,
                           [int(r["spikes7"])>0,int(r["spikes7"])>int(r["sham7"])]))
    return result,{}


def circle():
    result = []
    def feasible(indices):
        if len(indices)<=1:
            return True
        loc = sorted(indices)
        gaps = [b-a for a,b in zip(loc,loc[1:]+[loc[0]+12])]
        return max(gaps)>=8  # A covering arc of width at most 120° leaves a gap of at least 240°.
    for m in range(1,4096):
        if m!=min(((m<<i)|(m>>(12-i)))&4095 for i in range(12)):
            continue
        loc = {i for i in range(12) if m & (1<<i)}
        def pair(d):
            return any((i+d)%12 in loc for i in loc)
        x = [len(loc)>=4,pair(1),pair(6),any({(i+4)%12,(i+8)%12}<=loc for i in loc),pair(3)]
        good = feasible(loc)
        repair = not good and any(feasible(loc-{i}) for i in loc)
        key = format(m,"03x")
        result.append(case(key,bucket("circle",key),x,[good,repair]))
    return result,{}


def machine():
    result = []
    perms = list(permutations(range(3)))
    def canonical(a,b,answers):
        variants = []
        for perm in perms:  # perm maps new indices to old indices.
            inv = {old:i for i,old in enumerate(perm)}
            variants.append(tuple(inv[act[i]] for act in (a,b) for i in perm)+tuple(answers[i] for i in perm))
        return min(variants)
    actions = list(product(range(3),repeat=3))
    for a,b in product(actions,repeat=2):
        images = [tuple(sum({1<<act[i] for i in range(3) if mask & (1<<i)}) for act in (a,b)) for mask in range(8)]
        for answers in product((1,2,3),repeat=3):  # Bitmask 3 permits either reply.
            if a+b+answers!=canonical(a,b,answers):
                continue
            def incompatible(s):
                v = 3
                for i in range(3):
                    if s & (1<<i):
                        v &= answers[i]
                return v==0
            bad_now = {s for s in range(1,8) if incompatible(s)}
            bad = set(bad_now)
            while True:
                extra = {s for s in range(1,8) if any(t in bad for t in images[s])}-bad
                if not extra:
                    break
                bad.update(extra)
            x = [len(set(a))<3,any(i==j for i,j in enumerate(b)),all(a[b[i]]==b[a[i]] for i in range(3)),
                 3 in answers,1 in answers and 2 in answers]
            key = "".join(map(str,a+b+answers))
            result.append(case(key,bucket("machine",key),x,[7 not in bad,any(s in bad-bad_now for s in (3,5,6))]))
    return result,{}


def probes():
    # Seven thresholds followed by six differently worded, genuinely non-threshold tests.
    extra = ({0,2,4,6},{2,3,6,7},{2,3,4,5},{0,3,6},{2,3,5,7},{0,7})
    menu = [{v for v in range(8) if v>=k} for k in range(1,8)]+list(extra)
    assert len({frozenset(g) for g in menu})==13
    words = [sum(1<<j for j,g in enumerate(menu) if v in g) for v in range(8)]
    pairs = [a^b for i,a in enumerate(words) for b in words[i+1:]]
    result = []
    for mask in range(1,1<<13):
        key = format(mask,"04x")
        x = [bool(mask & (1<<j)) for j in (7,3,9,10,12)]
        y = [min((z&mask).bit_count() for z in pairs)>=2,
             min(((words[0]^w)&mask).bit_count() for w in words[1:])>=3]
        result.append(case(key,bucket("probes",key),x,y))
    return result,{}


def build(name, cache):
    if name=="vision":
        return vision(cache)
    return {"contacts":contacts,"water":water,"motor":motor,"sleep":sleep,
            "lifetime":lifetime,"membrane":membrane,"circle":circle,"machine":machine,"probes":probes}[name]()
