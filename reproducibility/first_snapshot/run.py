"""Execute frozen first-snapshot tests and build the browsable evidence record."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
from plan import CONTEXTS, FEATURES, FIRST, HERE, OUT, PERSP, SLOTS, manifest, read, write
from scoring import evaluate, load, primary

UNITS=("Brier gain over occupancy/context","Within-group concordance minus 0.5","Brier gain over ordinary pooling",
       "Brier gain on excluded ion identities","Brier gain with other-species training")
METHODS=("Fit the contextual rate and an ordinary pooled binary-clue rate before the time split.",
         "Compare waters with different outcomes around one starting ion at one time. Ties get half credit.",
         "Pool the same two fitted probabilities in ordinary coordinates and by averaging their spherical angles.",
         "Fit on even-ID ions to score odd-ID ions, reverse the roles, and combine the held-out water scores.",
         "Fit both forecasts in the other species' first half and apply them to the target species' later half.")


def format_value(number):
    return "" if number is None else f"{number:.12g}"


def decisions(checks):
    labels=[c["status"] for c in checks]
    yes,no=labels.count("pass"),labels.count("fail")
    verdict="yes" if yes==4 else "no" if no else "undetermined"
    group="four_pass" if yes==4 else "four_fail" if no==4 else "incomplete" if "insufficient" in labels else "mixed"
    a,b,c,d=[("fail","pass","insufficient").index(z) for z in labels]
    i,j=3*a+b,3*c+d
    u,v=i/8,j/8
    denom=1+u*u+v*v
    return group,verdict,9*i+j,(2*u/denom,2*v/denom,1-2/denom)


def perspectives(s,k,checks,verdict):
    best=lambda c:f"W{c['window']} {format_value(c['value']) or 'undefined'} ({c['status']})"
    metric=UNITS[k]
    test_event=("an original water is absent and at least one newcomer is present" if s["target"]=="turnover"
                else "an original water is absent")
    return list(zip(PERSP,(
        ("Who supplied the test cases?",f"Original water oxygens around individual {s['species']} ions in the NavMs trajectory."),
        ("What observation defines the event?",f"At {s['horizon_ps']} ps, {test_event} in the {s['region']}."),
        ("Where was the starting region?",("A 0.32 nm shell within 60 degrees of the frozen initial chloride direction."
                                           if s["region"]=="cone" else "A 0.32 nm shell around the tracked cation.")),
        ("Why did the compound check reach this result?",metric+" by later window: "+", ".join(map(best,checks))+"."),
        ("When were the cues and outcomes read?",f"Read {FEATURES[s['feature']]} at the starting snapshot, then score the tagged water {s['horizon_ps']} ps later."),
        ("How was the comparison made?",METHODS[k]+" Baseline: "+CONTEXTS[s["context"]]+"."),
        ("If evaluation is restricted to the last window, what remains?",best(checks[-1])+f", with {checks[-1]['events']} events among {checks[-1]['water_cases']} original-water cases."),
        ("Can the four-window criterion be affirmed?",verdict.capitalize()+". A pass requires a positive improvement and adequate support in every window."),
    )))


def page(phase):
    return "phases_"+str(FIRST+50*((phase-FIRST)//50))+".md"


def run(inputs,output,phase=None):
    specs=manifest()
    assert [{k:str(v) for k,v in s.items()} for s in specs]==read(HERE/"registered.tsv.gz")
    panels=load(inputs)
    series,checks_all,qa_all=[],[],[]
    cards=defaultdict(list)
    for i in range(0,len(specs),5):
        root=specs[i]
        if phase and not root["phase"]<=phase<root["phase"]+5:
            continue
        matrix=evaluate(root,panels)
        for k,checks in enumerate(matrix):
            s=specs[i+k];n=s["phase"]
            if phase and n!=phase:
                continue
            group,verdict,ordinary,coords=decisions(checks)
            qa=perspectives(s,k,checks,verdict)
            conclusion=f"{sum(c['status']=='pass' for c in checks)} of four windows passed. Four-window answer: {verdict}."
            series.append(dict(**s,summary=group,verdict=verdict,conclusion=conclusion,code=ordinary,
                               sphere_x=format_value(coords[0]),sphere_y=format_value(coords[1]),sphere_z=format_value(coords[2])))
            summary=[dict(phase=n,metric=UNITS[k],**dict(c,value=format_value(c["value"]))) for c in checks]
            checks_all.extend(summary)
            qa_all.extend(dict(phase=n,perspective=p,question=q,answer=a) for p,(q,a) in qa)
            parent=s["parent"];children=((n+1,n+2),(n+2,),(n+2,),(),())[k]
            parentlink=(f"#phase-{parent}" if k else "../../question_tree/browse/water_01.md#phase-23473")
            nav=f"[Parent {parent}]({parentlink})"+"".join(f" · [Follow {j}](#phase-{j})" for j in children)
            lines=[f"## Phase {n}","",s["question"],"",conclusion+" "+nav,"",
                   f"| Window | {UNITS[k]} | Result | Events / water cases | Mixed-outcome ion–anchor groups |",
                   "| --- | ---: | --- | ---: | ---: |"]
            for c in summary:
                lines.append(f"| {c['window']} | {c['value'] or 'undefined'} | {c['status']} | {c['events']} / {c['water_cases']} | {c['informative_groups']} |")
            lines+=["","| Perspective | Question and answer |","| --- | --- |"]
            lines.extend(f"| {p} | {q} {a} |" for p,(q,a) in qa)
            lines+=["",f"Decision code {ordinary}. UAD sphere ({', '.join(map(format_value,coords))}).",""]
            if phase:
                print("\n".join(lines));return
            cards[page(n)].append("\n".join(lines))
    browse=output/"browse";browse.mkdir(parents=True,exist_ok=True)
    for name,items in cards.items():
        (browse/name).write_text("# First-snapshot water forecasts\n\n"+"\n".join(items))
    for name,rows in (("series",series),("checks",checks_all),("perspectives",qa_all)):
        write(output/(name+".tsv.gz"),rows)
    sums=[]
    for field in ("all","slot","species","region","horizon_ps","target","feature","context"):
        keys=["all"] if field=="all" else list(dict.fromkeys(s[field] for s in series))
        for key in keys:
            subset=series if field=="all" else [s for s in series if s[field]==key]
            ct=Counter(s["summary"] for s in subset)
            sums.append(dict(field=field,key=key,phases=len(subset),**{z:ct[z] for z in ("four_pass","four_fail","mixed","incomplete")}))
    write(output/"summary.tsv",sums)
    main=primary(specs[0],panels)
    (output/"primary.json").write_text(json.dumps(main,indent=2)+"\n")
    ix=["# Browse phases 29173–32172","", "[Study report](../../notes/FIRST_SNAPSHOT_29173_32172.md) · [Registered methods](../../reproducibility/first_snapshot/PROTOCOL.md) · [All checks](checks.tsv.gz) · [All eight perspectives](perspectives.tsv.gz)","",
        "| Ion | Horizon | Region | Phases |","| --- | --- | --- | --- |"]
    for i in range(0,3000,250):
        group=specs[i:i+250];s=group[0]
        links=", ".join(f"[{group[j]['phase']}–{group[j+49]['phase']}](browse/{page(group[j]['phase'])})" for j in range(0,250,50))
        ix.append(f"| {s['species']} | {s['horizon_ps']} ps | {s['region']} | {links} |")
    (output/"README.md").write_text("\n".join(ix)+"\n")
    # Both replays and the published directory checksum report files independently of the input location.
    files=sorted([p for p in output.glob("*") if p.is_file() and p.name!="SHA256SUMS"]+list(browse.glob("*.md")))
    (output/"SHA256SUMS").write_text("".join(hashlib.sha256(p.read_bytes()).hexdigest()+"  "+str(p.relative_to(output))+"\n" for p in files))
    print(sums[0], Counter(c["status"] for c in checks_all))
    print(json.dumps(main))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,default=OUT/"inputs");p.add_argument("--output",type=Path,default=OUT)
    p.add_argument("--phase",type=int,choices=range(FIRST,FIRST+3000),metavar="29173..32172")
    a=p.parse_args();run(a.inputs,a.output,a.phase)
