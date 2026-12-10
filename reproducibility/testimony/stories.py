import csv
import hashlib
from itertools import product
from pathlib import Path
import random
import sys


def write(path, fields, rows):
    with path.open("w") as handle:
        w=csv.writer(handle, delimiter="\t", lineterminator="\n")
        w.writerow(fields)
        w.writerows(rows)


def make(seed, folder):
    raw=bytes.fromhex(seed.read_text().strip())
    rng=random.Random(int.from_bytes(raw,"big"))
    scenarios=list(product("LR","LR","LR",("old","new"),("trusted","unverified"),("M","T")))
    rng.shuffle(scenarios)
    public=[]
    key=[]
    for i,(start,world,claim,time,trust,who) in enumerate(scenarios,1):
        sid=f"S{i:02d}"
        public.append((sid,start,world,claim,time,trust,who))
        update=time=="new" and trust=="trusted"
        key.append((sid,*[claim if update and who==w else start for w in "MT"]))
    write(folder/"stories.tsv",("id","initial","actual","claim","stamp","source","heard"),public)
    write(folder/"key.tsv",("id","M","T"),key)
    print(hashlib.sha256(raw).hexdigest())


if __name__=="__main__":
    make(Path(sys.argv[1]),Path(sys.argv[2]))
