"""Build the question-tree release or print one phase with its eight perspectives."""
import argparse
import gzip
import hashlib
import sys
from collections import Counter,defaultdict
from pathlib import Path
from plan import DOMAINS,EXTERNAL,FIELDS,HERE,ROOT,SLOTS,packed,specs,table
from evaluate import archive_tree,samples
from transfer import transfer_tree

sys.path.insert(0,str(HERE.parent/"question_series"))
from score import decide

LABELS={
 "cal_cv_brier":"Calibration Brier loss, grouped cross-validation","eval_brier":"Evaluation Brier loss",
 "eval_angular":"Evaluation squared angular loss","worst_block_brier":"Weakest evaluation block, Brier loss",
 "cal_direction":"Calibration rate difference","eval_direction":"Evaluation rate difference",
 "eval_matched":"Matched evaluation difference","one_label_flip":"Worst single label flip",
 "ordinary_brier":"Ordinary midpoint, Brier loss","ordinary_log":"Ordinary midpoint, log loss",
 "sphere_brier":"Sphere midpoint, Brier loss","sphere_log":"Sphere midpoint, log loss",
 "early_rate":"Early sodium rate difference","late_rate":"Late sodium rate difference",
 "late_within_ion":"Matched within sodium ions","worst_leave_ion":"Weakest single-ion omission",
 "early_excess":"Early excess water retention","late_excess":"Late excess water retention",
 "late_ion_balanced":"Equal weight per late ion","worst_late_block":"Weakest late time block"}
UNITS={"contacts":"Sodium checkpoints and their named chloride partners in the archived salt-water simulation",
       "water":"Identified water oxygens near a named sodium–chloride pair in the original simulation",
       "motor":"Checkpoints of the simulated rotary motor in runs 5 and 35",
       "vision":"Human observers giving consecutive seen/unseen reports in the informative-cue task",
       "sleep":"Participants giving reports after awakening in the French and Finnish studies",
       "lifetime":"Synthetic ion-pair spectra with known generating lifetimes",
       "membrane":"Simulated membrane-network configurations with paired stimulation and sham",
       "circle":"Nonempty sets of directions, with rotations grouped in the finite circle model",
       "machine":"Three-state mathematical machines, with renamed copies represented once",
       "probes":"Finite questionnaires with known counts and bounded answer errors"}
PRIOR_METHOD=("enrichment","compression","sphere","erasure","overlap")
RESULTS=ROOT/"results/question_tree"
WATER=RESULTS/"water_records.tsv.gz"


def fmt(v):
    return "" if v is None else format(float(v),".14g")


def representation(checks):
    digits=[{"pass":1,"fail":0,"insufficient":2}[c.status] for c in checks]
    i,j=3*digits[0]+digits[1],3*digits[2]+digits[3]
    u,v=i/8,j/8
    den=1+u*u+v*v
    return 9*i+j,fmt(2*u/den),fmt(2*v/den),fmt(1-2/den)


def conclusion(checks,ids,summary):
    labels=[LABELS[n] for n in ids]
    if summary=="four_pass":
        return "All four checks supported the stated claim in this setting."
    if summary=="four_fail":
        return "All four checks failed the registered criterion in this setting."
    phrases=[]
    for key,title in (("pass","Supported"),("fail","Failed"),("insufficient","Insufficient")):
        wanted=[name for name,c in zip(labels,checks) if c.status==key]
        if wanted:
            phrases.append(title+" — "+", ".join(wanted)+".")
    return " ".join(phrases)


