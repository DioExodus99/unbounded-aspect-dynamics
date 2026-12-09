"""Extract only the analytical fields of the attributed public taste workbook."""
import argparse
import hashlib
import io
import math
import re
import urllib.request
import zipfile
from pathlib import Path
import openpyxl

from plan import OUT,write

SHA="1e86a4674524f4b67ad18dc223a9d2391b60202806546279dcc7e72d6a3130d5"
ZIP="https://data.mendeley.com/public-api/zip/b8w4vwgdnn/download/1"


def obtain():
    request = urllib.request.Request(ZIP, headers={
        "Accept": "*/*",
        "User-Agent": "UAD-research/1.0 (+https://github.com/DioExodus99/unbounded-aspect-dynamics)",
    })
    with urllib.request.urlopen(request, timeout=60) as response:
        with zipfile.ZipFile(io.BytesIO(response.read())) as archive:
            names=[s for s in archive.namelist() if s.endswith("/Rawdata.xlsx")]
            if len(names)!=1:raise ValueError("Unexpected archive inventory")
            return archive.read(names[0])


def extract(data):
    if hashlib.sha256(data).hexdigest()!=SHA:raise ValueError("Unexpected workbook")
    w=openpyxl.load_workbook(io.BytesIO(data),data_only=True,read_only=True)
    def members(name):
        return {int(r[0][1:]):r for r in w[name].values if isinstance(r[0],str) and re.fullmatch(r"A\d+",r[0])}
    scores=members("3.4 gLMS");thresholds=members("3.2 Recognition Threshold")
    assert set(scores)==set(thresholds)==set(range(1,69))
    out=[]
    for who,row in sorted(scores.items()):
        for b in range(8):
            for k in range(8):
                v=row[1+10*b+k];th=thresholds[who][13]
                def num(x):
                    return repr(float(x)) if isinstance(x,(int,float)) and math.isfinite(x) else ""
                out.append(dict(person=who,block=b,level=k+1,log_rating=num(v),control_rt_g_l=num(th)))
    w.close()
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--workbook",type=Path);p.add_argument("--output",type=Path,default=OUT/"taste.tsv.gz")
    a=p.parse_args();a.output.parent.mkdir(exist_ok=True,parents=True)
    write(a.output,extract(a.workbook.read_bytes() if a.workbook else obtain()))
