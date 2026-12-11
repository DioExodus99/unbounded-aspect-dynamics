"""Independently check transfer predictions and file orientation using a second reference."""
import argparse
import struct
from pathlib import Path

import numpy as np
import olefile
import pandas as pd
from scipy import stats

from analyze import OUT, COMPONENTS, DELAYS, TASKS, properties, write


def main(cache):
    released = pd.read_csv(OUT/"n2_channels.tsv",sep="\t").set_index(["id","task","delay_ms"])
    original = pd.read_csv(OUT/"participant_means.tsv",sep="\t")
    cohort = sorted(original.id.unique())[15:]
    max_centered_error = 0.
    checked = 0
    failures = []
    qc = []
    for path in sorted(cache.glob("delcul*.ehst2")):
        person = int(path.stem[-4:])
        with olefile.OleFileIO(path) as f:
            table={}
            for key in f.listdir():
                if key[-1]=="Name":
                    name=f.openstream(key).read().rstrip(b"\0").decode(errors="replace")
                    if name.endswith(("_a_ref_sub_mask","_a_ref_sub_mask_pooling")):
                        table[name]=key[:-1]
            for tag,task in TASKS.items():
                for delay in DELAYS:
                    name=f"soa_{delay}_{tag}_timelock_stim_a_ref_sub_mask"
                    node=table[name]
                    p=properties(f.openstream(table[name+"_pooling"]+["Properties"]).read())
                    labels={v:k for (k,prop),v in p.items() if prop=="BrainVision.Name" and k>=0}
                    ids=[labels[str(v)] for v in COMPONENTS["N2"][0]]
                    n=p[-1,"BrainVision.DatasetLength"]
                    zero=struct.unpack("<5i",f.openstream(node+["MarkerIndex"]).read())[1]
                    dt=p[-1,"BrainVision.SamplingInterval"]/1000
                    times=(np.arange(n)-zero)*dt
                    source=np.frombuffer(f.openstream(node+["Data"]).read(),dtype="<f4").reshape(n,-1)
                    avg=source[(times>=250)&(times<=290)][:,ids].mean(axis=0,dtype=float)
                    mastoid=released.loc[person,task,delay].to_numpy()
                    diff=avg-mastoid
                    max_centered_error=max(max_centered_error,float(np.max(np.abs(diff-diff.mean()))))
                    deviation = float(np.max(np.abs(diff-diff.mean())))
                    description = f.openstream(node+["Description"]).read().decode(errors="replace")
                    matched = f"mask_only_{tag}_timelock_soa_{delay}_a_ref" in description
                    qc.append((person,task,delay,deviation,matched))
                    if deviation >= 2e-4:
                        failures.append((person,task,delay))
                    checked+=1
    assert checked==400 and failures==[(1005,"no_report",67)]
    assert [(p,t,d) for p,t,d,v,matched in qc if not matched]==failures
    write("reference_check.tsv",pd.DataFrame(qc,columns=["id","task","delay_ms","max_centered_difference_uV","same_delay_average_reference_mask"]))
    primary_error=max(v for p,t,d,v,m in qc if p in cohort)
    summaries=pd.read_csv(OUT/"contrasts.tsv",sep="\t")
    for component in COMPONENTS:
        subset=original[(original.id.isin(cohort))&(original.component==component)]
        task_values={}
        for task in TASKS.values():
            person=subset[subset.task==task].pivot(index="id",columns="delay_ms",values="uV")
            task_values[task]=person[[67,83]].mean(axis=1)-person[[17,33]].mean(axis=1)
        task_values["no_report_minus_report"]=task_values["no_report"]-task_values["report"]
        for task,vals in task_values.items():
            row=summaries[(summaries.cohort=="later_25")&(summaries.component==component)&(summaries.task==task)].iloc[0]
            interval=stats.ttest_1samp(vals,0).confidence_interval()
            assert np.allclose([row.mean_uV,row.lo95_uV,row.hi95_uV],[vals.mean(),*interval],atol=2e-6)
    patterns=pd.read_csv(OUT/"pattern_transfer.tsv",sep="\t")
    def spatial(person,task):
        src=released.loc[person,task]
        v=src.loc[[83,67]].mean()-src.loc[[33,17]].mean()
        return (v-v.mean()).to_numpy()
    for source in TASKS.values():
        for target in TASKS.values():
            correct=0
            for person in cohort:
                train=np.mean([spatial(other,source) for other in cohort if other!=person],axis=0)
                correct+=int(np.dot(train,spatial(person,target))>0)
            row=patterns[(patterns.cohort=="later_25")&(patterns.train_task==source)&(patterns.test_task==target)].iloc[0]
            assert correct==row.positive
    print(f"Primary 250 reference checks passed, maximum difference {primary_error:.3g} µV. One pilot reference mismatch across 400 checks ({max_centered_error:.3g} µV). Paired intervals and four transfer counts verified.")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("cache",type=Path)
    main(parser.parse_args().cache)
