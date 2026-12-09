"""Run every registered test, or print the card for exactly one phase."""
import argparse
import csv
import gzip
import hashlib
import io
import json
import zipfile
from collections import Counter, defaultdict
from pathlib import Path

from catalog import DOMAINS, TEST_NAMES, manifest
from panels import ROOT, build
from scoring import score


def tsv(data, fields):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=fields, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    writer.writerows(data)
    return buf.getvalue().encode()


def load_ledger(path):
    panels = {}
    with gzip.open(path,"rt") as f:
        for r in csv.DictReader(f,delimiter="\t"):
            panels.setdefault(r["domain"],[]).append((r["case"],r["split"],tuple(map(int,r["clues"])),tuple(map(int,r["outcomes"]))))
    return panels


CHANGES = {
    "rate":"The event fraction must be strictly higher with the clue.",
    "joint":"The both-clues fraction must strictly exceed each single-clue fraction.",
    "reversal":"The first clue must switch the sign of its event-rate difference across the second clue's two levels.",
    "necessary":"One event recorded without the clue defeats necessity.",
    "sufficient":"One occurrence of the clue without the event defeats sufficiency.",
    "resolve":"Fix the other four clues. A supported mixed group must split into two pure groups with opposite outcomes.",
    "geometry":"The sphere midpoint must have lower evaluation Brier error by more than the registered tolerance.",
}

def card(t, result, ncal, neval):
    d, kind = DOMAINS[t["domain"]],t["kind"]
    readings = [d.clues[t["a"]]]
    if t["b"] is not None:
        readings.append(d.clues[t["b"]])
    witness = f" Case ID `{result['witness']}`." if result["witness"] else ""
    answerability = ("The panel lacks the required support." if result["decision"]=="insufficient" else
                     "Yes. The registered rule gives a " + result["decision"] + " decision on these cases.")
    return f"""# Phase {t['phase']} · {TEST_NAMES[kind]}

**{t['question']}**

**Decision in this evaluation** · {result['decision']}

| Perspective | Question and answer |
| --- | --- |
| Who | Who or what supplied the cases? {d.name}. |
| What | What was scored? {d.targets[t['target']]}. |
| Where | Where are the original inputs or generator? `{d.source}`. |
| Why | Why was this the decision? {result['evidence']}{witness} |
| When | When were cases assigned or measured? {d.split} |
| How | How was this tested? {TEST_NAMES[kind]}, using {', plus '.join(readings)}. {ncal} calibration and {neval} evaluation cases in the panel. |
| If | If the proposition holds, what must be observed? {CHANGES[kind]} |
| Can | Can this panel decide the registered comparison? {answerability} |

Replay with `python reproducibility/distinct_questions/run.py --phase {t['phase']}` from the repository root.
"""


