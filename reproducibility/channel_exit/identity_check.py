"""Post-scoring sensitivity to repeated ion identities. Forecasts stay fixed."""
import argparse
from collections import Counter
from statistics import mean

from score import ROOT, table
from verify import read


def check(out):
    p=read(out/"predictions.tsv")
    local={(r["species"],r["frame"],r["atom_1based"]):r for r in read(out/"inputs"/"readings.tsv.gz")}
    phases={r["phase"]:r for r in read(out/"phases.tsv")}
    stats=[]
    for sp in ("Na","K"):
        for horizon in (0.5,2.):
            hs=[r for r in p if r["transfer"]=="within" and r["species"]==sp and float(phases[r["phase"]]["horizon_ns"])==horizon]
            exits=set()
            for r in hs:
                if int(r["outcome"]):
                    taken=int(local[sp,r["frame"],r["atom_1based"]]["exit_confirmation_delay"])
                    exits.add((r["atom_1based"],int(r["frame"])+taken))
            by_id=Counter(atom for atom,_ in exits)
            for atom in sorted({r["atom_1based"] for r in hs}):
                subset=[r for r in hs if r["atom_1based"]!=atom]
                def loss(model):return mean((float(r[model])-int(r["outcome"]))**2 for r in subset)
                stats.append(dict(species=sp,horizon_ns=horizon,omitted_atom_1based=atom,
                                  its_distinct_departures=by_id[atom],all_distinct_departures=len(exits),
                                  remaining_ion_rows=len(subset),position_brier=loss("position"),
                                  position_hydration_brier=loss("position_angle"),
                                  improvement=loss("position")-loss("position_angle")))
    table(out/"identity_sensitivity.tsv",stats)


if __name__=="__main__":
    from pathlib import Path
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,default=ROOT/"results"/"channel_exit")
    check(p.parse_args().out)
