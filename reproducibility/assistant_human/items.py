"""Construct the five deterministic item samples. No responses are fitted."""
import csv
import hashlib
import json
from collections import defaultdict
from pathlib import Path

import numpy as np


def rows(path, delimiter=","):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.reader(stream, delimiter=delimiter))


def dictionaries(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def digest(tag, value):
    return hashlib.sha256(f"UAD-353-652-v1|{tag}|{value}".encode()).hexdigest()


def sample(tag, population, size):
    return sorted(population, key=lambda key: digest(tag, key))[:size]


def canonical(row):
    _, left, right = row["choices"].split("|")[0].split(";")
    terms = {left: "A", right: "C"}
    def statement(value):
        if value == "NVC":
            return value
        quant, first, last = value.split(";")
        return {"All":"A", "Some":"I", "No":"E", "Some not":"O"}[quant] + terms.get(first, "B") + terms.get(last, "B")
    return "/".join(map(statement, row["task"].split("/"))), statement(row["response"])


def load_sources(root):
    counts = np.load(root / "counts.npy", allow_pickle=False)
    # Oversample low-consensus images to make the comparison sensitive to disagreement.
    consensus = counts.max(axis=1) / counts.sum(axis=1)
    ordered = sorted(range(len(counts)), key=lambda i:(consensus[i], digest("tie", i)))
    visual = []
    for tag, pool in zip(("low","middle","upper"), (ordered[:1000], ordered[1000:5000], ordered[5000:])):
        visual.extend(sample(tag, pool, 20))
    visual = sample("visual-order", visual, 60)
    contexts = rows(root / "cloze.tsv", "\t")[1:]
    # First row was used to inspect the variable-width file format and excluded before sampling.
    cloze = {r[0]: r for r in contexts[1:]}
    logic = defaultdict(list)
    for row in dictionaries(root / "logic.csv"):
        task, answer = canonical(row)
        logic[task].append(answer)
    risks = dictionaries(root / "risk.csv")
    lotteries = json.loads((root / "risk.json").read_bytes())
    eligible = [i for i,r in enumerate(risks) if r["Feedback"]=="False" and r["Amb"]=="False"
                and r["Corr"]=="0" and all(len(lotteries[str(i)][k])<=2 for k in ("A","B"))
                and len({float(v) for k in ("A","B") for p,v in lotteries[str(i)][k] if p>0})>1]
    words = {r["word_english"]:r for r in dictionaries(root / "glasgow.csv")
             if r["word_english"].isalpha() and r["imagine_mean"] not in ("","NA","NaN")}
    keys = {"vision":visual, "cloze":sample("cloze",cloze,60), "logic":sample("logic",logic,60),
            "choice":sample("choice",eligible,60), "imagery":sample("imagery",words,60)}
    assert all(len(set(values))==60 for values in keys.values())
    return keys, (counts, cloze, logic, risks, lotteries, words)


def prompt_text(family, key, sources):
    if family != "choice":
        return str(key)
    def option(k):
        return ", ".join(f"{100*p:.4g}% of {v:g}" for p,v in sources[4][str(key)][k] if p>0)
    return "A: "+option("A")+" | B: "+option("B")


if __name__ == "__main__":
    import sys
    keys, sources = load_sources(Path(sys.argv[1]))
    number=353
    for family, group in keys.items():
        for key in group:
            print(number, family, prompt_text(family,key,sources),sep="\t")
            number+=1
