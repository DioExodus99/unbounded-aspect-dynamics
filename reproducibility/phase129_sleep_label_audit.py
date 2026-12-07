"""What does the underlying sleep record say when a registry entry is negative?."""
import numpy as np
import pandas as pd
from perspective_neural import signals, loss_change
from perspective_stats import mean, contrast
from perspective_sleep import registry
from perspective_stats import run


def compute(root):
    d=signals(root)
    raw=d[d.study=="oudiette"]
    registry_rows=registry(root)[0].query("study==2")
    j=raw.merge(registry_rows[["Case ID","label"]],left_on="case",right_on="Case ID",validate="one_to_one")
    assert len(j)==len(raw)
    return {"Source EEG files processed in both studies":len(d),"Oudiette cases reconciled":len(j),
            "Explicit source zero codes":int(j.report.eq(0).sum()),"Registry negative labels":int(j.label.eq("No experience").sum()),
            "Missing source labels mapped to no experience in registry":int((j.report.isna() & j.label.eq("No experience")).sum()),
            "Completeness of all extracted band features":float(d.filter(regex="_(early|late)_").notna().all(axis=1).mean())}


if __name__ == "__main__":
    run(compute)