def perspectives(t,node,checks,ids,statement,verdict,children):
    d=DOMAINS[t["domain"]]
    k=SLOTS.index(t["slot"])
    special=t["tree"]==23473
    detail=node[1]
    observed=[(LABELS[key],c) for key,c in zip(ids,checks) if c.value is not None]
    example=observed[0] if observed else (LABELS[ids[0]],checks[0])
    who=UNITS[t["domain"]]+"."
    when=d.split
    where=f"{d.scope.capitalize()}. Source `{d.source}`."
    which="the full panel" if k==0 else ("cases where the rule holds" if k in (1,3) else "cases where the rule is absent")
    if special:
        who="Topology-indexed sodium ions, chloride ions and water oxygens in the independent NavMs simulation."
        if k>=3:
            who="Topology-indexed sodium and potassium ions and water oxygens in two independent species-specific NavMs runs."
        when="Use 64 adjacent 50-ps pairs per species. Early/late divides the sodium pairs into two groups of 32." if k<=2 else "Fit across the 64 sodium pairs and evaluate across the 64 potassium pairs, each 50 ps apart."
        where="Within a 3.2 Å water shell and 60° cone aimed at the same named chloride across both frames, throughout the membrane-containing box."
    methods=[
        "Select one unused clue in grouped calibration folds. Compare forecasts from the rule alone and from the rule plus this clue.",
        "Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label.",
        "Orient the rate contrast in the calibration direction. Require a ten-percentage-point difference before and after matching or changing one outcome label.",
        "Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss.",
        "Choose an extra or replacement clue using only calibration, then compare both forecasts under ordinary and angular pooling with Brier and log loss."]
    if special:
        methods=["Compare replacement fractions with high occupancy and without it, within time periods, within sodium IDs and after removing one ion.",
                 "Subtract the expected shared cone-water count under independent mixing within the two observed full shells from the observed shared count.",
                 "Subtract the expected shared cone-water count under independent mixing within the two observed full shells from the observed shared count.",
                 "Fit the earlier-shell-size rule on sodium. Score branch-matched potassium cases against the sodium frequency baseline using both midpoints and both losses.",
                 "Fit the earlier-shell-size rule on sodium. Score branch-matched potassium cases against the sodium frequency baseline using both midpoints and both losses."]
    ifs=(["If the result must survive the weakest evaluation block, does it?","If a single evaluation label can be changed, does the separation survive?",
           "If a single evaluation label can be changed, does the separation survive?","If the candidate uses spherical pooling and log loss, is the improvement retained?",
           "If the candidate uses spherical pooling and log loss, is the improvement retained?"] if not special else
         ["If any one late sodium ion is removed, does the comparison survive?","If the weakest late time block is used, is excess retention still present?",
          "If the weakest late time block is used, is excess retention still present?","If sodium estimates are scored on potassium using sphere pooling and log loss, do they help?",
          "If sodium estimates are scored on potassium using sphere pooling and log loss, do they help?"])
    last=checks[-1]
    ifanswer=last.status.capitalize()+". "+last.evidence+(" Score "+fmt(last.value)+"." if last.value is not None else "")
    next_step=("Follow "+" and ".join(str(v) for v in children)+"." if children else "This is a terminal measurement question in the registered tree.")
    return [
      ("Who","Who or what supplied the observations for this question?",who),
      ("What","What specific proposition does this phase test?",t["question"]),
      ("Where","Where is the comparison made and which cases enter?",where+" Use "+which+"."),
      ("Why","Why did the four checks lead to this conclusion?",statement+" "+example[0]+". "+example[1].evidence),
      ("When","When were the measurements or evaluation partitions defined?",when),
      ("How","How was this proposition tested?",methods[k]+" "+detail),
      ("If",ifs[k],ifanswer),
      ("Can","Can the complete claim be supported here, and which question follows?",verdict.capitalize()+". "+next_step)]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase",type=int,choices=range(23173,26173),metavar="23173..26172")
    parser.add_argument("--output",type=Path,default=RESULTS)
    parser.add_argument("--water",type=Path,default=WATER)
    args=parser.parse_args()
    plans=specs()
    assert table(plans,FIELDS)==gzip.decompress((HERE/"registered.tsv.gz").read_bytes())
    panels=samples()
    page_for={}
    by_domain=Counter()
    for p in plans[::5]:
        d=p["domain"]
        page_for[p["tree"]]=f"{d}_{by_domain[d]//10+1:02}"
        by_domain[d]+=1
    cards=defaultdict(list)
    series,measurements,lenses=[],[],[]
    for pos in range(0,len(plans),5):
        tree=plans[pos:pos+5]
        root=tree[0]["phase"]
        if args.phase and not root<=args.phase<root+5:
            continue
        special=tree[0]["prior_phase"]==EXTERNAL
        nodes=transfer_tree(args.water) if special else archive_tree(tree[0],panels)
        page=page_for[root]
        for k,(p,node) in enumerate(zip(tree,nodes)):
            checks,route,third,fourth,choice=node
            phase=p["phase"]
            children=[q["phase"] for q in tree if q["parent"]==phase]
            ids=p["checks"].split(",")
            summary,verdict=decide(checks)
            explanation=conclusion(checks,ids,summary)
            qa=perspectives(p,node,checks,ids,explanation,verdict,children)
            code,x,y,z=representation(checks)
            series.append(dict(**p,route=choice,third=third,fourth=fourth,route_detail=route,
                               children=",".join(map(str,children)),summary=summary,compound=verdict,
                               conclusion=explanation,ordinary_code=code,X=x,Y=y,Z=z))
            prior=f"../../question_series/browse/{p['domain']}_{PRIOR_METHOD[k]}.md#phase-{p['prior_phase']}"
            par=f"#phase-{p['parent']}" if k else prior
            links=f"[Parent {p['parent']}]({par}) · [Earlier phase {p['prior_phase']}]({prior}) ({p['prior_conclusion']})"
            if children:
                links+=" · Follow "+" / ".join(f"[{v}](#phase-{v})" for v in children)
            body=[f"## Phase {phase}","",p["question"],"",links,"",f"**Conclusion** · {explanation} Compound answer **{verdict}**.","",
                  "| Check | Decision | Score | Support | Evidence |","| --- | --- | ---: | ---: | --- |"]
            for key,c in zip(ids,checks):
                measurements.append(dict(phase=phase,check=key,status=c.status,value=fmt(c.value),support=c.support,evidence=c.evidence))
                body.append(f"| {LABELS[key]} | {c.status} | {fmt(c.value) or '—'} | {c.support} | {c.evidence} |")
            body+=["","| Perspective | Question | Answer |","| --- | --- | --- |"]
            for tag,q,answer in qa:
                lenses.append(dict(phase=phase,perspective=tag,question=q,answer=answer))
                body.append(f"| **{tag}** | {q} | {answer} |")
            body+=["",f"Ordinary decision code {code}. Equivalent UAD sphere point ({x}, {y}, {z}).",""]
            if args.phase==phase:
                print("\n".join(body))
                return
            cards[page].append("\n".join(body))
    out=args.output
    out.mkdir(parents=True,exist_ok=True)
    browse=out/"browse"
    browse.mkdir(exist_ok=True)
    if (out/"water_records.tsv.gz").resolve()!=args.water.resolve():
        (out/"water_records.tsv.gz").write_bytes(args.water.read_bytes())
    pages=[]
    for slug,parts in cards.items():
        title=DOMAINS[slug.rsplit("_",1)[0]].name
        file=browse/(slug+".md")
        file.write_text(f"# {title} · question trees\n\nEach numbered phase has four checks and eight perspective questions. Follow the parent and child links within a tree.\n\n"+"\n".join(parts))
        pages.append(file)
    ix=["# Browse the question trees","","Choose a setting and a phase range. Each link contains ten trees of five phases each. "
        +"Every phase includes Who, What, Where, Why, When, How, If and Can, plus its four numerical tests and conclusion.","",
        "[Independent water transfer, phases 23473–23477](browse/water_01.md#phase-23473)","","| Setting | Phases |","| --- | --- |"]
    for d,dom in DOMAINS.items():
        first=[p for p in plans[::5] if p["domain"]==d]
        anchors=[f"[{g['phase']}–{g['phase']+49}](browse/{page_for[g['tree']]}.md)" for g in first[::10]]
        ix.append(f"| {dom.name} | "+", ".join(anchors)+" |")
    (out/"README.md").write_text("\n".join(ix)+"\n")
    for name,rows in (("series",series),("checks",measurements),("perspectives",lenses)):
        packed(out/f"{name}.tsv.gz",table(rows,rows[0].keys()))
    totals=[]
    for col,values in (("all",["all"]),("domain",DOMAINS),("slot",SLOTS)):
        for v in values:
            part=[p for p in series if col=="all" or p[col]==v]
            cnt=Counter(p["summary"] for p in part)
            compound=Counter(p["compound"] for p in part)
            totals.append(dict(group=col,value=v,phases=len(part),**{k:cnt[k] for k in ("four_pass","four_fail","mixed","incomplete")},
                               **{k:compound[k] for k in ("yes","no","undetermined")}))
    (out/"summary.tsv").write_bytes(table(totals,totals[0].keys()))
    listed=pages+[out/f for f in ("README.md","series.tsv.gz","checks.tsv.gz","perspectives.tsv.gz","summary.tsv","water_records.tsv.gz")]
    (out/"SHA256SUMS").write_text("".join(hashlib.sha256(f.read_bytes()).hexdigest()+"  "+str(f.relative_to(out))+"\n" for f in sorted(listed)))
    print(totals[0],dict(Counter(r["status"] for r in measurements)))


if __name__=="__main__":
    main()
