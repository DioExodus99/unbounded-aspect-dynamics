"""Check tables from raw records, LOO fits from people and filters by convolution."""
from pathlib import Path
from itertools import product
import csv
import importlib.util
import json
import sys

import numpy as np
import openpyxl
from scipy.special import expit
from scipy.stats import binomtest

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("prior", HERE.parent/"taste_redistribution/verify.py")
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)


def empirical(x, y):
    # All single-person deletions in addition to the full sample. People in the
    # same X,Y cell are exchangeable in the count-based prediction procedure.
    n = len(x)
    target = (x[:,None] == [-1,0,1]).astype(float)
    other = ~np.eye(n, dtype=bool)
    eligible = other & (y[:,None] == y[None,:])
    p = (other @ target + 1)/(n+2)
    q = (eligible @ target + 4*p)/(eligible.sum(axis=1)[:,None] + 4)
    def loss(v):
        assert np.allclose(v.sum(axis=1),1)
        return ((v-target)**2).sum(axis=1).mean()
    return np.array([
        [x.mean(),y.mean()],
        [np.mean(x*y<0),np.mean(x*y>0)],
        [np.mean((x!=0)&(y==0)),np.mean((x==0)&(y!=0))],
        [(x*y).mean(),np.outer(x,y)[other].mean()],
        [loss(p),loss(q)],
    ])


def reports(path,cases):
    _,_,panels = prior.previous.records(path)
    book = openpyxl.load_workbook(path,read_only=True,data_only=True)
    pairs = prior.physical(book)
    raw_pump = [row for row in book['Stimuli'].values if row[0] in prior.RECIPES]
    book.close()
    assert len(pairs)==10
    for key, method, desc, period in product(pairs,range(5),prior.LABELS,[1,2]):
        a,b=key.split("-")
        sample=panels[method][1]
        i,j = map(prior.RECIPES.index,[a,b])
        k = prior.LABELS.index(desc)
        data = (sample[:,j,k,:]-sample[:,i,k,:])[:,[0,period]]
        xy = data[np.isfinite(data).all(axis=1)].astype(int)
        x,y = xy.T
        t = [[int(np.sum((x==u)&(y==v))) for v in (-1,0,1)] for u in (-1,0,1)]
        c = next(cases)
        assert (c["pair"],c["rule"],c["label"],c["period"]) == (
            [a,b],prior.previous.METHOD[method],desc,prior.previous.WINDOW[period])
        assert c["table"]==t and c["n"]==len(x) and c["excluded"]==len(data)-len(x)
        assert c["opposite"]==np.sum(x*y<0) and c["start_nonzero"]==np.count_nonzero(x)
        assert c["varied_X"]==(np.ptp(x)>0) and c["varied_Y"]==(np.ptp(y)>0)
        ci = binomtest(c["opposite"],len(x)).proportion_ci(method="wilson")
        np.testing.assert_allclose(ci,c["opposite_wilson95"],atol=1e-12)
        for s in (a,b):
            trace = sorted((t,q) for (rec,t,attr,q) in raw_pump if rec==s and attr==desc)
            np.testing.assert_array_equal(np.array([q for t,q in trace]).reshape(3,10).sum(axis=1),
                                          c["program_totals"][s])
        loss = empirical(x,y)
        drops = []
        for h in np.unique(xy,axis=0,return_index=True)[1]:
            v = empirical(np.delete(x,h),np.delete(y,h))
            drops.append(v[:,0]-v[:,1])
        yield np.column_stack([loss,np.min(drops,axis=0),np.max(drops,axis=0)])


