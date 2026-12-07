"""Does a timing effect survive equal stated expectations?."""
import numpy as np
from perspective_body import hands
from perspective_stats import mean
from perspective_stats import run


def compute(root):
    d=hands(root).dropna(subset=["expected"])
    return {"Ownership timing effect when stated expectations are equal":mean(d.loc[d.expected==0,"change3"]),
            "Ownership timing effect when synchrony expected stronger":mean(d.loc[d.expected>0,"change3"]),
            "Ownership timing effect when asynchrony expected stronger":mean(d.loc[d.expected<0,"change3"])}


if __name__ == "__main__":
    run(compute)
