"""Run the 600 five-question trees, or print one complete question card."""
import argparse
from collections import Counter,defaultdict
import gzip
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.stats import t as student

from plan import HERE,ROOT,OUT,SLOTS,make,tsv,write
from score import bridge_tree,taste_tree,panel_tree,load
from design_sensitivity import calculate as design_sensitivity

NAMES={"bridge":"Molecular link and experimental design","dose":"Salt level and reported intensity",
       "carrier_slope":"Carrier and dose response","carrier_level":"Carrier at fixed salt level",
       "carrier_difference":"Differences between carrier effects","water":"Simulated ion hydration","sleep":"EEG and dream reports"}
PERS=("Who","What","Where","Why","When","How","If","Can")
TAGS=("root","support","alternative","support follow-up","alternative follow-up")


def number(v):
    return "" if v is None else format(v,".12g")


def decide(checks):
    counts=Counter(c.status for c in checks)
    p,f=counts["pass"],counts["fail"]
    return ("four_pass" if p==4 else "four_fail" if f==4 else "mixed" if p and f else "incomplete",
            "no" if f else "yes" if p==4 else "undetermined")


def code(checks):
    a,b,c,d=[{"fail":0,"pass":1,"insufficient":2}[v.status] for v in checks]
    i,j=3*a+b,3*c+d;u,v=i/8,j/8;den=1+u*u+v*v
    return (9*i+j,*map(number,(2*u/den,2*v/den,1-2/den)))


def narrative(t,k,checks):
    verdict,compound=decide(checks)
    groups={s:[c.name for c in checks if c.status==s] for s in ("pass","fail","insufficient")}
    phrases={"four_pass":"All four checks supported the registered claim.","four_fail":"All four checks failed the registered criterion."}
    conclusion=phrases.get(verdict) or " ".join(label+" "+", ".join(groups[status])+"." for status,label in
                  (("pass","Passed:"),("fail","Failed:"),("insufficient","Insufficient:")) if groups[status])
    typ=t["domain"]
    if typ=="bridge":
        who=["People with measured ratings and simulated sodium ions with tracked water identities.",
             "A hypothetical population assigned the two observed marginal rates.",
             "Three constructed joint distributions with the same two marginal rates.",
             "32 synthetic people per replicate in a known-effect model.","32 synthetic people per replicate in a zero-effect model."][k]
        where=["Audit both source records at the stated human dose and carrier.","Compare the lowest feasible conditional risk difference under four source margins.",
               "Use the exact lower, upper and independent joint-frequency tables.","Paired synthetic local exposure and report, conditional on person and nuisance stratum.",
               "Paired synthetic exposure and report sharing a nuisance cause."][k]
        when="Human rating at the named dose; molecular frames were generated in a different study." if k<3 else "512 repeated synthetic experiments, with 16 observations per person per nuisance stratum."
        how=["Check which data columns and joint observations actually exist.",
             "Apply exact binary joint-probability bounds and translate them into risk differences.",
             "Build the extremal couplings and the product distribution using rational arithmetic.",
             "Estimate a within-person/stratum effect and assess clustered interval coverage and detection.",
             "Compare the naive difference with a within-person/stratum estimate under known zero effect."][k]
        ifq=["If concentration is held fixed, is a personal hydration measurement left?",
             "If we use the even-numbered participants, must the association still be positive?",
             "If the two quantities are independent, do the observed margins change?",
             "If we evaluate only the first half of replicates, is the planted effect detected?",
             "If a common cause drives both variables, does adjustment reduce the apparent effect?"][k]
    elif typ in ("water","sleep"):
        who=(("Simulated "+str(t["setting"])+" ions identified by topology index.") if typ=="water" else
             "People in the "+str(t["setting"])+" awakening study with an EEG window and a subsequent report.")
        where=t["description"]+"."
        when=("50 ps between molecular snapshots. Grouped splits keep the ion ID intact." if typ=="water" else
              "One eight-second EEG setting per labeled episode; training and evaluation have disjoint people.")
        how=["Compare event rates for both clues against the rest and repeat within units.",
             "Fit first-clue and two-clue outcome rates on one unit half and score the other.",
             "Fit second-clue and two-clue outcome rates on one unit half and score the other.",
             "Compare the both-clues group with each alternative pattern.",
             "Pool the gate estimate with the overall probability in ordinary and spherical coordinates."][k]
        ifq=["If the same unit supplies both kinds of case, does enrichment survive?",
             "If the transfer direction is reversed, does the second clue help under log loss?",
             "If the transfer direction is reversed, does the first clue help under log loss?",
             "If each sample half must beat all three alternatives, does the result survive?",
             "If the transfer is reversed, does angular pooling still improve log loss?"][k]
    else:
        who="Participants with finite paired saltiness ratings in Zhang’s public workbook."
        where=t["description"]+"."
        when="Within the recorded participant and designated blocks. D1–D8 denote ordered salt levels; presentation order is not inferred from the labels."
        how=["Pair ratings within person, then test the mean, median, majority and single-person omission.",
             "Compare a prespecified size threshold with the two ID halves and two robust summaries.",
             "Count participants whose signed contrasts exceed positive and negative cutoffs.",
             "Use a separately recorded water recognition threshold to predict the sign in held-out participants.",
             "Transfer a mean or median between disjoint groups and compare errors with a zero-contrast forecast."][k]
        ifq=["If any one person is left out, is the mean still positive?",
             "If the median is used, does the 0.10-unit threshold still hold?",
             "If the cutoff is raised to ±0.25, are both directions still observed?",
             "If the groups are reversed and spherical pooling is used, does prediction improve?",
             "If we reverse transfer and use absolute error, is forecasting better than zero?"][k]
    nexts=((t["tree"]+1,t["tree"]+2),(t["tree"]+3,),(t["tree"]+4,),(),())[k]
    next_answer=(" Follow "+", ".join(map(str,nexts))+"." if nexts else " This is a terminal question in this tree.")
    def obs(c):
        return c.status.capitalize()+". "+c.evidence+(" Score "+number(c.value)+"." if c.value is not None else "")
    qa=list(zip(PERS,("Who supplied the cases?","What is being tested?","Where does the comparison apply?",
             "Why was this conclusion reached?","When are the measurements or partitions defined?",
             "How was the proposition tested?",ifq,"Can all four conditions be affirmed?"),
             (who,t["question"],where,conclusion+" "+obs(checks[0]),when,how,obs(checks[-1]),compound.capitalize()+"."+next_answer)))
    return verdict,compound,conclusion,qa,nexts


