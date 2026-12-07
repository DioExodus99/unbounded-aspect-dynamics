"""Does the result hold within N2 without a stage contrast?."""
import numpy as np
from perspective_stats import mean,contrast
from action_dreams import dreams,within,across,BASE,BANDS,PRODUCT
from perspective_stats import run


def compute(root):
    z=dreams(root).query("study=='zhang' and stage==2")
    r=within(z,["eye_late_slow","eye_late_alpha"]+BANDS,products=PRODUCT)
    return {"N2 content reports":int(z.y.sum()),"N2 eligible reports":len(z),"Within-N2 held-out gain":mean(r.gain)}


if __name__ == "__main__":
    run(compute)
