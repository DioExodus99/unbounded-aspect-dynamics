"""Paired pilot schedule contrasts and sensitivity in archived aggregate shell counts."""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

from deck import DATA

ROOT = Path(__file__).resolve().parents[2]
prior = json.loads((ROOT/"results/bridge_water/shell_identity/scores.json").read_text())
counts = {}
for seed, row in prior.items():
    two, any_exit = row["two_frame_exit_return"], row["sampled_exit_return"]
    assert 0 < two <= any_exit <= row["exact_set"]
    counts[seed]={"two_frame":two,"one_or_more":any_exit,"fraction":str(Fraction(two,any_exit))}
for field in ("two_frame","one_or_more"):
    assert counts["pooled"][field] == sum(r[field] for s,r in counts.items() if s!="pooled")
schedules=[]
for d,c in product((0,4),(0,2)):
    # Arbitrary shared position baselines; each comparison uses the same position.
    j,k=50,43
    early=[j+d,k+c]
    late=[j,k+d]
    at_j,at_k=early[0]-late[0],late[1]-early[1]
    estimate=Fraction(at_j+at_k,2)
    assert (at_j,at_k,estimate)==(d,d-c,d-Fraction(c,2))
    schedules.append(dict(current=d,residual=c,early=early,late=late,
                          contrast_at_first=at_j,contrast_at_second=at_k,mean=str(estimate)))
print(json.dumps(counts))
(DATA/"transfer.json").write_text(json.dumps({"archived_shell":counts,"synthetic_taste":schedules},indent=2)+"\n")
