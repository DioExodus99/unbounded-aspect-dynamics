"""Independent vectorized checker using full witness paths and integer contingency tables."""
import csv
import gzip
import json
from itertools import product
from pathlib import Path
import numpy as np

DATA = Path(__file__).resolve().parents[2] / "results/assistant_comparison/witness_history"
SIDE = ("L","R")
ATT = ((), ("M",), ("T",), ("M","T"))
VIEWS = ("closed","counts","recent","named")
TARGETS = ("Mira searches right","both search together")
QUESTIONS = ("ask_M1","ask_T1","ask_M2","ask_T2")


def encode():
    moves, shared, masks, features, outcomes = [], [], [], [[],[],[],[]], []
    for path in product(SIDE, repeat=3):
        for first,second in product(ATT, repeat=2):
            trace = {"M":[path[0]],"T":[path[0]]}
            word = 0
            for i, people in enumerate((first,second),1):
                for person in "MT":
                    word = word*2+int(person in people)
                    if person in people:
                        trace[person].append(path[i])
            m,t = trace["M"][-1],trace["T"][-1]
            outcomes.append((m=="R",m==t))
            moves.append((path[0]!=path[1],path[1]!=path[2]))
            shared.append(sum(len(z)!=1 for z in (first,second)))
            masks.append(word)
            for column,value in zip(features,((),path+(len(first),len(second)),path+(second,),path+(first,second))):
                column.append(value)
    codes=[]
    for col in features:
        lut={v:i for i,v in enumerate(dict.fromkeys(col))}
        codes.append(np.array([lut[v] for v in col]))
    return np.array(moves),np.array(shared),np.array(masks),codes,np.array(outcomes,dtype=int)


def tabulate(codes,truth,masks,weights):
    joint=np.zeros((int(max(codes))+1,2,16),dtype=np.int64)
    np.add.at(joint,(codes,truth,masks),weights)
    return joint[joint.sum(axis=(1,2))>0]


def risk(table):
    obs=table.sum(axis=2)
    neg,pos=obs.T
    totals=neg+pos
    n=int(totals.sum())
    errors=np.minimum(neg,pos).sum()
    base_error=obs.sum(axis=0).min()
    acc=1-errors/n
    pairs=((totals*totals).sum()-(obs*obs).sum())/n**2
    den=(totals*totals).sum()/n**2
    by_question=[]
    for bit in (8,4,2,1):
        yes=table[:,:,np.arange(16)&bit != 0].sum(axis=2)
        no=obs-yes
        by_question.append(yes.min(axis=1)+no.min(axis=1))
    by_question=np.asarray(by_question)
    selected=by_question.argmin(axis=0)
    gain_acc=1-by_question.min(axis=0).sum()/n
    comps=[(acc,1-base_error/n),(pos[neg==0].sum()/n,neg[pos==0].sum()/n),
           (pairs,den),(pos[pos>2*neg].sum()/n+neg[pos>2*neg].sum()/n,totals[neg>2*pos].sum()/n),
           (gain_acc,acc)]
    scores=[comps[0][0]-comps[0][1],sum(comps[1]),pairs/den,sum(comps[3]),gain_acc-acc]
    return comps,scores,[totals[selected==i].sum()/n for i in range(4)]


def main():
    moves,shared,masks,features,outcomes=encode()
    loaded=[]
    for file in sorted(DATA.glob("phases_*.tsv.gz")):
        with gzip.open(file,"rt") as f:
            loaded.extend(csv.DictReader(f,delimiter="\t"))
    assert [int(r["phase"]) for r in loaded]==list(range(70205,75205))
    assert len(set(r["question"] for r in loaded))==5000
    largest=0.
    for i in range(0,5000,5):
        head=loaded[i]
        p,q,r = (round(float(head[k])*scale) for k,scale in (("p",10),("q",10),("r",4)))
        vi,ti=VIEWS.index(head["view"]),TARGETS.index(head["target"])
        weights=(np.where(moves[:,0],p,10-p)*np.where(moves[:,1],q,10-q)
                 *np.power(r,shared)*np.power(4-r,2-shared))
        assert weights.sum()==12800
        strata=[weights]+[weights*np.all(moves==pattern,axis=1) for pattern in product((False,True),repeat=2)]
        gold=[risk(tabulate(features[vi],outcomes[:,ti],masks,w)) for w in strata]
        for j,row in enumerate(loaded[i:i+5]):
            assert int(row["node"])==j+1 and row["parent"]==("design" if not j else head["phase"])
            a,b=gold[0][0][j]
            expected=dict(first=a,second=b,score=gold[0][1][j])
            for k,sub in zip(("00","01","10","11"),gold[1:]):
                expected["switch_"+k]=sub[1][j]
            if j==4:
                expected.update(zip(QUESTIONS,gold[0][2]))
            delta=max(abs(float(row[k])-v) for k,v in expected.items())
            x,y,z=(float(row[k]) for k in ("chart_x","chart_y","chart_z"))
            largest=max(largest,delta,abs(1-x*x-y*y-z*z),abs(x/(1-z)-a),abs(y/(1-z)-b))
    assert largest<5e-11
    result=dict(unique_questions=5000,conditional_calculations=20000,
                adaptive_selection_distributions=1000,largest_rounding_or_numeric_error=largest)
    (DATA/"verification.json").write_text(json.dumps(result,indent=2)+"\n")
    print(result)


if __name__=="__main__":
    main()
