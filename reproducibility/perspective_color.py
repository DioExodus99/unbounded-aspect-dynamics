"""Read the color-wheel and clarity tasks of Skóra et al., OSF 5r4cx."""
from zipfile import ZipFile
import numpy as np
import pandas as pd
from perspective_stats import checked

FILES = {
    1:("data1.zip","6dcf9c9f020291e00cadbd63927576c58ddedbd530bcbb9318fe1f8e6b3e7ad8"),
    2:("data2.zip","eb4af4cb7cf0f15ec02ab0806620e84be394dcc752078c11d15139b04f515d52"),
    3:("data.zip","bc534f9c2aca2b859c977b3129a1e62425fd7d148d98a51a7c41e5ba6e05e537")}
NAMES2 = "date ID trial setsize encoding prime1 prime2 prime3 prime4 prime5 prime6 targetPos corrRespAngle response RT".split()
NAMES3 = "date ID block trial setsize prime1 prime2 prime3 prime4 prime5 position1 position2 position3 position4 position5 target corrRespAngle response error RT startAngle task".split()


def color(root, experiment=1):
    parts = []
    with ZipFile(checked(root,*FILES[experiment])) as z:
        for member in sorted(z.namelist()):
            if member.startswith("__") or not member.endswith(".dat"):
                continue
            with z.open(member) as f:
                names = {1:None,2:NAMES2,3:NAMES3}[experiment]
                part = pd.read_csv(f,sep=r"\s+",names=names)
                if len(part):
                    parts.append(part)
    d = pd.concat(parts,ignore_index=True).rename(columns={"ID":"person"})
    if experiment==2:
        d["task"]="visibility"
    for k in ("person","response","setsize","corrRespAngle","target","targetPos","session","encoding"):
        if k in d:
            d[k] = pd.to_numeric(d[k],errors="raise")
    d["error_deg"] = abs((d.response-d.corrRespAngle+180)%360-180)
    return d
