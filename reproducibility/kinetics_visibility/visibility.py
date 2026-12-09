"""Independent public event-table audits and participant-held-out forecasts."""
import csv
import hashlib
import math
import re
import statistics
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

COMMITS = {"ds006171": "6e95574c171bed376b9e1c0c1507a7bd556a787c",
           "ds005273": "b77f33dbfd9bcc9612d38bbc0a2abe49cc917f7b"}
CUES = {98: "absent", 99: "absent", 101: "match", 102: "match",
        113: "match", 114: "match", 111: "mismatch", 112: "mismatch",
        103: "mismatch", 104: "mismatch"}


def sources(root, study, fetch=False):
    repo = root/study
    if fetch and not repo.exists():
        subprocess.run(["git", "clone", "--filter=blob:none", "--no-checkout",
                        "https://github.com/OpenNeuroDatasets/"+study+".git", str(repo)], check=True)
    revision = COMMITS[study]
    paths = subprocess.check_output(["git","-C",str(repo),"ls-tree","-r","--name-only",revision],text=True)
    selected = []
    for path in paths.splitlines():
        m = re.fullmatch(r"sub-(\d+)/eeg/sub-\1_task-(noninformative|1)_events.tsv", path)
        if not m:
            continue
        who = int(m[1])
        if ((study == "ds006171" and m[2] == "noninformative" and 1 <= who <= 24) or
            (study == "ds005273" and m[2] == "1" and 10 <= who <= 32 and who not in {11,17,24,26})):
            selected.append((who,path))
    if not selected:
        raise ValueError("No development files in "+study)
    if fetch:
        subprocess.run(["git","-C",str(repo),"checkout",revision,"--",*[p for _,p in selected]],check=True)
    for who, relative in selected:
        path = repo/relative
        blob = hashlib.sha1()
        contents = path.read_bytes()
        blob.update(f"blob {len(contents)}\0".encode()+contents)
        expected = subprocess.check_output(["git","-C",str(repo),"rev-parse",revision+":"+relative],text=True).strip()
        if blob.hexdigest() != expected:
            raise ValueError("Snapshot mismatch in "+relative)
        yield who,path,dict(study=study,revision=revision,path=relative,sha256=hashlib.sha256(contents).hexdigest())


def capilla(rows):
    trials = defaultdict(list)
    for row in rows:
        trials[int(row["trial_number"])].append(row)
    for trial, events in trials.items():
        targets = [r for r in events if int(r["trial_type"]) in CUES]
        if len(targets) != 1:
            continue
        source = targets[0]
        design = int(source["trial_type"])
        value = source["subjective_r"]
        label = int(float(value)) if float(value) in (0,1) else None
        markers = [int(r["trial_type"]) for r in events if int(r["trial_type"]) in (124,125)]
        marker = int(markers[0] == 124) if len(markers) == 1 else None
        if label is None:
            audit = "marker_only" if marker is not None else "both_missing_or_ambiguous"
        elif marker is None:
            audit = "field_only_or_ambiguous_marker"
        else:
            audit = "agree" if label == marker else "disagree"
        yield trial,CUES[design],label,audit,design,",".join(map(str,markers))


def rodriguez(rows):
    markers = []
    for row in rows:
        m = re.fullmatch(r"Stimulus/S\s*(\d+)", row["trial_type"])
        if m:
            markers.append(int(m[1]))
    starts = [i for i,code in enumerate(markers) if code == 10]
    for trial,(a,b) in enumerate(zip(starts,starts[1:]+[len(markers)]),1):
        codes = markers[a+1:b]
        presence = [c for c in codes if c in (76,77)]
        if 71 not in codes or 70 in codes or len(presence) != 1:
            continue
        design = presence[0]
        outcomes = [c for c in codes if c in (55,56,57,58,59)]
        label = None
        if len(outcomes) != 1:
            audit = "multiple" if outcomes else "missing"
        elif outcomes[0] == 58:
            audit = "code58"
        else:
            label = int(outcomes[0] in (55,57))
            audit = "agree" if (outcomes[0] in (55,59)) == (design==76) else "disagree"
        yield trial,"present" if design==76 else "absent",label,audit,design,",".join(map(str,outcomes))


def build(root, fetch):
    trials, manifest = [], []
    for study in COMMITS:
        for who,path,entry in sources(root,study,fetch):
            manifest.append(entry)
            with path.open(encoding="utf-8-sig") as f:
                parser = capilla if study=="ds006171" else rodriguez
                for trial,condition,label,audit,design,marker in parser(csv.DictReader(f,delimiter="\t")):
                    trials.append(dict(study=study, who=who, trial=trial, condition=condition, label=label,
                                       audit=audit, design_code=design, outcome_markers=marker))
    return trials,manifest


def select(pool):
    grouped = defaultdict(list)
    for row in pool:
        key = f"{row['study']}/{row['who']}/{row['trial']}"
        grouped[row["who"]].append((hashlib.sha256(key.encode()).digest(),row))
    ranked = [sorted(grouped[who],key=lambda pair:pair[0]) for who in sorted(grouped)]
    return [cohort[i][1] for i in range(max(map(len,ranked))) for cohort in ranked if i<len(cohort)][:250]


def forecast(trials):
    output, summaries = [], []
    for study in COMMITS:
        pool = [r for r in trials if r["study"]==study]
        counts = defaultdict(Counter)
        audits = defaultdict(Counter)
        participants = sorted({r["who"] for r in pool})
        for r in pool:
            who,cond,y = r["who"],r["condition"],r["label"]
            audits[who][r["audit"]] += 1
            if y is not None:
                for key in ((who,cond),(who,"all")):
                    counts[key]["seen"] += y
                    counts[key]["valid"] += 1
        for who in participants:
            summaries.append(dict(study=study,who=who,eligible=sum(audits[who].values()),
                                  valid=counts[who,"all"]["valid"],seen=counts[who,"all"]["seen"],**audits[who]))
        for selected in select(pool):
            r = selected.copy()
            for cond, name in ((r["condition"],"ordinary"),("all","baseline")):
                train = [counts[who,cond] for who in participants if who!=r["who"] and counts[who,cond]["valid"]]
                probs = [(c["seen"]+.5)/(c["valid"]+1) for c in train]
                r[name] = statistics.mean(probs)
                if name=="ordinary":
                    r["training_people"] = len(probs)
                    r["sphere"] = math.sin(statistics.mean(math.asin(math.sqrt(p)) for p in probs))**2
            for name in ("ordinary","sphere","baseline"):
                r[name+"_brier"] = None if r["label"] is None else (r[name]-r["label"])**2
            r["phase"] = 16659 + len(output)
            output.append(r)
    return output,summaries
