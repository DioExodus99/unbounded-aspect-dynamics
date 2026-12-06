"""Phase 36 UAD matched-information tests. Synthetic only. Python 3, NumPy, scikit-learn."""
import json
from pathlib import Path
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, log_loss
from sklearn.model_selection import GroupKFold

OUT=Path(__file__).resolve().parent
SEED=36005

def generate(n_groups=20, per_group=100, length=48, p_direction=.82, seed=SEED, null=False):
    rng=np.random.default_rng(seed)
    histories=[]; labels=[]; groups=[]
    for g in range(n_groups):
        # exact groupwise label balance; never leak a label-specific participant fingerprint
        lab=np.tile([0,1],per_group//2)
        rng.shuffle(lab)
        for y in lab:
            x=np.empty(length,dtype=np.int8);x[0]=rng.integers(3)
            if null:
                x[1:]=rng.integers(0,3,size=length-1)
            else:
                steps=rng.choice([1,-1,0],size=length-1,p=[p_direction,(1-p_direction)/2,(1-p_direction)/2])
                if y==1: steps=-steps
                x[1:]=(x[0]+np.cumsum(steps))%3
            histories.append(x);labels.append(y);groups.append(g)
    return np.stack(histories),np.array(labels),np.array(groups)

def features(histories):
    # Exactly matched raw sequence available to each method; alternative predeclared summaries
    state=[]; undirected=[]; directional=[]; full=[]
    for x in histories:
        h=np.bincount(x,minlength=3)/len(x)
        # unordered edge counts; orientation thrown out on purpose
        pairs=np.zeros(3)
        counts=np.zeros((3,3))
        for a,b in zip(x[:-1],x[1:]):
            counts[a,b]+=1
            if a!=b:
                pairs[min(a,b) if (a,b)!=(0,2) and (a,b)!=(2,0) else 2]+=1
        pairs/=len(x)-1
        forward=(counts[0,1]+counts[1,2]+counts[2,0])/(len(x)-1)
        backward=(counts[1,0]+counts[2,1]+counts[0,2])/(len(x)-1)
        state.append(np.r_[h,np.eye(3)[x[-1]]])
        undirected.append(np.r_[h,pairs])
        directional.append(np.r_[h,pairs,forward-backward])
        full.append(counts.flatten()/(len(x)-1))
    return {'state':np.array(state),'unordered':np.array(undirected),'directed':np.array(directional),'full_transitions':np.array(full)}

def cv_results(histories,labels,groups):
    featuresets=features(histories);gkf=GroupKFold(n_splits=5)
    ret={}
    for name,X in featuresets.items():
        prob=np.zeros(len(labels))
        for tr,te in gkf.split(X,labels,groups):
            m=LogisticRegression(C=10,max_iter=1000,random_state=SEED)
            m.fit(X[tr],labels[tr]);prob[te]=m.predict_proba(X[te])[:,1]
        ret[name]={'accuracy':float(accuracy_score(labels,prob>=.5)),'log_loss':float(log_loss(labels,prob,labels=[0,1]))}
    return ret

def main():
    results={'metadata':{'seed':SEED,'status':'synthetic mathematical software checks; no human neural data','samples':2000,'groups':20,'samples_per_group':100,'sequence_length':48,'group_holdout_folds':5}}
    for condition,p,null in [('high_signal',.82,False),('low_signal',.40,False),('independent_null',0,True)]:
        x,y,g=generate(p_direction=p,null=null,seed=SEED+len(condition))
        results[condition]=cv_results(x,y,g)
        if condition=='high_signal':
            # Physical time reversal of sequence should reverse the orientation feature exactly
            d1=features(x)['directed'][:,-1]
            d2=features(x[:,::-1])['directed'][:,-1]
            assert np.allclose(d1,-d2)
            results['time_reversal']={'max_abs_orientation_residual':float(np.max(np.abs(d1+d2))), 'mean_forward_orientation_class0':float(d1[y==0].mean()),'mean_forward_orientation_class1':float(d1[y==1].mean())}
    # One strictly observational counterexample: direction is a process property, not necessarily experiential.
    # A Markov chain with strong circulation has a stationary uniform distribution in either direction.
    p=.82;q=(1-p)/2
    A=np.array([[q,p,q],[q,q,p],[p,q,q]])
    B=A.T
    uniform=np.full(3,1/3)
    assert np.allclose(uniform@A,uniform) and np.allclose(uniform@B,uniform)
    assert np.allclose((A+A.T)/2,(B+B.T)/2)
    results['exact_markov_identifiability']={'stationary_marginal_A':list(uniform),'stationary_marginal_B':list(uniform),'maximum_unordered_transition_difference':float(np.max(np.abs((A+A.T)-(B+B.T)))),'transition_matrix_A':A.tolist(),'transition_matrix_B':B.tolist()}
    # In this first-order Markov experiment the exact log likelihood ratio
    # is (number forward - number backward)*ln(p/q), so the directional feature
    # is not a novel information source beyond the full transition matrix.
    example=np.array([0,1,2,0,2,1,0],dtype=int)
    fwd=sum((int(example[i+1])-int(example[i]))%3==1 for i in range(len(example)-1))
    bwd=sum((int(example[i+1])-int(example[i]))%3==2 for i in range(len(example)-1))
    llr=sum(np.log(A[example[i],example[i+1]]/B[example[i],example[i+1]]) for i in range(len(example)-1))
    assert np.isclose(llr,(fwd-bwd)*np.log(p/q))
    results['exact_markov_identifiability']['sufficient_statistic_loglikelihood_check']={'forward_count':int(fwd),'backward_count':int(bwd),'direct_llr':float(llr),'derived_llr':float((fwd-bwd)*np.log(p/q))}
    # Falsify broader interpretation: a time-asymmetric process does not imply a consciousness label.
    # Null experiment: independently sampled labels with both directional dynamics.
    x,y,g=generate(p_direction=.82,seed=SEED+444)
    rng=np.random.default_rng(SEED+445)
    y2=rng.permutation(y)
    results['permuted_labels_on_directional_data']=cv_results(x,y2,g)
    (OUT/'phase36_results.json').write_text(json.dumps(results,indent=2))
    for k in ('high_signal','low_signal','independent_null','permuted_labels_on_directional_data'):
        print(k, {n:round(v['accuracy'],3) for n,v in results[k].items()})
    print('time reversal exact',results['time_reversal'])
if __name__=='__main__': main()