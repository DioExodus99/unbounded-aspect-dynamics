"""Build the complete release or print the results of just one registered series."""
import argparse
import csv
import gzip
import hashlib
import io
from collections import Counter, defaultdict
from pathlib import Path

from series_plan import DOMAINS, FIELDS, HERE, METHODS, ROOT, load_source, rule_name, tests
from score import SCORERS, Split, decide

METHOD_NAMES={"enrichment":"Higher outcome rate", "compression":"What the two-clue rule preserves",
              "sphere":"Spherical versus ordinary pooling", "erasure":"Prediction when a clue goes missing",
              "overlap":"Identifying overlap from marginal counts"}
METRICS={"enrichment":"rule-present minus rule-absent event rate",
         "compression":"largest within-rule rate discrepancy",
         "sphere":"ordinary loss minus spherical loss", "erasure":"baseline Brier minus rule Brier",
         "overlap":"width of possible conditional-overlap fraction"}
CHECK_LABELS={
    "enrichment":["Calibration rate","Evaluation rate","Matched evaluation rate","Worst single-case removal"],
    "compression":["Calibration pattern gap","Evaluation pattern gap","Largest matched evaluation gap","Worst one-label flip"],
    "sphere":["Forward Brier loss","Forward log loss","Reverse Brier loss","Reverse log loss"],
    "erasure":["Both clues visible","First clue erased","Second clue erased","Worse erasure for each case"],
    "overlap":["Pooled calibration","Pooled evaluation","Five-clue calibration","Five-clue evaluation"]}
OUTCOMES=("four_pass","four_fail","mixed","incomplete")
LEADS={
    "enrichment":"The rule consistently marked a higher event rate",
    "compression":"The rule preserved the underlying pattern rates within ten percentage points",
    "sphere":"Spherical pooling improved on the ordinary midpoint across both losses and directions",
    "erasure":"The rule's forecast beat the baseline across all visibility conditions",
    "overlap":"The marginal counts located the conditional overlap within ten percentage points throughout"}
PERSPECTIVES={
    "enrichment":("How is direction tested?","Compare rule-positive and rule-negative rates across splits, matching and deletion.",
                  "If one case disappeared?","The deletion check gives the lowest possible remaining difference."),
    "compression":("How much information does merging patterns discard?","The largest merged-pair gap is measured in probability units.",
                   "If one recorded outcome were wrong?","The last check allows one target bit to flip."),
    "sphere":("How are the forecasts compared?","Use the same two rate estimates and evaluate each midpoint with Brier and log loss.",
              "If the transfer direction is reversed?","The last two checks reverse which split supplies the estimates."),
    "erasure":("How is a missing clue handled?","Average the original rule forecast over its calibration distribution given the surviving clue.",
               "If the more damaging clue goes missing?","The last check selects the higher loss for each evaluated case."),
    "overlap":("How is overlap bounded?","Count all joint outcomes consistent with the two marginal event counts in each permitted group.",
               "If five-clue counts are available?","The last two checks sum the narrower cellwise joint-count bounds.")}


def number(value):
    return "" if value is None else format(float(value),".15g")


