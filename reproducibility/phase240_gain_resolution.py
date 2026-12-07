"""What size of two-site prediction benefit remains compatible with these EEG results?."""
from phase181_sedation_interaction import compute as state_result
from phase188_dream_product import compute as dream_result
from perspective_stats import run


def compute(root):
    out={}
    for name,res,key in [("state",state_result(root),"Gain from product beyond both main effects"),("dream detail",dream_result(root),"Interaction gain")]:
        lo,hi=res[key]["interval"]
        out[f"{name} descriptive upper limit on Brier gain"]=hi
        for margin in (.001,.005,.010):
            out[f"{name} whole descriptive interval within +/-{margin}"]=bool(lo>=-margin and hi<=margin)
    return out


if __name__ == "__main__":
    run(compute)
