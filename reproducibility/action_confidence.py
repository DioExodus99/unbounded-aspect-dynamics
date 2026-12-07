"""Confidence Database subsets with documented response scales and source exclusions."""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from perspective_stats import checked

FILES={
    "motion":("data_Gherman_2018.csv","278bec7b354a7ec82ee618cef1564be021b67b480c11ae348ee70498a6a6f232",1,9),
    "energy":("data_Faivre_2018_JN.csv","0b6030ef0c7b29f9ea5a137acf50204afa4dfe6a199200d641db8db68687f40b",0,1),
    "category":("data_Adler_2018_Expt1.csv","4fc77f8db638c7e10e4629fdac70e5101508bf86e86ead20117ec4503cc942cd",1,4)}


def data(root,study):
    name,sha,lo,hi=FILES[study]
    d=pd.read_csv(checked(root,name,sha)).rename(columns={"Subj_idx":"person","RT_decConf":"RT_dec"})
    if "Excluded_subj" in d:d=d[d.Excluded_subj==0].copy()
    d=d[d.Response.isin([1,2])&d.Stimulus.isin([1,2])&d.Confidence.between(lo,hi)&d.RT_dec.gt(0)].copy()
    d["correct"]=d.Response.eq(d.Stimulus).astype(int)
    d["confidence"]=(d.Confidence-lo)/(hi-lo)
    d["logrt"]=np.log(d.RT_dec)
    return d


def model_loss(train,test,interaction):
    x=train[["confidence","logrt"]].to_numpy()
    mu=x.mean(0);sd=x.std(0)
    def matrix(d):
        v=(d[["confidence","logrt"]].to_numpy()-mu)/sd
        return np.column_stack((v,v.prod(1))) if interaction else v
    model=LogisticRegression(C=1,max_iter=300)
    model.fit(matrix(train),train.correct)
    return (model.predict_proba(matrix(test))[:,1]-test.correct.to_numpy())**2
