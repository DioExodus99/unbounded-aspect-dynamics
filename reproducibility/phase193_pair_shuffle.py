"""Does breaking trial pairing remove the apparent interaction?."""
import numpy as np
from perspective_stats import mean,contrast
from action_dreams import dreams,within,across,BASE,BANDS,PRODUCT
from perspective_stats import run


def compute(root):
    z=dreams(root).query("study=='zhang'").copy()
    real=within(z,BASE+BANDS,products=PRODUCT).gain.mean()
    rng=np.random.default_rng(193)
    null=[]
    for rep in range(12):
        d=z.copy()
        d["Fp1_late_alpha"]=d.groupby(["person","stage","y"]).Fp1_late_alpha.transform(lambda x:rng.permutation(x))
        null.append(within(d,BASE+BANDS,products=PRODUCT).gain.mean())
    sz=z.groupby(["person","stage","y"]).person.transform("size")
    return {"Observed mean Brier gain":float(real),"Mean after conditional shuffle":float(np.mean(null)),"Minimum shuffled gain":float(min(null)),"Maximum shuffled gain":float(max(null)),"Fraction of rows in exchangeable cells of size two or more":float(sz.ge(2).mean())}


if __name__ == "__main__":
    run(compute)
