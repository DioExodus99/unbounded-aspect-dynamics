"""Publish one set of seven perspective questions and computed answers per phase."""
import argparse
from pathlib import Path

import pandas as pd

from prepare import OUT, write_gzip

STUDY = {"turku":"Turku, Finland, overnight REM awakenings",
         "oudiette":"Paris, France, daytime nap/rest probes"}
ENDS = {"any":"any affirmative report", "content":"reported mental content",
        "impression_if_no_content":"an impression of dreaming among reports without content",
        "content_if_affirmative":"recalled content among affirmative reports",
        "three_class":"the three reported categories jointly"}


def run(folder):
    phases = pd.read_csv(folder/"phases.tsv",sep="\t")
    output = []
    for row in phases.itertuples():
        h = row.window_seconds
        training = ("trained exclusively on the other study" if row.regime=="transfer" else
                    "tested on one participant at a time after training on the other participants in this study")
        delta = row.sphere_minus_stage_eye
        questions = (
            ("Who supplied the scored reports?", f"{row.people} target participants supplied {row.episodes} eligible episodes."),
            ("What did this phase score?", ENDS[row.endpoint]+f". Ordinary error {row.ordinary_brier:.6f}, sphere error {row.sphere_brier:.6f}."),
            ("Where was the target measured?", STUDY[row.target]+"."),
            ("Why compare the two coordinate systems?", "They use the same O1 and C3 band fractions. Their distances can give different weights to training examples."),
            ("When were the signals sampled?", f"Early {2*h+2}–{h+2} and late {h+2}–2 seconds before record end. Scalp reading: {row.view}."),
            ("How were the predictions evaluated?", f"The models were {training}, with equal training weight per {row.training_weight}. Each scored target participant contributes equal total weight."),
            ("If scalp features help, what should the score show?", f"Lower error than the stage/eye model. The sphere difference here was {delta:+.6f}. The prespecified claim also requires interval support in each transfer direction."),
        )
        for question,answer in questions:
            output.append(dict(phase=row.phase,question=question,answer=answer))
    write_gzip(pd.DataFrame(output),folder/"questions.tsv.gz")


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",type=Path,default=OUT)
    run(p.parse_args().out)
