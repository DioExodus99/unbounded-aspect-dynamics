"""Write the 1,000 phase records, reading guide and SHA-256 commitment."""
import argparse
import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def groups(rows):
    grouped = defaultdict(list)
    for r in rows:
        grouped[int(r["phase"])].append(r)
    return grouped


def records(out):
    people = groups(read(out/"human_predictions.tsv"))
    for row in read(out/"human_outcomes.tsv"):
        n = int(row["phase"])
        forecasts = {r["model"]: [float(r[k]) for k in ("negative", "without_detail", "detail")] for r in people[n]}
        target = row["study"]
        outcome = None if row["outcome"] == "NA" else int(row["outcome"])
        title = f"Three-category forecast · {target.title()} awakening {n - (2454 if target == 'zhang' else 2762)}"
        detail = "The recorded category was missing." if outcome is None else f"The recorded category was {outcome}."
        desc = (f"{detail} The transferred flat mixture assigned {forecasts['flat_fit'][2]:.4f} probability "
                f"to recalled content. The square-root sphere mixture assigned {forecasts['mass_fit'][2]:.4f}.")
        yield n, "human", title, desc, dict(target=target, prior_phase=int(row["prior_phase"]), outcome=outcome,
                                            probabilities=forecasts)
    for n, block in groups(read(out/"memory.tsv")).items():
        r = block[0]
        counts = {f"{s['method']}_{s['width']}": [int(s[k]) for k in ("side", "joint", "pose")] for s in block}
        title = f"Pose retrieval · block {int(r['block'])+1}, load {r['load']}, {float(r['noise_fraction']):.1%} corruption"
        result = counts["bound_256"]
        desc = (f"With 256 bits the bound query recovered the exact pose in {result[2]}/256 worlds and the two "
                f"spatial judgments in {result[1]}/256. The unbound bag recovered {counts['bag_256'][2]}/256 exact poses.")
        yield n, "memory", title, desc, dict(block=int(r["block"]), load=int(r["load"]),
                                               noise=float(r["noise_fraction"]), worlds=256, counts=counts)
    for r in read(out/"attention.tsv"):
        n = int(r.pop("phase"))
        data = {k:(int(v) if k in ("seed","load","flips","selected","d0","d1") else float(v)) for k,v in r.items()}
        title = f"Public attention · seed {r['seed']}, {r['load']} keys, {r['flips']} flips, anchor {r['selected']}"
        desc = (f"A unit change at the selected value moved the output by {float(r['selected_weight']):.8f}. "
                f"The signed-vector logit was {r['selected_logit']}. The masked future value moved the output by {r['future']}.")
        yield n, "attention", title, desc, data
    for r in read(out/"spatial.tsv"):
        if r["group"] != "session":
            continue
        n = int(r.pop("phase"))
        title = f"Spatial perspective · scene {r['scene']}, {r['condition']}"
        desc = (f"The correct relative directions were {r['expected']}. The assistant answered {r['assistant']}. "
                f"Fixed world axes gave {r['fixed_world']}.")
        yield n, "assistant", title, desc, r
    check = json.loads((out/"controls.json").read_text())
    yield 3453, "algebra", "Equation identities and a common bit permutation", (
        "Both chart inverses recovered their inputs. A common permutation preserved all 2,048 tested Hamming distances. "
        "The three midpoint equations give different probabilities even when they share the same inputs."), check
    contrasts = read(out/"human_contrasts.tsv")
    transfer = {r["target"]: float(r["minus_flat"]) for r in contrasts if r["comparison"] == "mass_fit"}
    yield 3454, "synthesis", "What does an observer-specific computation establish?", (
        "Wider codes increased pose capacity at load 16. The square-root chart improved one human transfer and tied "
        "the other. The probes establish selective access and task-specific behavior. Subjective experience remains unresolved."), dict(
            fitted_brier_difference=transfer, promotion=all(v < -1e-12 for v in transfer.values()),
            hash_codewords=1048576, pose_decodes=786432, public_attention_cases=128,
            session=check["spatial"]["session"], measured_experience_in_artificial_system=False)


def digest(blob):
    return hashlib.sha256(blob).digest()


def root(lines):
    level = [digest(b"\x00"+line) for line in lines]
    widths = [len(level)]
    while len(level) > 1:
        if len(level) % 2:
            level.append(level[-1])
        level = [digest(b"\x01"+a+b) for a,b in zip(level[::2],level[1::2])]
        widths.append(len(level))
    return level[0].hex(), widths


def run(out, notes):
    notes.mkdir(parents=True, exist_ok=True)
    entries = list(records(out))
    assert [e[0] for e in entries] == list(range(2455,3455))
    lines = []
    manifest = []
    for start in range(0,1000,50):
        batch = entries[start:start+50]
        name = f"phases_{batch[0][0]}_{batch[-1][0]}.md"
        page = [f"# Phases {batch[0][0]}–{batch[-1][0]}", "",
                "[Research report](../REFINING_DNE_2455_3454.md) · [Machine-readable records](../../results/refine256/phase_records.jsonl)", ""]
        for n, family, title, desc, data in batch:
            page.extend([f"## Phase {n}", "", f"**{title}**", "", desc, ""])
            manifest.append((n, family, title, f"notes/refine256/{name}#phase-{n}"))
            entry = dict(phase=n, family=family, title=title, result=data)
            lines.append(json.dumps(entry, sort_keys=True, ensure_ascii=False, separators=(",",":"), allow_nan=False).encode())
        (notes/name).write_text("\n".join(page))
    with (out/"phase_manifest.tsv").open("w", newline="") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(("phase","family","title","path"))
        writer.writerows(manifest)
    (out/"phase_records.jsonl").write_bytes(b"\n".join(lines)+b"\n")
    h, widths = root(lines)
    changed = lines.copy()
    changed[0] = changed[0].replace(b'"phase":2455',b'"phase":2454')
    tampered = root(changed)[0]
    assert tampered != h
    (out/"merkle.json").write_text(json.dumps(dict(algorithm="SHA-256", root=h, level_widths=widths,
        leaves=1000, changed_first_phase_root=tampered), indent=2)+"\n")
    print(h)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("notes", type=Path)
    args = parser.parse_args()
    run(args.out,args.notes)
