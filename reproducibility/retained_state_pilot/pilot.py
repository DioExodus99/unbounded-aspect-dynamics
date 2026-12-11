"""Train the recurrent networks and score matched interventions in fresh decoder processes."""
import csv
import gzip
import io
import json
from pathlib import Path
import subprocess
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parents[1]/"results/assistant_comparison/retained_state_pilot"
ARMS = ("intact", "sham", "swap", "blank")


def encode(tokens, params):
    state = np.zeros((tokens.shape[1], 8))
    states = [state]
    for token in tokens:
        state = np.tanh(params["embed"][token] + state @ params["recur"] + params["bias"])
        states.append(state)
    return states


def train(seed):
    rng = np.random.default_rng(seed)
    params = {"embed":rng.normal(0,.25,(4,8)), "recur":rng.normal(0,.28,(8,8)),
              "bias":np.zeros(8), "readout":rng.normal(0,.2,(8,3)), "offset":np.zeros(3)}
    first = {k:np.zeros_like(v) for k,v in params.items()}
    second = {k:np.zeros_like(v) for k,v in params.items()}
    for step in range(1,801):
        steps = rng.integers(1,9)
        event = rng.integers(2, size=64)
        tokens = np.vstack((event, rng.integers(2,4,size=(steps,64))))
        target = np.column_stack((event,event,1-event))
        states = encode(tokens,params)
        logits = states[-1] @ params["readout"] + params["offset"]
        delta = (1/(1+np.exp(-logits))-target)/target.size
        grad = {k:np.zeros_like(v) for k,v in params.items()}
        grad["readout"] = states[-1].T @ delta
        grad["offset"] = delta.sum(axis=0)
        back = delta @ params["readout"].T
        for t in reversed(range(len(tokens))):
            current = back * (1 - states[t+1]**2)
            np.add.at(grad["embed"],tokens[t],current)
            grad["bias"] += current.sum(axis=0)
            grad["recur"] += states[t].T @ current
            back = current @ params["recur"].T
        for key,g in grad.items():
            first[key] = .9*first[key]+.1*g
            second[key] = .999*second[key]+.001*g*g
            params[key] -= .01*(first[key]/(1-.9**step))/(np.sqrt(second[key]/(1-.999**step))+1e-8)
    return params


def cases():
    rng = np.random.default_rng(90205)
    scenarios = []
    for length in (9,10,11):
        for code in rng.choice(2**length,48,replace=False):
            filler = [2+((int(code)>>j)&1) for j in range(length)]
            for event in (0,1):
                for route in (0,1):
                    scenarios.append((event,route,filler))
    return scenarios


def send_decoder(state, route, params, order):
    request = dict(state=state[order].tolist(), route=route[order].tolist(),
                   weights=params["readout"].tolist(), bias=params["offset"].tolist())
    child = subprocess.run([sys.executable,"-I",str(HERE/"decode.py")],
                           input=json.dumps(request),capture_output=True,text=True,check=True)
    return np.asarray(json.loads(child.stdout))[np.argsort(order)]


def test(seed,scenarios):
    params = train(seed)
    route = np.array([r for _,r,_ in scenarios])
    events = np.array([e for e,_,_ in scenarios])
    length = np.array([len(f) for _,_,f in scenarios])
    original = np.vstack([encode(np.asarray([e,*f])[:,None],params)[-1] for e,_,f in scenarios])
    donor = np.arange(len(events))^2
    assert np.array_equal(events[donor], 1-events) and np.array_equal(route[donor], route)
    assert all(scenarios[i][2]==scenarios[j][2] for i,j in enumerate(donor))
    stream = io.BytesIO()
    np.save(stream,original,allow_pickle=False)
    stream.seek(0)
    sham = np.load(stream,allow_pickle=False)
    treatments = (original,sham,original[donor],np.zeros_like(original))
    assert np.array_equal(original,sham)
    rng = np.random.default_rng(100000+seed)
    answers = {arm:send_decoder(state,route,params,rng.permutation(len(route)))
               for arm,state in zip(ARMS,treatments)}
    key=np.column_stack((events^route,events))
    scores={}
    records=[]
    for arm,response in answers.items():
        correct = response==key
        scores[arm] = dict(correct=correct.sum(axis=0).tolist(),
                           changed_from_sham=(response!=answers["sham"]).sum(axis=0).tolist(),
                           by_length={str(n):correct[length==n].sum(axis=0).tolist() for n in (9,10,11)})
    for idx,(event,r,filler) in enumerate(scenarios):
        records.append([seed,idx,len(filler),"".join(str(i-2) for i in filler),event,r,
                        *key[idx],*(v for arm in ARMS for v in answers[arm][idx])])
    n=len(route)
    passed = (min(scores["intact"]["correct"])>=.9*n and
              scores["sham"]["changed_from_sham"]==[0,0] and
              np.array_equal(answers["intact"],answers["sham"]) and
              max(scores["swap"]["correct"])<=.1*n and scores["blank"]["correct"]==[n//2,n//2])
    return dict(trials_per_arm=n, passed=bool(passed), arms=scores),records


def main():
    scenarios=cases()
    buff=io.StringIO()
    tsv=csv.writer(buff,delimiter="\t",lineterminator="\n")
    tsv.writerow(["seed","case","length","filler","event","route","true_bin","true_symbol",
                  *(arm+"_"+out for arm in ARMS for out in ("bin","symbol"))])
    summary={}
    for seed in (17,29,43):
        summary[seed],rows=test(seed,scenarios)
        tsv.writerows(rows)
    (RESULTS/"scores.tsv.gz").write_bytes(gzip.compress(buff.getvalue().encode(),mtime=0))
    (RESULTS/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
    for seed,s in summary.items():
        print(seed,s["passed"],{a:v["correct"] for a,v in s["arms"].items()})


if __name__ == "__main__":
    main()