def bench(c,shift):
    # Separate input streams, four samples per bin, no recurrence implementation.
    sign = np.array(c["signs"])
    r = c["persistence"]
    a = c["amplitude"]
    def exposure(s):
        first, second = 1+a*s, 1-a*s
        if np.array_equal(s, sign):
            assert abs(first.sum()-second.sum())<1e-12
        kernel = (1-r)*r**np.arange(240)
        gap = np.convolve(first,kernel)-np.convolve(second,kernel)
        return np.repeat(np.r_[0,gap],4)/4
    stream = exposure(sign)
    final = exposure(np.r_[np.zeros(6),sign[6:]])
    i = int(4+4*shift)
    e = stream[i:i+8].sum()
    m = stream[i+8:i+24].sum()
    f = stream[i+24:i+32].sum()
    outside = stream[:i].sum()+stream[i+32:].sum()
    assert abs(e+m+f+outside)<1e-12
    if shift==c["offset"]:
        np.testing.assert_allclose(c["areas"],[e,m,f,outside],atol=1e-12,rtol=0)
    early = expit(e*5)
    return np.array([[e,2*a*sum(sign[:2])],[f,final[i+24:i+32].sum()],
                     [early,expit(-5*f)],[early,expit(-5*(m+f))],
                     [early,expit(5*stream[4:12].sum())]])


def settings(cases):
    codes = {"Opposite":"0+0-+0-0","Level":"0+0-+-00","Together":"0+0-0-+0","Same start":"000-+-+0"}
    for name,a,r,o in product(codes,range(1,6),range(0,10,2),range(-2,3)):
        c = next(cases)
        assert (c["program"],c["amplitude"],c["persistence"],c["offset"])==(name,a/10,r/10,o/4)
        assert "".join("-0+"[x+1] for x in c["signs"])==codes[name]
        assert sum(c["signs"])==0 and sum(abs(s) for s in c["signs"])==4
        assert abs(1+c["amplitude"]-max(1+c["amplitude"]*x for x in c["signs"]))<1e-12
        results = bench(c,o/4)
        left = bench(c,(o-1)/4)
        right = bench(c,(o+1)/4)
        yield np.column_stack([results,left[:,0]-left[:,1],right[:,0]-right[:,1]])


def verify(path,release):
    base = release/"results/taste_branches/endings"
    catalog = json.loads((base/"cases.json").read_text())
    assert list(map(int,catalog))==list(range(90205,95205,5))
    cases = iter(catalog.values())
    rows = []
    for start in range(90205,95205,250):
        stem = f"{start:06}-{start+249:06}"
        with (base/(stem+".tsv")).open() as handle:
            block=list(csv.DictReader(handle,delimiter="\t"))
        page=(release/"phases"/(stem+".md")).read_text().splitlines()
        assert len(block)==250
        for r,line in zip(block,page[-250:]):
            assert line.startswith("| "+r["phase"]+" | "+r["question"]+" | ")
            for val in ("A","B","delta"):
                assert format(float(r[val]),".5f") in line
        rows.extend(block)
    assert len(set(x["question"] for x in rows))==5000
    assert [int(x["phase"]) for x in rows]==list(range(90205,95205))
    for i,values in enumerate([*reports(path,cases),*settings(cases)]):
        block=rows[5*i:5*i+5]
        root=90205+5*i
        assert len(set(r["question"].split()[0] for r in block))==5
        check = np.array([[float(r[k]) for k in ("A","B","check3","check4")] for r in block])
        np.testing.assert_allclose(check,values,rtol=0,atol=1e-12)
        for j,r in enumerate(block):
            a,b=values[j,:2]
            assert int(r["root"])==root and abs(float(r["delta"])-(a-b))<1e-12
            if j:
                par=([0,0,0,1,3] if i<500 else [0,0,1,2,0])[j]
                assert int(r["parent"])==root+par
            x,y,z=[float(r["sphere_"+k]) for k in "xyz"]
            np.testing.assert_allclose([x/(1-z),y/(1-z),x*x+y*y+z*z],[a,b,1],atol=1e-12,rtol=0)
    assert i==999 and next(cases,None) is None
    print("Verified 1,000 cases, 5,000 questions, 20,000 numeric checks, charts and 20 pages.")


if __name__=="__main__":
    path=Path(sys.argv[1])
    verify(path,Path(sys.argv[2]))
