"""Read the original temporal taste workbook and derive period-level measures."""
import hashlib
import io
from pathlib import Path
from urllib.request import Request, urlopen
from zipfile import ZipFile

import numpy as np
import pandas as pd

SHA256 = "446e267f41bbd794556db39026d3776c5757144ebbe6604e58a04d69b9bf9fe3"
URL = "https://data.mendeley.com/public-api/zip/3j6h7mrxnf/download/1"
ATTR = ("Salty", "Sweet", "Acid", "Lemon", "Basil", "Bitter", "Mint", "Licorice")
RECIPES = ("S02", "S08", "S11", "S14")
PROGRAMS = tuple(f"S{i:02d}" for i in range(1, 15)) + tuple(s + "_2" for s in RECIPES)
RULES = ("recalled any", "recalled moderate or strong", "recalled strong", "live dominant", "live applicable")
PATTERNS = ("beginning", "middle", "finish", "finish only", "beginning and finish")


def workbook(path=None):
    if path is None:
        req = Request(URL, headers={"User-Agent": "UAD-research/1.0", "Accept": "*/*"})
        with urlopen(req, timeout=90) as response, ZipFile(io.BytesIO(response.read())) as z:
            names = [n for n in z.namelist() if n.endswith("/data.xlsx")]
            assert len(names) == 1
            raw = z.read(names[0])
    else:
        raw = Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA256:
        raise ValueError("Workbook checksum mismatch")
    return pd.read_excel(io.BytesIO(raw), sheet_name=None)


def programs(sheet):
    rows = sheet[sheet.Stimulus.isin(PROGRAMS)].copy()
    # Only the five compounds physically delivered enter the prefix match.
    # The Mint distractor has a duplicated second 10 and a missing second 9.
    compounds = list(ATTR[:5])
    physical = rows[rows.Attribute.isin(compounds)]
    assert not physical.duplicated(["Stimulus", "Time", "Attribute"]).any()
    table = physical.pivot(index=["Stimulus", "Time"], columns="Attribute", values="Quantity")
    out = {s:table.loc[s, compounds].sort_index().to_numpy(float) for s in PROGRAMS}
    assert all(v.shape == (30, 5) and np.isfinite(v).all() for v in out.values())
    for s in RECIPES:
        assert np.array_equal(out[s], out[s + "_2"])
        assert np.max(out[s][:10,0]) == 0 and np.max(out[s][20:,0]) > 0
    return out


def recorded_live(block, dominant):
    times = block.Time.to_numpy(float)
    labels = block.Attribute.to_numpy()
    stop = times[-1]
    if stop <= 0 or times[0] != 0 or labels[-1] != "STOP" or sum(labels == "STOP") != 1:
        return None
    if not np.isfinite(times).all() or np.any(np.diff(times) < 0):
        return None
    edges = np.linspace(0, stop, 4)
    active = np.zeros(len(ATTR), dtype=int)
    areas = np.zeros((len(ATTR), 3))
    for start, end, label, score in zip(times[:-1], times[1:], labels[:-1], block.Score.to_numpy()[:-1]):
        if dominant:
            active.fill(0)
        active[ATTR.index(label)] = int(score)
        overlap = np.maximum(0, np.minimum(end, edges[1:]) - np.maximum(start, edges[:-1]))
        areas += active[:, None] * overlap
    return areas / (stop / 3)


def profiles(sheets):
    methods, exclusions = [], {}
    block = sheets["AEF-RATA"].dropna(subset=["Consumer"])
    for recipe, b in block.groupby(["Consumer","Stimulus"]):
        assert len(b) == 24 and not b.duplicated(["Period","Attribute"]).any()
    score = block.pivot(index=["Consumer","Stimulus"], columns=["Attribute","Period"], values="Score")
    ids = sorted(block.Consumer.unique())
    idx = pd.MultiIndex.from_product([ids, PROGRAMS])
    assert set(score.index) == set(idx)
    score = score.reindex(index=idx, columns=pd.MultiIndex.from_product([ATTR, ["A","E","F"]]))
    arr = score.fillna(0).to_numpy().reshape(len(ids), len(PROGRAMS), len(ATTR), 3)
    assert np.isin(arr, [0,1,2,3]).all()
    for cutoff in (1, 2, 3):
        methods.append((ids, (arr >= cutoff).astype(float)))
    for name in ("TDS", "TCATA"):
        live = sheets[name].dropna(subset=["Consumer"])
        ids = sorted(live.Consumer.unique())
        a = np.full((len(ids), len(PROGRAMS), len(ATTR), 3), np.nan)
        for (person, recipe), b in live.groupby(["Consumer", "Stimulus"]):
            occupancy = recorded_live(b, name=="TDS")
            if occupancy is not None:
                a[ids.index(person), PROGRAMS.index(recipe)] = occupancy >= .20 - 1e-12
        exclusions[name] = [f"{ids[i]}/{PROGRAMS[j]}" for i,j in np.argwhere(~np.isfinite(a[:,:,0,0]))]
        methods.append((ids, a))
    return methods, exclusions


def signatures(stages):
    a,e,f = stages.transpose(2,0,1)
    return np.stack((a,e,f,(1-a)*(1-e)*f,a*f), axis=-1)
