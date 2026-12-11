"""Check the accounting, independent draws, exact crossed-condition counts and audit links."""
import csv
import re
from collections import Counter
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/"results/question_audit"


def records(name):
    with (OUT/name).open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


counts = records("scored_counts.tsv")
assert [sum(int(r[k]) for r in counts) for k in ("total","yes","no","tie","unresolved")] == [13000,4118,8085,13,784]
questions = records("original_open_questions.tsv")
assert len({r["phase"] for r in questions}) == 784
assert Counter(r["descriptive_readout"] for r in questions) == {"criterion met":117,"criterion not met":407,"unknown":260}
fresh = records("lifetime_fresh_verdicts.tsv")
assert Counter(r["fresh_decision"] for r in fresh)=={"yes":48,"changed selection":11,"undetermined":7,"insufficient":4}
assert all(r["selection"]=="fixed" and r["checks_or_evidence"]=="pass,pass,pass,pass" for r in fresh if r["fresh_decision"]=="yes")
for name,ids,n in (("fresh",range(11,31),2000),("crossed",range(31,51),2400)):
    rows = records(f"lifetime_{name}_inputs.tsv")
    assert len(rows) == len({(r["draw"],r["system"],r["span"],r["condition"]) for r in rows}) == n
    assert {int(r['draw']) for r in rows} == set(ids)
    assert all((r["clues"][1]==r["clues"][4]=="1") == (r["condition"]=="mask_and_bias") for r in rows)
crossed = records("lifetime_crossed_verdicts.tsv")
assert len(crossed)==4 and {r["extended_decision"] for r in crossed}=={"no"}
for ix,r in enumerate(crossed):
    target = int(ix>=2)
    obs = Counter()
    hits = Counter()
    for item in rows:
        if int(item["draw"])%2:
            continue
        key = item["clues"][1]+item["clues"][4]
        obs[key] += 1
        hits[key] += int(item["outcomes"][target])
    cells = re.findall(r'(\d\d) = (\d+)/(\d+)',r['cells'])
    assert all((hits[k],obs[k])==(int(h),int(n)) for k,h,n in cells)
    v = {k:Fraction(hits[k],obs[k]) for k in obs}
    passed = v["11"]>max(v["10"],v["01"]) if ix%2==0 else (v["10"]-v["00"])*(v["11"]-v["01"])<0
    assert not passed
water = records("water_duration.tsv")
assert all(sum(int(x[k]) for x in water[:-1])==int(water[-1][k]) for k in list(water[-1])[1:])
assert all(int(r['start_end_inside'])>=int(r['any'])>=int(r['half_ps'])>=int(r['one_ps'])>=int(r['two_ps'])>=int(r['five_ps']) for r in water)
later = records("later_missing_checks.tsv")
assert len({r["phase"] for r in later})==815
assert sum("did not pass" in r["logical_implication"] for r in later)==100
assert sum("opposite directions" in r["logical_implication"] for r in later)==42
review = (OUT/"review_answers.md").read_text()
assert Counter(re.findall(r'\*\*\d+\.\d+ · (\w+)\.',review)) == {"Answered":13,"Partial":12,"Open":7}
for page in (OUT/"README.md", OUT/"review_answers.md", Path(__file__).with_name("README.md")):
    for link in re.findall(r'\]\(([^)]+)\)',page.read_text()):
        if not link.startswith(("https://","#")):
            assert (page.parent/link.split("#")[0]).exists(),(page,link)
print("Verified original decisions, fresh and crossed designs, water counts, later gaps and local report links.")
