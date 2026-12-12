"""Exploratory decision sensitivity. No additional numbered phases or case draws."""
from model import *
# Budget is the maximum expected loss when there is no event and false positives rise.
BUDGETS=[0.,.001,.005,.01]
def allocate(g,c,limit):
    # g and c are nominal gain and worst no-event cost of flipping each flagged group.
    order=np.argsort(-g/c,axis=1,kind='stable')
    num=np.take_along_axis(g,order,axis=1)
    den=np.take_along_axis(c,order,axis=1)
    prior=np.cumsum(den,axis=1)-den
    selected=np.where(num>0,np.minimum(1,np.maximum(0,(limit-prior)/den)),0)
    if limit==0:selected[:]=0
    value=(num*selected).sum(1)
    cost=(den*selected).sum(1)
    assert np.all(cost<=limit+EPS)
    # A dual upper bound for every row: lambda*budget + sum positive(g_i-lambda*c_i).
    lam=np.maximum(0.,np.where(selected<1,num/den,0).max(1))
    upper=lam*limit+np.maximum(0,g-lam[:,None]*c).sum(1)
    assert np.max(abs(value-upper))<1.e-11
    return value,cost,selected,order
def rates(f,i):
    p,d,s,r,delta=specs(f,i)
    g=base_law(p).reshape(-1,2,4).sum(1)
    scale=(2*p[:,0]-1)*(2*p[:,4]-1)
    wrong_sign=1 if delta&4 else -1
    value=scale[:,None]*(wrong_sign*d*s[:,None]*g[:,np.arange(4)^(delta&3)]-(1-d)*r[:,None]*g)
    cost=scale[:,None]*(r[:,None]+1/16)*g
    return value,cost

def main():
    stats=np.zeros((6,len(BUDGETS),7))
    samples=[]
    for f in range(50):
        if DELTAS[f//5]&4==0:
            # The vote is unchanged by an event, every possible intervention has nonpositive gain.
            stats[:,:,0]+=100000
            continue
        for h in range(6):
            for j in range(0,100000,10000):
                i=np.arange(100000*h+j,100000*h+j+10000)
                g,c=rates(f,i)
                last=np.zeros(len(i))
                for t,b in enumerate(BUDGETS):
                    v,w,p,order=allocate(g,c,b)
                    assert np.all(v>=last-EPS)
                    stats[h,t]+=np.array([len(v),v.sum(),w.sum(),(v>EPS).sum(),(v>=.01-EPS).sum(),
                                         ((p>EPS)&(p<1-EPS)).any(1).sum(),(w>=b-EPS).sum() if b else 0])
                    last=v
        print('evaluated block',f,flush=True)
    for n in [6614695,10000000,20000000,30000000,LAST]:
        f,i=divmod(n-FIRST,600000)
        g,c=rates(f,i)
        for b in BUDGETS:
            val,loss,take,order=allocate(g,c,b)
            samples.append([n,b,val[0],loss[0],*take[0,np.argsort(order[0])]])
    summary=[]
    for h in range(7):
        aggregate=stats[h] if h<6 else stats.sum(0)
        for b,x in zip(BUDGETS,aggregate):
            n,v,w,pos,hit,frac,sat=x
            assert n==(5000000 if h<6 else SIZE)
            summary.append([h if h<6 else 'all',b,int(n),v/n,w/n,int(pos),int(hit),int(frac),int(sat)])
    write('tradeoff','monitor max_loss n mean_gain mean_cost positive gain_one_point fractional at_positive_cap',summary)
    write('tradeoff_examples','phase max_loss nominal_gain no_event_cost flip_unanimous flip_local1 flip_local2 flip_local3',samples)
if __name__=='__main__':main()
