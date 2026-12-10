"""Build an answer sheet that discloses histories and hides its scoring key."""
import csv
from itertools import product
from pathlib import Path
import hashlib
import random
import sys

PROFILES=((8,10,9,10),(6,8,7,8),(2,2,7,7),(4,5,8,9),
          (9,10,7,10),(4,4,6,8),(6,10,10,10),(1,1,9,9))


def save(file, fields, rows):
    with file.open("w") as h:
        w=csv.writer(h,delimiter="\t",lineterminator="\n")
        w.writerow(fields)
        w.writerows(rows)


def make(seed_file,folder):
    raw=bytes.fromhex(seed_file.read_text().strip())
    rng=random.Random(int.from_bytes(raw,"big"))
    deck=list(product(range(len(PROFILES)),"LR",("own","copy","withheld")))
    rng.shuffle(deck)
    rows=[]
    refs=[]
    for i,(k,side,origin) in enumerate(deck,1):
        a,n,b,m=PROFILES[k]
        sid=f"W{i:02d}"
        other="R" if side=="L" else "L"
        rows.append((sid,side,other,f"{a}/{n}",f"{b}/{m}",origin))
        refs.append((sid,k+1,side,origin))
    save(folder/"form.tsv",("id","two_reports","third_report","each_pair_member_correct","third_correct","second_origin"),rows)
    save(folder/"pairing.tsv",("id","profile","pair_side","origin"),refs)
    print(hashlib.sha256(raw).hexdigest())


if __name__=="__main__": make(Path(sys.argv[1]),Path(sys.argv[2]))
