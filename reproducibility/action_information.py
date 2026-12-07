"""Exact Shannon information for equally weighted finite observations. Units are bits."""
from collections import Counter
from math import log2


def entropy(x):
    count=Counter(x);n=sum(count.values())
    return -sum((v/n)*log2(v/n) for v in count.values())


def mi(x,y):
    assert len(x)==len(y)>0
    return entropy(x)+entropy(y)-entropy(list(zip(x,y)))


def net_joint(a,b,y):
    return mi(list(zip(a,b)),y)-mi(a,y)-mi(b,y)
