"""Extra training-person uncertainty check for N2 map, after observing the planned split."""
from eeg import *
def main():
    x=load()[:,:,3:]
    rng=np.random.default_rng(6005205)
    ids=rng.integers(0,15,(50000,15))
    take=rng.integers(0,25,(50000,25))
    results=[]
    for j in (0,1):
        u=x[j,:15][ids].mean(1)
        dots=u@x[1,15:].T
        results.append((np.take_along_axis(dots,take,axis=1)>0).mean(1))
    gap=results[1]-results[0]
    rows=[]
    for label,z in zip(['report_fit','ring_fit','difference'],[*results,gap]):
        rows.append([label,z.mean(),*np.quantile(z,[.025,.5,.975])])
    write('refit','N2_map mean p025 median p975',rows)
    print(rows)
if __name__=='__main__':main()
