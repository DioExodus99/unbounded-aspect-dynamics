"""Rebuild the complete ion action release using the public inputs or a regenerated EEG CSV."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import human
import lineage
import physical
import records

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def summarize(out):
    rd=lambda name:pd.read_csv(out/(name+".tsv"),sep="\t")
    net=rd("membrane")
    fine=net[net.dt==.01].set_index("phase").copy()
    coarse=net[net.dt==.02].set_index("phase")
    fine["excess"]=fine.spikes7-fine.sham7
    countcols=[pre+str(i) for pre in ("spikes","sham") for i in range(8)]
    varied={}
    factors=["graph","profile","mean_K_mM","coupling","gap"]
    for var in factors:
        sizes=fine.groupby([k for k in factors if k!=var]).excess.nunique()
        varied[var]=[int((sizes>1).sum()),len(sizes)]
    cl=rd("clusters").drop_duplicates(["composition","halfwidth_nm"])
    contrasts=rd("contrasts")
    order={}
    for geom in ("flat","sphere"):
        x=contrasts[(contrasts["first"]==geom+"_signed")&contrasts["second"].isin([geom+"_late",geom+"_unsigned"])]
        order[geom]=dict(wins=int((x.delta<0).sum()),comparisons=len(x),passes=bool((x.delta<0).all()))
    x=contrasts[(contrasts["first"]=="sphere_signed")&(contrasts["second"]=="flat_signed")]
    result=dict(human_order=order,ordered_sphere_wins=int((x.delta<0).sum()),
                receiver_more_than_sham=int((fine.excess>0).sum()),stim_receiver_spiked=int((fine.spikes7>0).sum()),
                sham_receiver_spiked=int((fine.sham7>0).sum()),spike_count_dt_disagreements=int((coarse[countcols]!=fine[countcols]).any(axis=1).sum()),
                matched_contexts_changing_excess=varied,positive_by_coupling={str(k):int(v) for k,v in fine.groupby("coupling").excess.apply(lambda v:(v>0).sum()).items()},
                free_flagged=int(cl.free_flagged.sum()),rigid_flagged=int(cl.rigid_flagged.sum()),distinct_pairs_each_arm=int(cl.test_per_arm.sum()))
    (out/"summary.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")


def figure(out):
    tbl=pd.read_csv(out/"parent_daughter.tsv",sep="\t")
    cases=tbl[(tbl.composition=="K")&(tbl["size"]==20000)].set_index("mechanism").loc[list(lineage.ORIGINS)]
    fig,(left,right)=plt.subplots(1,2,figsize=(11,4.1),layout="constrained")
    vals=cases[["parent_labels_gen2","parent_off_survivors","intercept_survivors"]].to_numpy()/200
    for j,(name,color) in enumerate(zip(("Parent ancestry","Remain with parent off","Remain after tag interception"),("#226351","#925629","#486b9a"))):
        left.bar(np.arange(4)+(j-1)*.25,vals[:,j],width=.24,label=name,color=color)
    left.set(xticks=range(4),xticklabels=["Split","Recruit","Mixed","Common\ndrive"],ylim=(0,112),ylabel="Granddaughter ions (%)",title="Four origins, identical unperturbed counts")
    left.legend(frameon=False,fontsize=8,loc="upper center",bbox_to_anchor=(.5,-.16))
    size=cases["size"].iloc[0]
    from math import comb
    for frac,color in ((.05,"#925629"),(.25,"#226351"),(.50,"#486b9a")):
        n=np.arange(1,21)
        miss=[100*comb(size-round(size*frac),int(k))/comb(size,int(k)) for k in n]
        right.plot(n,miss,lw=2,label=f"{int(frac*100)}% ancestry",color=color)
    right.scatter([4],[100*cases.loc["mixed","miss_parent_in_four"]],color="#226351",zorder=4)
    right.set(xlim=(1,20),ylim=(0,102),xlabel="Ions sampled without replacement",ylabel="Probability of missing all parent labels (%)",
              title="A small sample can miss genuine inheritance",xticks=[1,4,8,12,16,20])
    right.legend(frameon=False,fontsize=8)
    for ax in (left,right):
        ax.spines[["top","right"]].set_visible(False);ax.grid(axis="y",alpha=.15);ax.set_axisbelow(True)
    fig.savefig(out/"parent_lineage.png",dpi=145)
    plt.close(fig)


def run(out,notes,source):
    out.mkdir(parents=True,exist_ok=True)
    if source:
        human.prepare(source,out)
    elif not (out/"eeg_inputs.tsv").is_file():
        shutil.copyfile(ROOT/"results/ion_action/eeg_inputs.tsv",out/"eeg_inputs.tsv")
    human.run(out);physical.run(out);lineage.run(out)
    with tempfile.TemporaryDirectory() as d:
        exe=Path(d)/"membrane"
        subprocess.run(["g++","-O3","-std=c++17","-fopenmp",str(HERE/"membrane.cpp"),"-o",str(exe)],check=True)
        with (out/"membrane.tsv").open("w") as f:
            subprocess.run([str(exe)],stdout=f,env={**os.environ,"OMP_NUM_THREADS":os.environ.get("OMP_NUM_THREADS","4")},check=True)
    summarize(out);records.run(out,notes);figure(out)
    files=sorted([*out.glob("*.tsv"),out/"summary.json",out/"parent_lineage.png"])
    (out/"SHA256SUMS").write_text("".join(sha256(p.read_bytes()).hexdigest()+"  "+p.name+"\n" for p in files))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("out",type=Path);p.add_argument("notes",type=Path);p.add_argument("--source-csv",type=Path)
    a=p.parse_args();run(a.out,a.notes,a.source_csv)
