"""Load the retained Kiefer–Kammer sample and validate every scored interval response."""
import re
from zipfile import ZipFile

import numpy as np
import pandas as pd
from perspective_stats import checked


def fits(root):
    path=checked(root,"KieferKammer_ObjectiveSubjectiveAwareness.csv","070397e9e98bba19d39483dcd6ae3cd87df57e25122c26b691afa382ac4368a0")
    return pd.read_csv(path,sep=";").set_index("subject")


def trials(root):
    people=fits(root).index
    path=checked(root,"KieferKammer_ObjectiveSubjectiveAwareness_raw_data.zip","2295ac418d4f50c84dc2ceab673b1cbbe19516d83b4aa1902fd79dbbe8286a7d")
    rows=[]
    with ZipFile(path) as z:
        for name in sorted(z.namelist()):
            m=re.fullmatch(r"VP(\d+)_\d+_\d+_([acf])_d_([23])_.*\.txt",name)
            if not m or int(m[1]) not in people:
                continue
            trialtext=z.read(name).decode("latin-1").split("#\tSOA")[1].split("result:")[0]
            for line in trialtext.splitlines()[1:]:
                x=line.split("\t")
                if len(x)<8 or x[6] not in ("num_1","num_2"):
                    continue
                response=int(x[6][-1])
                assert int(x[7])==int(response==int(x[5]))
                rows.append((int(m[1]),m[2],int(m[3]),int(x[1]),int(x[5]),response,int(x[7]),int(x[8]) if len(x)>8 else np.nan))
    d=pd.DataFrame(rows,columns=["person","task","contrast","soa","target","response","correct","pas"])
    assert d.person.nunique()==len(people) and d.pas.dropna().isin([1,2,3,4]).all()
    return d