def table(rows,fields):
    stream=io.StringIO()
    writer=csv.DictWriter(stream,fields,delimiter="\t",lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode()


def write_gzip(path,content):
    with path.open("wb") as disk:
        with gzip.GzipFile(filename="",fileobj=disk,mode="wb",mtime=0) as compressed:
            compressed.write(content)


def grouped_data(rows):
    groups=defaultdict(lambda:defaultdict(lambda:[0]*4))
    for r in rows:
        u,v=map(int,r["outcomes"])
        for target,(y,z) in enumerate(((u,v),(v,u))):
            counts=groups[r["domain"],target,r["split"]][r["clues"]]
            for i,val in enumerate((1,y,z,y*z)):
                counts[i]+=val
    return groups


def sentence(method,checks,summary):
    groups={status:[name for name,c in zip(CHECK_LABELS[method],checks) if c.status==status]
            for status in ("pass","fail","insufficient")}
    if summary=="four_pass":
        return LEADS[method]+" on these records. All four checks passed."
    if summary=="four_fail":
        return "All four checks failed the stated criterion on these records."
    parts=[]
    for status,label in (("pass","Passed"),("fail","Failed"),("insufficient","Too little support")):
        if groups[status]:
            parts.append(label+" — "+", ".join(groups[status])+".")
    return " ".join(parts)


def sphere_code(checks):
    digits=[{"fail":0,"pass":1,"insufficient":2}[c.status] for c in checks]
    i,j=3*digits[0]+digits[1],3*digits[2]+digits[3]
    u,v=i/8,j/8
    denom=1+u*u+v*v
    return dict(ordinary=9*i+j,X=number(2*u/denom),Y=number(2*v/denom),Z=number(1-2/denom))


def card(t,checks,verdict,conclusion):
    d=DOMAINS[t["domain"]]
    m=t["method"]
    h,h_a,f,f_a=PERSPECTIVES[m]
    labels=CHECK_LABELS[m]
    body=[f"## Phase {t['phase']}","",t["question"],"",f"**Conclusion.** {conclusion} Compound answer **{verdict}**.","",
          "| Check | Result | Score | Support | Observation |","| --- | --- | ---: | ---: | --- |"]
    body.extend(f"| {label} | {c.status} | {number(c.metric) or '—'} | {c.support} | {c.evidence} |" for label,c in zip(labels,checks))
    body.extend(["",f"**Who** supplied the observations? {d.name}. **What** was tested? {d.targets[t['target']]}. "
                 +f"**Where** can the source be traced? `{d.source}`. **Why** was this the decision? The four checks above use the registered criterion for {METRICS[m]}. "
                 +f"**When** were the records split? {d.split} {h.replace('How','**How**',1)} {h_a} {f.replace('If','**If**',1)} {f_a} "
                 +f"**Can** all four criteria be affirmed? {verdict.capitalize()}.",""])
    code=sphere_code(checks)
    body+= [f"The ordered check results have ordinary code {code['ordinary']} and UAD sphere coordinates "
            +f"({code['X']}, {code['Y']}, {code['Z']}).",""]
    return "\n".join(body)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,default=ROOT/"results/question_series")
    p.add_argument("--phase",type=int,choices=range(20173,23173),metavar="20173..23172")
    args=p.parse_args()
    cases=load_source()
    with gzip.open(HERE/"registered.tsv.gz","rt") as f:
        registered=list(csv.DictReader(f,delimiter="\t"))
    if args.phase is None:
        specs=tests(cases)
        assert table(registered,FIELDS)==table(specs,FIELDS)
    else:
        s=registered[args.phase-20173]
        specs=[{**s, **{k:int(s[k]) for k in ("a","b","target","phase")}}]
        assert specs[0]["phase"]==args.phase
        cases=[r for r in cases if r["domain"]==s["domain"]]
    base=grouped_data(cases)
    cache={}
    results,checklist,codes=[],[],[]
    pages=defaultdict(list)
    for t in specs:
        d,y,a,b,op,m=(t[k] for k in ("domain","target","a","b","rule","method"))
        key=(d,y,a,b,op)
        if key not in cache:
            cache[key]=[Split(base[d,y,part],a,b,op) for part in ("cal","eval")]
        checks=SCORERS[m](*cache[key])
        summary,verdict=decide(checks)
        text=sentence(m,checks,summary)
        body=card(t,checks,verdict,text)
        if args.phase:
            print(body)
            return
        pages[d,m].append(body)
        codes.append(dict(phase=t["phase"],**sphere_code(checks)))
        counts=Counter(c.status for c in checks)
        results.append(dict(**t,summary=summary,compound=verdict,passed=counts["pass"],failed=counts["fail"],
                            insufficient=counts["insufficient"],conclusion=text))
        for i,c in enumerate(checks):
            checklist.append(dict(phase=t["phase"],check=METHODS[m][1][i],result=c.status,
                                  metric=METRICS[m],value=number(c.metric),support=c.support,evidence=c.evidence))

    out=args.output
    out.mkdir(parents=True,exist_ok=True)
    docs=out/"browse"
    docs.mkdir(exist_ok=True)
    for (d,m),entries in pages.items():
        (docs/f"{d}_{m}.md").write_text(f"# {DOMAINS[d].name} · {METHOD_NAMES[m]}\n\n"
            +f"Every heading opens one four-test series. Score means {METRICS[m]}.\n\n"+"\n".join(entries))
    rule_counts=Counter(r["domain"] for r in results)
    index=["# Browse 3,000 questions and their conclusions","",
           "Each setting links to five collections. Each numbered heading contains the question, its four test results, the conclusion and the eight perspectives.","",
           "| Setting | Phases | "+" | ".join(METHOD_NAMES.values())+" |",
           "| --- | --- | "+" | ".join(["---"]*5)+" |"]
    first=20173
    for d,dom in DOMAINS.items():
        last=first+rule_counts[d]-1
        links=" | ".join(f"[{rule_counts[d]//5} questions](browse/{d}_{m}.md)" for m in METHODS)
        index.append(f"| {dom.name} | {first}–{last} | {links} |")
        first=last+1
    (out/"README.md").write_text("\n".join(index)+"\n")
    for file,rows in (("phases",results),("checks",checklist),("sphere_codes",codes)):
        write_gzip(out/f"{file}.tsv.gz",table(rows,rows[0].keys()))
    counts=[]
    for field,keys in (("all",["all"]),("method",list(METHODS)),("domain",list(DOMAINS))):
        for val in keys:
            group=[r for r in results if field=="all" or r[field]==val]
            totals=Counter(r["summary"] for r in group)
            joint=Counter(r["compound"] for r in group)
            counts.append(dict(group=field,value=val,phases=len(group),**{s:totals[s] for s in OUTCOMES},
                               **{s:joint[s] for s in ("yes","no","undetermined")},
                               **{s+"_checks":sum(r[s] for r in group) for s in ("passed","failed","insufficient")}))
    (out/"summary.tsv").write_bytes(table(counts,counts[0].keys()))
    files=[out/"README.md",out/"phases.tsv.gz",out/"checks.tsv.gz",out/"sphere_codes.tsv.gz",out/"summary.tsv",*sorted(docs.glob("*.md"))]
    (out/"SHA256SUMS").write_text("".join(hashlib.sha256(f.read_bytes()).hexdigest()+"  "+str(f.relative_to(out))+"\n" for f in files))
    print(counts[0])


if __name__=="__main__":
    main()
