"""Does the face effect persist with the exact acoustic exemplar held fixed?."""
import numpy as np
from scipy.stats import spearmanr
from action_speech import FAMILY, rates, studies
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    out={}
    for e,d in studies(root):
        v=d[(d["mode"]=="AV")&(d["first"]=="ba")&d.second.isin(["ba","ga"])].copy()
        v["target"]=v.answer.isin(FAMILY)
        cells=v.groupby(["person","exemplar","second"]).target.mean().unstack().dropna()
        diff=cells.ga-cells.ba
        out[f"Talker {e} paired person-by-sound-token cells"]=len(cells)
        out[f"Talker {e} exemplar-matched ga-minus-ba effect"]=mean(diff.groupby(level="person").mean())
        out[f"Talker {e} distinct acoustic tokens"]=v.exemplar.nunique()
    return out


if __name__ == "__main__":
    run(compute)
