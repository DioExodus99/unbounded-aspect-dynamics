"""Independent arithmetic and archive checks using only the Python standard library."""
import csv
import gzip
import hashlib
import math
import statistics
import sys
from collections import Counter
from pathlib import Path

folder = Path(sys.argv[1])


def table(name):
    with (folder/name).open() as f:
        return list(csv.DictReader(f,delimiter="\t"))


for line in (folder/"SHA256SUMS").read_text().splitlines():
    digest, name = line.split("  ")
    assert hashlib.sha256((folder/name).read_bytes()).hexdigest() == digest
phases = table("phases.tsv")
assert [int(r["phase"]) for r in phases] == list(range(16159,17159))
with gzip.open(folder/"questions.tsv.gz","rt") as f:
    qa = list(csv.DictReader(f,delimiter="\t"))
assert len(qa)==7000
assert Counter((r["phase"],r["perspective"]) for r in qa) == Counter(
    (r["phase"],word) for r in phases for word in ("Who","What","Where","Why","When","How","If"))

for r in table("published_rate_clocks.tsv"):
    df,ds,sd,sc,cs = (float(r[k]) for k in ("D_F","D_S","S_D","S_C","C_S"))
    # Expected time to reach D from S, counting C excursions, followed by time to reach F.
    s_to_d = (1+sc/cs)/sd
    d_to_f = (1+ds*s_to_d)/df
    assert math.isclose(d_to_f,float(r["D_to_F_ns"]),rel_tol=1e-10)
    assert math.isclose(s_to_d+d_to_f,float(r["S_to_F_ns"]),rel_tol=1e-10)
    for key,value in (("S_exit_ns",1/(sd+sc)),("D_exit_ns",1/(df+ds)),("C_exit_ns",1/cs)):
        assert math.isclose(float(r[key]),value,rel_tol=1e-10)

for r in phases:
    x,y,z = (float(r[k]) for k in ("dne_x","dne_y","dne_z"))
    assert abs(x*x+y*y+z*z-1)<1e-10
    for name,value in (("dne_a",x/(1-z)),("dne_b",y/(1-z))):
        assert abs(float(r[name])-value)<1e-10
    if r["branch"]=="chemistry":
        count = [int(n) for n in r["survivors"].split(",")]
        assert len(count)==6 and count==sorted(count,reverse=True) and 0<=count[-1]<=count[0]<=256
        for method in ("sphere","ordinary"):
            tau = r[method+"_ns"]
            ok = bool(tau) and .5 <= float(tau)/float(r["model_mean_ns"]) <= 2
            assert int(r[method+"_success"])==ok
    else:
        for method in ("baseline","sphere","ordinary"):
            if r["label"]:
                assert math.isclose(float(r[method+"_brier"]),(float(r[method])-int(r["label"]))**2,
                                    rel_tol=1e-9,abs_tol=1e-11)
            else:
                assert r[method+"_brier"]==""

for summary in table("visibility_summary.tsv"):
    group = [r for r in phases if r["study"]==summary["study"] and
             (summary["condition"]=="all" or summary["condition"]==r["condition"])]
    assert len(group)==int(summary["selected"])
    for method in ("ordinary","sphere","baseline"):
        score = statistics.mean(float(r[method+"_brier"]) for r in group if r["label"])
        assert math.isclose(score,float(summary[method+"_brier"]),rel_tol=1e-10)
print("Verified 1,000 phase records, 7,000 questions, checksums, geometric inverses, mean lifetimes and behavioral scores.")
