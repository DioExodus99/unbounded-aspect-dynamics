"""Analyze late cues from original response files and a frozen assistant transcript."""
from pathlib import Path
import argparse
from hashlib import sha256
from urllib.request import urlopen
import numpy as np
import pandas as pd
from displays import questions, truth

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
CUES = {1:"neutral", 2:"early", 3:"late", 4:"double", 5:"same_neutral", 6:"same_double"}


def inputs(folder, fetch):
    sources = pd.read_csv(HERE/"sources.tsv", sep="\t")
    folder.mkdir(parents=True, exist_ok=True)
    for item in sources.itertuples():
        p = folder/item.name
        if fetch and not p.exists():
            with urlopen(item.url, timeout=120) as reply:
                data = reply.read()
            if sha256(data).hexdigest() != item.sha256:
                raise ValueError(f"Unverified download for {item.name}")
            p.write_bytes(data)
        if sha256(p.read_bytes()).hexdigest() != item.sha256:
            raise ValueError(f"Input hash mismatch for {p}")


def wrapped(response, target, period):
    return abs((response-target+period/2) % period - period/2)


def bars(folder, exp):
    d = pd.read_csv(folder/f"bar{exp}.csv").rename(columns={"Subject":"subID", "probe type":"probe","cue type":"cue"})
    d["dimension"] = d.probe.map({1:"col", 2:"ori"})
    d["condition"] = d.cue.map(CUES)
    assert not d.isna().any().any() and d.subID.nunique() == 31
    assert set(d.cue) == set(range(1, 5 if exp == 2 else 7))
    by_dim = []
    for dim, period in (("col",360),("ori",180)):
        a = d[d.dimension == dim].copy()
        errors = np.stack([wrapped(a.response, a[dim+k], period) for k in ("","2","3")])
        closest = errors == errors.min(axis=0)
        a["error"] = errors[0]
        a["target_nearest"] = closest[0]/closest.sum(axis=0)
        by_dim.append(a)
    trials = pd.concat(by_dim, ignore_index=True)
    bars = trials.groupby(["subID","dimension","condition"]).agg(n=("error","size"),error=("error","mean"),
                                  target_nearest=("target_nearest","mean")).reset_index()
    assert set(bars.n) == {100 if exp == 2 else 48}
    bars["experiment"] = exp
    return trials, bars


def profile_audit(folder, trials, exp):
    """Look for an exact numerical explanation, never infer cross-file identity."""
    s = pd.read_csv(folder/f"bar{exp}_summary.csv").set_index("subID")
    cells = list(s.columns)
    compatible = []
    for uid, person in trials.groupby("subID"):
        options = {}
        for (dim, cond), v in person.groupby(["dimension","condition"]):
            ordered = np.sort(v.error)
            k = np.arange(1, len(v)+1)
            if exp == 3:
                k = k[-1:]
            options[f"{dim}_{cond}"] = (k, np.cumsum(ordered)[k-1]/k)
        for sid, target in s.iterrows():
            counts = []
            for name in cells:
                sizes, values = options[name]
                keep = sizes[np.isclose(values, target[name], rtol=0, atol=1e-6)]
                if len(keep) == 0:
                    break
                counts.append(int(max(keep)))
            if len(counts) == len(cells):
                compatible.append(dict(experiment=exp,raw_profile=uid,summary_profile=sid,
                                       cells=len(cells),max_compatible_rows=sum(counts)))
    out = pd.DataFrame(compatible)
    assert len(out) == out.raw_profile.nunique() == out.summary_profile.nunique() == 31
    return out


def words(folder, exp):
    w = pd.read_csv(folder/f"word{exp}.csv")
    p = w[w.congr.notna()].copy()
    assert p[["word_acc","levD","rates1","rates2","feat_acc"]].notna().all().all()
    assert set(p.tdur) == {12,24,36,48} and set(p.congr) == {0,1}
    assert p.rates1.between(0,8).all() and p.rates2.between(0,8).all()
    p["exact"] = (p.levD == 0).astype(float)
    p["word_right_feature_wrong"] = p.exact*(1-p.feat_acc)
    assert (p.loc[p.congr == 1,"exact"] == p.loc[p.congr == 1,"word_acc"]).all()
    metrics = ["exact","word_acc","feat_acc","rates1","rates2","word_right_feature_wrong"]
    g = p.groupby(["subj","tdur","congr"])[metrics].mean().reset_index()
    assert len(g) == 18*4*2
    sizes = p.groupby(["subj","tdur","congr"]).size().rename("trials").reset_index()
    strata = g.merge(sizes,validate="one_to_one")
    strata["experiment"] = exp
    a = g.groupby(["subj","congr"])[metrics].mean()
    catch = w[w.congr.isna()].groupby("subj").agg(catch_n=("subj","size"), catch_feature_rating=("rates1","mean"),
                                               catch_word_rating=("rates2","mean"))
    records = []
    for sid in sorted(p.subj.unique()):
        unrelated, related = (a.loc[(sid,c)] for c in (0,1))
        rec = {"experiment":exp, "observer":int(sid), "present_n":int((p.subj == sid).sum()),
               **catch.loc[sid].to_dict()}
        for metric in metrics:
            rec[metric+"_unrelated"] = unrelated[metric]
            rec[metric+"_related"] = related[metric]
            rec[metric+"_gain"] = related[metric]-unrelated[metric]
        records.append(rec)
    return pd.DataFrame(records), strata


