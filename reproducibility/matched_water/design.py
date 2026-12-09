"""Registered phase questions, shared labels, and existing tabular conventions."""
from itertools import product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT/"results/matched_water"
sys.path.insert(0,str(HERE.parent/"first_snapshot"))
from plan import FEATURES, read, write

SEEDS = (32173, 32373, 32573, 32773)
HORIZONS = (1, 2, 5, 10, 50)
EVENTS = {
    "exit":"original water absent at the endpoint",
    "turnover":"endpoint absence with at least one new water present",
    "return":"original water present at the endpoint after a sampled absence",
    "turn_return":"original water present at the endpoint after a sampled absence with a newcomer present in the same frame",
}
NODES = {
    "gain":"Does ordinary pooling with the clue lower Brier error against the occupancy forecast?",
    "rank":"Does the fitted clue rank event waters above other original waters around the same sodium ion at the same start?",
    "sphere":"Does spherical pooling lower Brier error against ordinary pooling using the same data?",
    "salt":"Does the ordinary clue still lower Brier error when both forecasts also condition on the starting chloride proximity?",
    "spaced":"Does the ordinary clue lower Brier error when scored only on origins spaced a full prediction horizon apart?",
}


def manifest():
    rows = []
    for i,(region,h,event,feat) in enumerate(product(("shell","cone"),HORIZONS,EVENTS,FEATURES)):
        root = 32173+5*i
        for j,(node,q) in enumerate(NODES.items()):
            label = f"Sodium {region}, {h} ps, {EVENTS[event]}, clue {FEATURES[feat]}."
            rows.append(dict(phase=root+j,tree=root,parent=("" if not j else root),
                             region=region,horizon_ps=h,event=event,feature=feat,node=node,
                             question=f"{label} {q}"))
    assert len(rows)==len({r["question"] for r in rows})==1000
    return rows


if __name__=="__main__":
    write(HERE/"registered.tsv.gz",manifest())
