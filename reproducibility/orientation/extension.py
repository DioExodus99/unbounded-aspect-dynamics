"""Post-plan diagnostic. No new numbered cases. What if the fault is mislocated?"""
from model import *
def main():
    rows=[];cost=[]; checks=[]; examples=[]; maximum=0
    for f in range(50):
        gains=[];losses=[];after=[];wins=[];valid=[];wrong=[]
        for j in range(0,100000,10000):
            i=np.arange(j,j+10000)
            w=profiles(f,i);act=decisions(w[:,0])
            e,c=metrics(w,act)
            gain,ok=passes(e,c)
            actual=e[:,0,6]-e[:,0,0]
            # Four unlabeled patterns of local agreement. Hold the separate reference fixed.
            q=w[:,0]
            correct=q[:,8:12]+q[:,15:11:-1]
            wrongref=q[:,:4]+q[:,7:3:-1]
            theory=np.maximum(wrongref-correct,0).sum(1)
            assert np.all(actual==theory)
            # A copy made after the shared error cannot expose disagreement.
            idx=(K&8)+7*(K&1)
            late=.5+.5*np.sum(q*act[:,idx,6],axis=1)
            assert np.array_equal(late,e[:,0,0])
            # Misspecification. Average over the nine OTHER possible fault pairs at this rate.
            # Ten masks for a two-sensor flip. Their effects on the relative record are distinct.
            _,d,delta=specs(f,i)
            effects=[a^b for a,b in combinations([15,1,2,4,8],2) if a^b!=delta]
            base=w[:,1]
            altered=(1-d)*base+d*sum(base[:,K^k] for k in effects)/9
            drift=.5*np.sum(altered*(act[:,:,6]-act[:,:,0]),axis=1)
            lost=e[:,1,0]-e[:,1,6]
            assert np.all(lost>=0) and np.all(lost[actual>0]>0)
            gains.extend(actual);losses.extend(lost);after.extend(late-e[:,0,0]);wrong.extend(drift)
            wins.extend(actual>0);valid.extend(ok)
            for m in [x for x in range(2,7) if (x*1000000-FIRST)//100000==f and j<=(x*1000000-FIRST)%100000<j+10000]:
                k=m*1000000-FIRST-f*100000-j
                examples.append([m*1000000,actual[k],lost[k],lost[k]/(actual[k]+lost[k]) if actual[k]>0 else None,
                                 e[k,4,6]-e[k,4,0],late[k]-e[k,0,0],drift[k]])
        a,b,y,z,dp=map(np.asarray,[gains,losses,wins,valid,wrong])
        for label,mask in [('all',np.ones(len(a),bool)),('wins',y),('candidates',z)]:
            if not mask.any():continue
            ratio=b[mask]/np.maximum(EPS,b[mask]+a[mask])
            if label!='all':cost.extend([[label,x] for x in ratio])
            rows.append([block(f),label,int(mask.sum()),float(a[mask].mean()),float(b[mask].mean()),
                         float(dp[mask].mean()),int((dp[mask]<-EPS).sum()),int((dp[mask]>EPS).sum()),int((np.abs(dp[mask])<=EPS).sum())])
        maximum=max(maximum,float(np.max(np.abs(after))))
    assert maximum==0.
    write('drift','phases subset n gain_paired loss_unpaired mean_gain_wrong_pair negative positive ties',rows)
    for label in ['wins','candidates']:
        values=np.asarray([x for k,x in cost if label==k])
        checks.append([label,len(values),*np.quantile(values,[0,.25,.5,.75,1]),int((values<.5).sum())])
    write('reliance','subset n min q25 median q75 max gains_if_even_mix',checks)
    write('markers','phase gain_paired loss_unpaired needed_probability gain_copy_before gain_copy_after gain_wrong_pair',examples)
    for label in ['all','wins','candidates']:
        items=[r for r in rows if r[1]==label]
        n=sum(x[2] for x in items)
        print(label,n,'means',*[sum(x[2]*x[k] for x in items)/n for k in range(3,6)],'loss/win/ties',*[sum(x[k] for x in items) for k in range(6,9)])
    print(checks)
if __name__=='__main__':main()
