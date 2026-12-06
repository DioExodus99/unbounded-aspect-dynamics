#!/usr/bin/env python3
"""Phase 32: preregisterable comparison, not a consciousness detector.
Input NPZ must contain arrays: epochs (trials, channels, timepoints),
labels (binary 0/1 report or validated perceptual proxy), subjects (participant IDs).
Optional: confounds (trials, features). Time axis is assumed common across trials.
Raw data ingestion/preprocessing, artifact rejection, and task definition MUST be
specified in a separate dataset-specific manifest BEFORE scientific use.
"""
import argparse, json
from pathlib import Path
import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.metrics import log_loss, roc_auc_score, accuracy_score

SEED=32026

def features(epochs, confounds=None, permute_time=False, rng=None):
    """Equal-dimensional baseline and temporal summaries (each 3 features/channel).
    A: [mean, mean squared amplitude, first last difference].
    B: [mean, mean squared amplitude, adjacent lag-1 covariance].
    Note: A includes endpoint change to avoid an unfairly trivial baseline.
    C: [B, cross-channel lagged covariance summary] is richer, requiring penalty/control.
    """
    x=np.asarray(epochs,dtype=float)
    if x.ndim!=3 or x.shape[-1]<4: raise ValueError('epochs must have shape trials x channels x >=4 samples')
    if not np.isfinite(x).all(): raise ValueError('nonfinite epochs; clean data first')
    if permute_time:
        rng = rng or np.random.default_rng(SEED)
        x=np.take_along_axis(x,np.argsort(rng.random((x.shape[0],1,x.shape[2])),axis=2),axis=2)
    mu=x.mean(axis=2)
    second=np.mean(x*x,axis=2)
    a=np.concatenate([mu,second,x[:,:,-1]-x[:,:,0]],axis=1)
    centered=x-mu[:,:,None]
    lag=(centered[:,:,:-1]*centered[:,:,1:]).mean(axis=2)
    b=np.concatenate([mu,second,lag],axis=1)
    # Mean directed delayed cross products, fixed, no fitting to labels.
    if x.shape[1]>1:
        cross=np.einsum('nct,ndt->ncd',centered[:,:,:-1],centered[:,:,1:])/(x.shape[2]-1)
        mask=~np.eye(x.shape[1],dtype=bool)
        edges=cross[:,mask]
        # fixed small summary of cross-channel lagged organization
        c=np.concatenate([b,edges.mean(axis=1,keepdims=True),edges.std(axis=1,keepdims=True)],axis=1)
    else:
        c=b.copy()
    if confounds is not None:
        z=np.asarray(confounds,dtype=float)
        if z.ndim==1:z=z[:,None]
        if z.shape[0]!=len(x) or not np.isfinite(z).all():raise ValueError('invalid confounds')
        a=np.concatenate([a,z],axis=1)
        b=np.concatenate([b,z],axis=1)
        c=np.concatenate([c,z],axis=1)
    return {'state':a,'temporal':b,'cross_lag':c}

def evaluate(epochs, labels, subjects, confounds=None, n_splits=5):
    y=np.asarray(labels,dtype=int)
    subj=np.asarray(subjects)
    if len(y)!=len(epochs) or len(subj)!=len(y):raise ValueError('length mismatch')
    if set(np.unique(y))!={0,1}:raise ValueError('binary 0/1 labels required')
    unique=np.unique(subj)
    if len(unique)<2:raise ValueError('need at least two participants')
    k=min(n_splits,len(unique)); cv=GroupKFold(n_splits=k)
    sets=features(epochs,confounds)
    sets['shuffled_temporal']=features(epochs,confounds,True,np.random.default_rng(SEED))['temporal']
    output={m:[] for m in sets}
    for fold,(train,test) in enumerate(cv.split(epochs,y,groups=subj)):
        for name,X in sets.items():
            if len(np.unique(y[train]))!=2:raise ValueError('training fold has only one class')
            clf=make_pipeline(StandardScaler(),LogisticRegression(C=0.1,max_iter=3000,random_state=SEED))
            clf.fit(X[train],y[train]); p=clf.predict_proba(X[test])[:,1]
            result={'fold':fold,'participants_test':len(np.unique(subj[test])),
                    'n_test':len(test),'log_loss':float(log_loss(y[test],p,labels=[0,1])),
                    'accuracy':float(accuracy_score(y[test],p>=0.5)),
                    'auc':float(roc_auc_score(y[test],p)) if len(np.unique(y[test]))==2 else None}
            output[name].append(result)
    # Same held-out folds; differences are descriptive until uncertainty quantified across participants.
    summary={m:{'mean_log_loss':float(np.mean([r['log_loss'] for r in rows])),
                'total_test_trials':sum(r['n_test'] for r in rows)} for m,rows in output.items()}
    summary['temporal_vs_state_log_loss_gain']=summary['state']['mean_log_loss']-summary['temporal']['mean_log_loss']
    summary['temporal_vs_shuffled_log_loss_gain']=summary['shuffled_temporal']['mean_log_loss']-summary['temporal']['mean_log_loss']
    return {'status':'model_comparison_only_not_experience_measure','folds':output,'summary':summary,
            'cautions':['Fold means are not participant-level confidence intervals.',
            'Cross-lag features are observational, NOT verified causal interactions.',
            'State and temporal models both have same feature count; cross_lag model has two extra features.',
            'Time shuffling destroys time order and also changes endpoint statistics.',
            'No molecular data are implied by EEG-only input.',
            'Report outcomes are not direct ground truth for phenomenal consciousness.']}

def fixture(n_subjects=12,trials_per_subject=40,channels=4,times=20,seed=SEED):
    """Synthetic NEGATIVE control: labels independent of neural traces."""
    rng=np.random.default_rng(seed)
    n=n_subjects*trials_per_subject
    subject=np.repeat(np.arange(n_subjects),trials_per_subject)
    x=rng.normal(size=(n,channels,times))
    y=rng.integers(0,2,n)
    return x,y,subject

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--npz',help='NPZ with epochs, labels, subjects, optionally confounds')
    parser.add_argument('--out',default='phase32_results.json')
    args=parser.parse_args()
    if args.npz:
        data=np.load(args.npz,allow_pickle=False)
        x,y,g=data['epochs'],data['labels'],data['subjects']
        z=data['confounds'] if 'confounds' in data.files else None
        source='external_data_unverified_manifest'
    else:
        x,y,g=fixture();z=None;source='synthetic_null_fixture_no_human_participants'
    results=evaluate(x,y,g,z)
    results['data_source']=source
    results['n_trials']=len(y)
    results['n_participants_or_synthetic_groups']=len(np.unique(g))
    Path(args.out).write_text(json.dumps(results,indent=2))
    print(json.dumps({'data_source':source,'summary':results['summary']},indent=2))
if __name__=='__main__':main()