def assistant():
    key = truth()
    frozen = pd.read_csv(ROOT/"results/after_display/frozen_assistant.tsv",sep="\t").set_index("card")
    assert set(frozen.index) == set(key) and frozen.shape == (48,3)
    rows = []
    for n,(j,k,switched,_) in sorted(questions().items()):
        code = frozen.iloc[frozen.index.get_loc(n),j]
        assert len(code)==2 and code[0] in "RBGY" and code[1] in "HVUD"
        target = key[n][j][k]
        full = code[k]
        sparse = "" if switched else full
        rows.append(dict(card=n,location=j+1,requested=["color","tilt"][k],switch=int(switched),
            target=target,full_answer=full,sparse_answer=sparse,full_match=int(full==target),
            sparse_match=int(sparse==target),sparse_with_guess=.25 if switched else int(sparse==target)))
    return pd.DataFrame(rows)


def phase_record(n, title, left, right, details, unit_left, unit_right, sample):
    encoded = 2.**right
    assert np.isclose(np.log2(encoded), right)
    return dict(phase=n,title=title,left=float(left),right=float(right),encoded_right=encoded,unit_left=unit_left,
                unit_right=unit_right,sample=sample,details=details)


def group_row(family, metric, values, unit):
    values = np.array(values,dtype=float)
    rng = np.random.default_rng(12531352)
    draws = rng.choice(values,(10000,len(values))).mean(axis=1)
    low,high = np.quantile(draws,[.025,.975])
    return dict(family=family,metric=metric,mean=values.mean(),low=low,high=high,n=len(values),unit=unit)


def output_table(frame,path):
    frame.to_csv(path,sep="\t",index=False,float_format="%.10g",lineterminator="\n")


