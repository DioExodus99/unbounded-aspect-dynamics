"""Held-out angle and sector forecasts on two published preparations."""
from pathlib import Path

import numpy as np
from openpyxl import load_workbook

SOURCES = Path(__file__).resolve().parent / "sources"
FILES = [
    ("worm", "elife-100424-fig2-data1-v1.xlsx", "Figure 2-figure supplement 1A", (2, 3, 4)),
    ("worm", "elife-100424-fig3-data1-v1.xlsx", "Figure 3B", (3, 4)),
    ("culture", "elife-34593-fig7-data2-v1.xlsx", "Sheet1", (2, 3)),
]


def read_data():
    data = []
    for study, filename, tab, columns in FILES:
        book = load_workbook(SOURCES / filename, read_only=True, data_only=True)
        sheet = list(book[tab].values)
        for col in columns:
            group = sheet[1][col-1]
            for row, record in enumerate(sheet[2:], 3):
                angle = record[col-1]
                if not isinstance(angle, (int, float)):
                    continue
                if study == "culture" and not isinstance(record[0], int):
                    continue
                data.append(dict(study=study, workbook=filename, sheet=tab, row=row,
                                 column=col, group=group, angle_deg=float(angle),
                                 experiment=record[0] if study == "culture" else None))
        book.close()
    assert [sum(x["study"] == k for x in data) for k in ("worm", "culture")] == [136, 8]
    return data


def wrap(deg):
    return (np.asarray(deg) + 180) % 360 - 180


def dne(a, b):
    radius2 = a*a + b*b
    return np.stack((2*a, 2*b, radius2-1), axis=-1) / (1+radius2)[..., None]


def direction(x, origin=0):
    local = wrap(x-origin)
    a, b = np.cos(np.deg2rad(local)), np.sin(np.deg2rad(local))
    mean = dne(a, b).mean(axis=0)
    concentration = np.linalg.norm(mean[:2])
    if concentration < 1e-12:
        raise ValueError("Direction undefined at zero resultant")
    flat = wrap(local.mean()+origin)
    sphere = wrap(np.rad2deg(np.arctan2(mean[1], mean[0]))+origin)
    vector = wrap(np.rad2deg(np.angle(np.mean(np.exp(1j*np.deg2rad(local)))))+origin)
    return flat, sphere, vector, concentration


def sectors(angles):
    indices = (np.floor((np.asarray(angles)+45)/90).astype(int)) % 4
    return np.bincount(indices, minlength=4) / len(indices)


def empirical():
    data = read_data()
    scores, rotation = [], []
    for index, obs in enumerate(data):
        train = [r for j, r in enumerate(data) if j != index and r["study"] == obs["study"]
                 and (obs["study"] == "worm" or r["experiment"] != obs["experiment"])]
        within = np.array([r["angle_deg"] for r in train if r["group"] == obs["group"]])
        other = [r["angle_deg"] for r in train if r["group"] != obs["group"]]
        flat, sphere, vector, strength = direction(within)
        actual = obs["angle_deg"]
        p, q = sectors(within), sectors(other)
        mix = (p+q)/2
        root = (np.sqrt(p)+np.sqrt(q))/2
        spherical_mix = root**2 / (root @ root)
        target = sectors([actual])
        scores.append(dict(phase=5555+index, **obs, within_n=len(within), other_n=len(other),
                           ordinary_prediction=flat, sphere_prediction=sphere, vector_prediction=vector,
                           ordinary_error=abs(wrap(actual-flat)), sphere_error=abs(wrap(actual-sphere)),
                           vector_error=abs(wrap(actual-vector)), resultant=strength,
                           ordinary_brier=sum((mix-target)**2),
                           sphere_brier=sum((spherical_mix-target)**2),
                           **{f"ordinary_p{i}": z for i,z in enumerate(mix)},
                           **{f"sphere_p{i}": z for i,z in enumerate(spherical_mix)}))
    for group in dict.fromkeys(x["group"] for x in data if x["study"] == "worm"):
        x = np.array([r["angle_deg"] for r in data if r["group"] == group])
        for origin in range(0, 360, 15):
            pred = np.array([direction(np.delete(x,i),origin)[:3] for i in range(len(x))])
            err = abs(wrap(x[:,None]-pred))
            rotation.append(dict(phase=5699+len(rotation),group=group,n=len(x),origin=origin,
                                 ordinary_mae=err[:,0].mean(),sphere_mae=err[:,1].mean(),
                                 vector_mae=err[:,2].mean(),max_vector_gap=abs(wrap(pred[:,1]-pred[:,2])).max()))
    return scores, rotation
