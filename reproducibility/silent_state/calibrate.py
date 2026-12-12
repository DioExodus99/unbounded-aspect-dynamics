"""Post-plan calibration examples with independent label errors and direction changes."""
from model import *
from human import write
from scipy.stats import binom
def main():
    totals=[]; why=[]; sensitivity=[]
    for f in range(10):
        t=[]; cuts=[]
        for i in range(0,10000,500):
            p,v,a,c=experiment(f,np.arange(i,i+500))
            lo=a[:,:5].min(axis=1)
            t.extend(a[:,5,2])
            cuts.extend(np.stack([lo[:,6]>=lo[:,5]+.01-EPS,a[:,0,6]+.05>=a[:,0,5]-EPS,
                                  c[:,:5,6].min(1)>=.50-EPS,lo[:,6]>=lo[:,1]+.01-EPS,a[:,0,6]+.05>=a[:,0,1]-EPS],axis=1))
        t=np.asarray(t)
        assert abs(t-np.tile(t[:100],100)).max()<EPS
        totals.extend(t);why.extend(cuts)
    t=np.asarray(totals)
    for n in [1,5,21,101,501,2001]:
        for error in [0.,.2,.5]:
            vote=(1-error)*t+error*(1-t)
            p=binom.sf(n//2,n,vote)
            for drift in [0.,.10,.25,.5,1.]:
                w=drift+(1-2*drift)*p
                result=w*t+(1-w)*(1-t)
                if error==.5 or drift==.5:assert np.max(abs(result-.5))<EPS
                sensitivity.append([n,error,drift,w.mean(),result.mean(),int((result>=.6-EPS).sum()),
                                    result[1000000-FIRST]])
    write('calibration','independent_examples label_error direction_change mean_orientation_probability mean_accuracy at_least_60 phase_1000000',sensitivity)
    g,k,c,h,v=np.asarray(why).T
    write('criteria','criterion count',[[label,int(mask.sum())] for label,mask in [
        ('gain_vs_joint',g),('nominal_cost_ok',k),('coverage_ok',c),('gain_and_cost',g&k),
        ('gain_and_coverage',g&c),('cost_and_coverage',k&c),('all_vs_joint',g&k&c),
        ('gain_vs_reports',h),('all_vs_reports',h&v&c)]])
if __name__=='__main__':main()