def validate_panel(name, rows):
    assert len({r[0] for r in rows}) == len(rows), name
    assert {r[1] for r in rows} == {"cal", "eval"}
    vectors = list(zip(*(r[2]+r[3] for r in rows)))
    assert len(vectors)==7 and all(set(v)<={0,1} for v in vectors)
    findings = []
    for i,v in enumerate(vectors):
        if len(set(v))==1:
            findings.append(f"column {i} constant")
        for j,w in enumerate(vectors[:i]):
            if v==w or all(a!=b for a,b in zip(v,w)):
                findings.append(f"columns {j},{i} " + ("identical" if v==w else "complementary"))
    return findings


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output",type=Path,default=ROOT/"results/distinct_questions")
    p.add_argument("--source-cache",type=Path,help="Rebuild original panels, with the pinned OpenNeuro files in this directory (download if missing).")
    p.add_argument("--phase",type=int, choices=range(19173,20173),metavar="19173..20172")
    args = p.parse_args()
    frozen = Path(__file__).with_name("registered_questions.tsv")
    tests = manifest()
    assert frozen.read_bytes()==tsv(tests,tests[0].keys())
    selected = [t for t in tests if args.phase is None or t["phase"]==args.phase]
    published = ROOT/"results/distinct_questions"
    cache_mode = args.source_cache is not None
    panels = {} if cache_mode else load_ledger(published/"case_ledger.tsv.gz")
    info = {} if cache_mode else json.loads((published/"panels.json").read_text())
    records, case_rows, cards = [], [], []
    for name in dict.fromkeys(t["domain"] for t in selected):
        if cache_mode:
            rows, thresholds = build(name,args.source_cache)
        else:
            rows, thresholds = panels[name], info[name]["thresholds"]
        findings = validate_panel(name,rows)
        ncal = sum(r[1]=="cal" for r in rows)
        neval = len(rows)-ncal
        info[name] = dict(thresholds=thresholds, calibration=ncal, evaluation=neval, column_audit=findings,
                          evaluation_events=[sum(r[3][j] for r in rows if r[1]=="eval") for j in (0,1)])
        for key,split,x,y in rows:
            case_rows.append(dict(domain=name,case=key,split=split,clues="".join(map(str,x)),outcomes="".join(map(str,y))))
        for t in (t for t in selected if t["domain"]==name):
            result = score(t,rows)
            body = card(t,result,ncal,neval)
            if args.phase is not None:
                print(body,end="")
                return
            records.append({**t, "calibration":ncal,"evaluation":neval, **result})
            cards.append((t["phase"],body))

    out = args.output
    out.mkdir(parents=True,exist_ok=True)
    (out/"tests.tsv").write_bytes(tsv(records,records[0].keys()))
    cells = defaultdict(lambda: [0, 0, 0])
    for r in case_rows:
        counts = cells[r["domain"], r["split"], r["clues"]]
        counts[0] += 1
        for y in (0,1):
            counts[y+1] += int(r["outcomes"][y])
    packed = [dict(domain=d, split=s, clues=x, count=n, events0=h, events1=k)
              for (d,s,x),(n,h,k) in sorted(cells.items())]
    (out/"compressed_cells.tsv").write_bytes(tsv(packed,packed[0].keys()))
    ledger = tsv(case_rows,case_rows[0].keys())
    with (out/"case_ledger.tsv.gz").open("wb") as stream:
        with gzip.GzipFile(filename="",mode="wb",fileobj=stream,mtime=0,compresslevel=9) as gz:
            gz.write(ledger)
    (out/"panels.json").write_text(json.dumps(info,indent=2,sort_keys=True)+"\n")
    for field in ("domain","kind"):
        summary = []
        for value in dict.fromkeys(r[field] for r in records):
            counts = Counter(r["decision"] for r in records if r[field]==value)
            summary.append({field:value, **{s:counts[s] for s in ("yes","no","tie","insufficient")}})
        (out/f"{field}_summary.tsv").write_bytes(tsv(summary,summary[0].keys()))
    with zipfile.ZipFile(out/"phase_cards.zip","w") as archive:
        for phase,body in cards:
            file = zipfile.ZipInfo(f"phase_{phase}.md")
            file.compress_type = zipfile.ZIP_DEFLATED
            file.create_system = 3
            file.external_attr = 0o644 << 16
            archive.writestr(file,body)
    page_dir = out/"by_domain"
    page_dir.mkdir(exist_ok=True)
    page_names = []
    for domain, d in DOMAINS.items():
        title = [f"# {d.name}", "", d.split, "",
                 "Each heading links to an individual result. Counts in paired-clue cells follow the clue order in the question. An event count is written as events/cases.", ""]
        for r in (r for r in records if r["domain"]==domain):
            title += [f"## Phase {r['phase']}", "", r["question"], "",
                      f"**{r['decision'].capitalize()}** · {r['evidence']}" + (f" Example case `{r['witness']}`." if r["witness"] else ""), ""]
        (page_dir/f"{domain}.md").write_text("\n".join(title))
        page_names.append(f"by_domain/{domain}.md")
    names = ["tests.tsv","compressed_cells.tsv","case_ledger.tsv.gz","panels.json","domain_summary.tsv","kind_summary.tsv","phase_cards.zip"] + page_names
    (out/"SHA256SUMS").write_text("".join(hashlib.sha256((out/n).read_bytes()).hexdigest()+"  "+n+"\n" for n in names))
    print(f"{len(records)} phases, {len(case_rows)} case rows. {dict(Counter(r['decision'] for r in records))}")


if __name__ == "__main__":
    main()