def run(folder, root):
    out = root/"results/after_display"
    notes = root/"notes/after_display"
    notes.mkdir(parents=True,exist_ok=True)
    out.mkdir(parents=True,exist_ok=True)
    records, groups, bar_cells, audits, word_observers, word_cells = [], [], [], [], [], []
    for exp in (2,3):
        raw,b = bars(folder,exp)
        bar_cells.append(b)
        audits.append(profile_audit(folder,raw,exp))
        p = b.pivot(index="subID", columns=["dimension","condition"],values="error")
        lookup = pd.read_csv(folder/f"bar{exp}_summary.csv")
        for cond in ["neutral","late","early"] + (["same_neutral","same_double"] if exp==3 else []):
            for dim,unit in [("col","color steps"),("ori","orientation degrees")]:
                delta = p[dim,cond]-p[dim,"double"]
                groups.append(group_row(f"bars{exp}",f"{dim}_{cond}_minus_switch",delta,unit))
                groups.append(group_row(f"summary{exp}",f"{dim}_{cond}_minus_switch",
                              lookup[f"{dim}_{cond}"]-lookup[f"{dim}_double"],unit))
        gains = p.xs("neutral",level="condition",axis=1)-p.xs("double",level="condition",axis=1)
        for sid,x in gains.iterrows():
            n = len(records)+1253
            nt = 100 if exp==2 else 48
            details = (f"After a neutral cue the mean errors were {p.loc[sid,('col','neutral')]:.2f} color steps "
                f"and {p.loc[sid,('ori','neutral')]:.2f} orientation degrees. After switching the requested feature, "
                f"they were {p.loc[sid,('col','double')]:.2f} and {p.loc[sid,('ori','double')]:.2f}, respectively. "
                f"Each feature and condition contributed {nt} trials. Positive differences indicate smaller error after switching.")
            records.append(phase_record(n,f"Recovering a different feature after the cue changes",x.col,x.ori,
                details,"color steps","orientation degrees",f"Bar experiment {exp}, raw-file observer {sid}"))
        for dim,unit in [("col","color steps"),("ori","orientation degrees")]:
            groups.append(group_row(f"bars{exp}",f"{dim}_switch_error",p[dim,"double"],unit))
        if exp==3:
            nearest = b[b.condition=="double"].pivot(index="subID",columns="dimension",values="target_nearest")
            for dim in ("col","ori"):
                groups.append(group_row("bars3",dim+"_switch_closest",nearest[dim],"fraction"))
    for exp in (2,3):
        obs,cells = words(folder,exp)
        word_observers.append(obs)
        word_cells.append(cells)
        feature, rating = ("position","visibility") if exp==2 else ("letter case","confidence")
        for metric in ("exact","word_acc","feat_acc","rates1","rates2","word_right_feature_wrong"):
            unit = "rating steps" if metric in ("rates1","rates2") else "fraction"
            for cond in ("unrelated","related","gain"):
                groups.append(group_row(f"words{exp}",metric+"_"+cond,obs[metric+"_"+cond],unit))
        for col in ("catch_feature_rating","catch_word_rating"):
            groups.append(group_row(f"words{exp}",col,obs[col],"rating steps"))
        for row in obs.itertuples():
            details = (f"The related and unrelated spoken cues yielded exact word matches on {row.exact_related:.1%} and "
                f"{row.exact_unrelated:.1%} of trials after weighting durations equally. For {feature} the figures were "
                f"{row.feat_acc_related:.1%} and {row.feat_acc_unrelated:.1%}. The mean {rating} changes were "
                f"{row.rates2_gain:+.2f} steps for the word and {row.rates1_gain:+.2f} for its {feature} on a 0–8 scale. "
                f"This record contains {row.present_n} target-present trials and {int(row.catch_n)} target-absent controls. "
                "A related sound can help someone guess the word.")
            records.append(phase_record(len(records)+1253,f"What did the spoken clue change about the word and its {feature}?",
                row.exact_gain,row.feat_acc_gain,details,"fraction","fraction",f"Word experiment {exp}, observer {row.observer}"))
    d = b.pivot(index="subID",columns=["dimension","condition"],values="error")
    effects = {dim:float((d[dim,"same_neutral"]-d[dim,"double"]).mean()) for dim in ("col","ori")}
    records.append(phase_record(1351,"Do two neutral cues explain the apparent switching benefit?",effects["col"],effects["ori"],
        f"Both conditions have two cue events. On switch trials the response was closest to the target bar on "
        f"{nearest.col.mean():.1%} of color reports and {nearest.ori.mean():.1%} of tilt reports. The reference for three "
        "exchangeable locations is one third. Ties receive fractional credit. The DNE coordinates give two-neutral minus "
        "switch error. This control reuses the 31 observers from bar experiment 3.","color steps","orientation degrees",
        "31 bar observers, experiment 3"))
    machine = assistant()
    records.append(phase_record(1352,"Which answers survive in a deliberately limited assistant transcript?",
        machine.full_match.mean(),machine.sparse_match.mean(),f"The full record answered {machine.full_match.sum()}/48 "
        f"later questions. The single-feature record answered {machine.sparse_match.sum()}/48 and abstained on "
        f"{machine.switch.sum()} switches. With uniform guesses on abstentions its expected match rate is "
        f"{machine.sparse_with_guess.mean():.1%}. The experiment manipulates the information passed to a later reader.",
        "fraction","fraction","48 cards in one assistant session"))
    df = pd.DataFrame(records)
    assert list(df.phase)==list(range(1253,1353))
    for start,end in ((1253,1283),(1284,1314),(1315,1332),(1333,1350)):
        subset=df[df.phase.between(start,end)]
        assert np.isclose(np.log2(np.exp(np.log(subset.encoded_right).mean())),subset.right.mean())
    for name,frame in [("phases",df),("group",pd.DataFrame(groups)),("bar_cells",pd.concat(bar_cells)),
                       ("summary_audit",pd.concat(audits)),("word_by_observer",pd.concat(word_observers)),
                       ("word_by_duration",pd.concat(word_cells)),("delayed_reader",machine)]:
        output_table(frame,out/(name+".tsv"))
    for r in df.itertuples():
        page=(f"# Phase {r.phase} — {r.title}\n\n{r.sample}.\n\n{r.details}\n\n"
              f"| DNE reading | Left | Right |\n| --- | ---: | ---: |\n"
              f"| Direct value | {r.left:+.5f} | {r.right:+.5f} |\n| Unit | {r.unit_left} | {r.unit_right} |\n\n"
              f"Encoding one right-coordinate unit as a base-two exponent gives {r.encoded_right:.7g}. "
              "The logarithm recovers the right reading.\n\n"
              "[Series findings](../AFTER_DISPLAY_1253_1352.md) · [Protocol and sources](../../reproducibility/after_display/PROTOCOL.md) "
              "· [Numerical record](../../results/after_display/phases.tsv)\n")
        (notes/f"PHASE_{r.phase}.md").write_text(page)


if __name__ == "__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("inputs",type=Path)
    cli.add_argument("output",type=Path)
    cli.add_argument("--fetch",action="store_true")
    args=cli.parse_args()
    inputs(args.inputs,args.fetch)
    run(args.inputs,args.output)