def headline(data):
    ratings=data[0];v=ratings[:,0,7]-ratings[:,0,0];v=v[np.isfinite(v)];n=len(v)
    m=float(np.mean(v));se=float(np.std(v,ddof=1)/np.sqrt(n));hw=student.ppf(.975,n-1)*se
    return dict(n=n,positive=int((v>0).sum()),negative=int((v<0).sum()),tied=int((v==0).sum()),mean=m,
                median=float(np.median(v)),paired_t_95=[m-hw,m+hw],finite_ratings=int(np.isfinite(ratings).sum()),
                total_rating_slots=ratings.size,mean_low=float(np.nanmean(ratings[:,0,0])),mean_high=float(np.nanmean(ratings[:,0,7])))


def main():
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument("--output",type=Path,default=OUT)
    args.add_argument("--taste",type=Path,default=OUT/"taste.tsv.gz")
    args.add_argument("--phase",type=int,choices=range(26173,29173),metavar="26173..29172")
    o=args.parse_args()
    specs=make()
    assert tsv(specs)==gzip.decompress((HERE/"registered.tsv.gz").read_bytes())
    data=load(o.taste)
    rows,ckrows,qarows=[],[],[]
    pages=defaultdict(list)
    mapping={}
    for off in range(0,len(specs),5):
        tree=specs[off:off+5];root=tree[0]
        if o.phase and not root["phase"]<=o.phase<root["phase"]+5:continue
        dom=root["domain"]
        if dom=="bridge":nodes=bridge_tree(root,data[0],data[3],o.taste)
        elif dom in ("water","sleep"):nodes=panel_tree(root,data[2])
        else:nodes=taste_tree(root,data[0],data[1])
        for k,(s,checks) in enumerate(zip(tree,nodes,strict=True)):
            phase=s["phase"];summary,verdict,conclusion,qa,children=narrative(s,k,checks)
            integer,x,y,z=code(checks)
            row=dict(**s,children=",".join(map(str,children)),summary=summary,compound=verdict,
                     conclusion=conclusion,ordinary_code=integer,sphere_x=x,sphere_y=y,sphere_z=z)
            rows.append(row)
            # A tree stays on one page; numbered pages contain ten complete trees.
            page=f"phases_{26173+(off//50)*50}"
            mapping[phase]=page
            prior=s["parent"]
            if k:plink=f"#phase-{prior}"
            elif dom=="sleep":plink="../../question_series/browse/sleep_enrichment.md#phase-21373"
            else:plink=f"../../question_tree/browse/water_01.md#phase-{prior}"
            nav=f"[Parent {prior}]({plink})"+(" · Follow "+" / ".join(f"[{n}](#phase-{n})" for n in children) if children else "")
            body=[f"## Phase {phase}","",s["question"],"",nav,"",f"**Conclusion** · {conclusion} Compound answer **{verdict}**.","",
                  "| Check | Decision | Value | Support | Evidence |","| --- | --- | ---: | ---: | --- |"]
            for c in checks:
                val=number(c.value)
                ckrows.append(dict(phase=phase,check=c.name,status=c.status,value=val,support=c.support,evidence=c.evidence))
                body.append(f"| {c.name} | {c.status} | {val or '—'} | {c.support} | {c.evidence} |")
            body+=["","| Perspective | Question | Answer |","| --- | --- | --- |"]
            for tag,q,a in qa:
                qarows.append(dict(phase=phase,perspective=tag,question=q,answer=a))
                body.append(f"| {tag} | {q} | {a} |")
            body+=["",f"Decision code {integer}. UAD sphere ({x}, {y}, {z}).",""]
            if o.phase==phase:print("\n".join(body));return
            pages[page].append("\n".join(body))
    out=o.output;out.mkdir(exist_ok=True,parents=True);browse=out/"browse";browse.mkdir(exist_ok=True)
    if (out/"taste.tsv.gz").resolve()!=o.taste.resolve():(out/"taste.tsv.gz").write_bytes(o.taste.read_bytes())
    for page,items in pages.items():(browse/(page+".md")).write_text("# Ion hydration and experience · individual phases\n\n"+"\n".join(items))
    for name,values in (("series",rows),("checks",ckrows),("perspectives",qarows)):write(out/(name+".tsv.gz"),values)
    totals=[]
    for field,keys in (("all",["all"]),("domain",NAMES),("slot",SLOTS)):
        for key in keys:
            group=[r for r in rows if field=="all" or r[field]==key]
            c=Counter(r["summary"] for r in group);v=Counter(r["compound"] for r in group)
            totals.append(dict(group=field,key=key,phases=len(group),**{s:c[s] for s in ("four_pass","four_fail","mixed","incomplete")},
                               **{s:v[s] for s in ("yes","no","undetermined")}))
    write(out/"summary.tsv",totals);(out/"headline.json").write_text(json.dumps(headline(data),indent=2)+"\n")
    ix=["# Browse phases 26173–29172","","Every question has four scored checks, an individual conclusion, eight perspectives and reversible decision codes.","",
        "[Can the existing measurements identify the link?](browse/phases_26173.md#phase-26173) · [Paired human D8 versus D1 ratings](browse/phases_26223.md#phase-26223)","","| Setting | Ranges |","| --- | --- |"]
    for d,n in NAMES.items():
        relevant=[r for r in rows if r["domain"]==d];links=[]
        for page in dict.fromkeys(mapping[r["phase"]] for r in relevant):
            subset=[r["phase"] for r in relevant if mapping[r["phase"]]==page]
            links.append(f"[{subset[0]}–{subset[-1]}](browse/{page}.md#phase-{subset[0]})")
        ix.append(f"| {n} | "+", ".join(links)+" |")
    (out/"README.md").write_text("\n".join(ix)+"\n")
    write(out/"design_sensitivity.tsv",design_sensitivity())
    files=sorted(p for p in out.rglob("*") if p.is_file() and p.name!="SHA256SUMS")
    (out/"SHA256SUMS").write_text("".join(hashlib.sha256(p.read_bytes()).hexdigest()+"  "+str(p.relative_to(out))+"\n" for p in files))
    print(totals[0],dict(Counter(r["status"] for r in ckrows)))


if __name__=="__main__":main()
