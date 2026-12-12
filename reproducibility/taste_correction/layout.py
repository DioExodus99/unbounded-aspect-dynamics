"""Synthetic order and line audit only. No allocation of people or concentrations."""
import csv
from collections import Counter
from pathlib import Path
import sys

# HH = high slot then high slot, not a physical dose. Ref, P+, P- need calibration.
PAIRS=[("HL","LH"),("HH","LL"),("HH","LH"),("HL","LL"),
       ("HH","HL"),("LH","LL"),("Ref","Ref"),("P+","P-")]
SLOTS=["mirror","both","start_H","start_L","finish_H","finish_L","identical","positive"]
BASE=[0,1,7,2,6,3,5,4]


def build():
    rows=[]
    for rotation in range(8):
        for version in range(4):
            for pos,base in enumerate(BASE):
                j=(base+rotation)%8
                a,b=PAIRS[j]
                left_first=(version+j+pos)%2==0
                left_on_1=(version//2+j+rotation)%2==0
                rows.append(dict(template=1+rotation*4+version,slot=pos+1,
                    comparison=SLOTS[j],A=a,B=b,first="A" if left_first else "B",
                    A_line=1 if left_on_1 else 2,B_line=2 if left_on_1 else 1))
    return rows


def audit(rows):
    assert len(rows)==256
    transitions=Counter()
    for r in range(1,33):
        order=[v["comparison"] for v in rows if int(v["template"])==r]
        assert sorted(order)==sorted(SLOTS)
        transitions.update(zip(order,order[1:]))
    assert len(transitions)==56 and set(transitions.values())=={4}
    for j,name in enumerate(SLOTS):
        subset=[v for v in rows if v["comparison"]==name]
        assert all((z["A"],z["B"])==PAIRS[j] and int(z["A_line"])+int(z["B_line"])==3 for z in subset)
        c=Counter((int(z["slot"]),z["first"],int(z["A_line"])) for z in subset)
        assert len(c)==32 and set(c.values())=={1}
    print("32 mock templates. Each ordered transition four times. Each position × order × A line once per pair.")


if __name__=="__main__":
    rows=build()
    audit(rows)
    with Path(sys.argv[1]).open("w") as f:
        w=csv.DictWriter(f,fieldnames=rows[0],delimiter="\t",lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
