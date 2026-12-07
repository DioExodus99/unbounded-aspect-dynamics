"""Does individual resistance to a competing voice predict the visual effect?."""
import numpy as np
from scipy.stats import spearmanr
from action_speech import FAMILY, rates, studies
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    out={}
    for e,d in studies(root):
        aud=rates(d,"A","ga",("b","p"));effect=rates(d,"AV","ga")-rates(d,"AV","ba")
        out[f"Talker {e} listeners"]=len(aud)
        out[f"Talker {e} ba+ga retention values observed"]=aud.nunique()
        out[f"Talker {e} ba+ga rank correlation"]=float(spearmanr(aud,effect).statistic) if aud.nunique()>1 else "undefined (constant retention)"
        secondary=rates(d,"A","da",("b","p"))
        out[f"Talker {e} ba+da secondary rank correlation"]=float(spearmanr(secondary,effect).statistic)
    return out


if __name__ == "__main__":
    run(compute)
