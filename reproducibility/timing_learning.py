"""Read the author-deposited aggregate analysis output of Magnotti et al."""
from functools import lru_cache
import pandas as pd
from perspective_stats import checked


@lru_cache(maxsize=1)
def tables(root):
    file=checked(root,"derived_learning.html","28d4c34a178be03cc24a3369301a242ada14a196df861a819b2a82f870f5d0b0")
    result=pd.read_html(file,flavor="lxml")
    assert len(result)==34 and "fir_non0" in result[5] and "resp_A" in result[18]
    return result
