"""Reduce raw thread summaries. Check ledger, exploratory masks and registered stop rules."""
from model import *
import time
N=10**8
def arr(f):return np.loadtxt(f,ndmin=2,dtype=np.int64)
def maskstr(i,base=3):
    return ''.join('KID'[i//(base**j)%base] for j in range(8))
def main(src,aux):
    clock=time.monotonic()
    st=np.zeros((10,16),dtype=np.int64)
    cw=np.zeros((10,10,5),dtype=np.int64)
    freq=np.zeros((10,6561),dtype=np.int64)
    trace=[];flags=[];blocks=[];checks=[];audit=[];ledger_wins=[];extra=[]
    first,repeat=[json.loads((src/(v+'.json')).read_text()) for v in ('first','repeat')]
    for i in range(100):
        start=FIRST+1000000*i
        def file(name):return src/f'{i:02}.{name}'
        stats=np.zeros_like(st);c=np.zeros_like(cw)
        for a in arr(file('stats')):stats[a[0]]+=a[1:]
        for a in arr(file('cells')):c[a[0],a[1]]+=a[2:]
        for m,j,k in arr(file('freq')):freq[m,j]+=k
        assert (c[:,:,2:].sum(2)==1000000).all()
        assert (c[:,0,0]+c[:,8,0]==4096000000).all() and (c[:,9,0]==2048000000).all()
        st+=stats;cw+=c
        qa=np.loadtxt(file('audit'));audit.append(qa)
        for r in file('flags').read_text().splitlines():
            n,m,y=map(int,r.split())
            assert start<=n<start+1000000 and abs(y-10000)>600
            flags.append([n,m,y])
        assert first[i]['start']==repeat[i]['start']==start
        assert first[i]['sha256']==repeat[i]['sha256'] and first[i]['threads']!=repeat[i]['threads']
        mask=np.fromfile(aux/f'{i}.mask',dtype=np.uint8)
        assert len(mask)==1000000
        nfit=0
        for j in range(2):
            lo=start+500000*j
            fn,raw,packed=repeat[i]['ledger'+str(j)]
            path=ledger(lo)
            d=path.read_bytes()
            assert path.name==fn and hashlib.sha256(d).hexdigest()==packed
            data=gzip.decompress(d)
            assert hashlib.sha256(data).hexdigest()==raw and len(data)==3000000
            checks.append([lo,lo+499999,fn,raw,packed])
            rows=np.frombuffer(data,dtype='<i2').reshape(-1,3)
            a,b,z=rows.T
            assert (z>=0).all() and (z<=255).all() and (abs(a)<=10000).all() and (abs(b)<=10000).all()
            h=mask[500000*j:500000*(j+1)]
            assert np.array_equal((h&7), (z&1)+((z>>2)&2)+((z>>3)&4))
            assert not ((h&8>0)&(z&1==0)).any()
            assert not ((z&16>0)&(h&8==0)).any()
            nfit+=int((h&8>0).sum())
            for k,x in enumerate((a,b,a+b)):
                ledger_wins.append([i,k,int((x>0).sum()),int((x==0).sum()),int((x<0).sum()),int(x.sum())])
            extra.append([int((z&33==33).sum()),int((z&68==68).sum()),int((z&1>0).sum()),int((z&2>0).sum()),int((z&4>0).sum()),int((z&8>0).sum()),int((z&16>0).sum()),int((z&128>0).sum()),int((z&5==5).sum())])
        assert np.array_equal(np.sum(extra[-2:],0),[stats[5,6],stats[8,6],stats[5,3],stats[4,3],stats[8,3],stats[5,4],stats[8,4],stats[3,3],qa[0]])
        for k,(m,l) in enumerate([(5,0),(8,5),(8,0)]):
            assert 2*(ledger_wins[-6+k][-1]+ledger_wins[-3+k][-1])==c[m,0,1]-c[l,0,1]
        blocks.append([start,start+999999,stats[5,3],stats[5,6],stats[4,3],stats[8,3],stats[5,4],stats[8,4],nfit])
        for m in range(10):trace.append([start,RULES[m],*stats[m],*c[m].ravel()])
    qa=np.array(audit);t=np.loadtxt(aux/'stress.txt',ndmin=2)
    ext=t.sum(0).astype('int64')
    assert sum(row[-1] for row in blocks)==ext[1]==ext[5]==sum(ext[12:268])
    assert ext[0]==st[5,3]==sum(ext[268:]) and ext[4]==st[5,13] and ext[6]==st[5,4]
    assert (freq.sum(1)==N).all() and len(flags)==st[:,11].sum()
    for m in range(10):assert st[m,11]==sum(k==m for n,k,y in flags)
    assert max(abs(cw[:,9,1]/(20000*N)-.5))<=.001
    assert qa[:,7].max()<=2e-14 and t[:,11].max()<=2e-14
    winners=sorted(flags)
    write('null_flags','phase method numerator_20000 fraction',[[n,RULES[m],y,y/20000] for n,m,y in winners])
    write('checksums','first last file raw_sha256 gzip_sha256',checks)
    write('blocks','first last pooled_pass pooled_pass_subgroup_loss local_pass learned_pooled_pass pooled_all learned_pooled_all exploratory_all',blocks)
    mcols='covered_cells any_defer sum_min4096 primary all_four cell_loss primary_cell_loss worst_improves worst_ties beats_pattern ties_pattern flags erased swapped moved improved'
    write('block_counts','start rule '+mcols+' '+' '.join(f'w{j+1}_{v}' for j in range(10) for v in ['sum4096','sum20000','wins','ties','losses']),trace)
    summaries=[];worlds=[];tables=[];comparisons=[]
    for m,name in enumerate(RULES):
        s=st[m];c=cw[m];e=c[:,0]/(4096*N);o=c[:,1]/(20000*N)
        summaries.append([name,s[0]/(8*N),s[1],int((freq[m]>0).sum()),*s[3:9],N-s[7]-s[8],*s[9:11],*s[12:16],e[:8].mean(),s[2]/(4096*N),e[:8].min(),o[:8].mean(),s[11]])
        for j,w in enumerate(WORLDS):worlds.append([name,w,e[j],o[j],o[j]-e[j],*c[j,2:]])
        for j in np.flatnonzero(freq[m]):tables.append([name,maskstr(j),freq[m,j]])
    for k,x in enumerate(['Pooled minus Keep','Learned pooled minus Pooled','Learned pooled minus Keep']):
        win,tie,loss,total=np.sum([a[2:] for a in ledger_wins if a[1]==k],axis=0)
        assert win+tie+loss==N
        comparisons.append([x,win,tie,loss,total/(10000*N)])
    write('sample_comparisons','original_comparison wins ties losses mean_sample_gain',comparisons)
    write('methods','rule coverage any_defer tables primary all_four cell_loss primary_cell_loss worst_improves worst_ties worst_losses beats_pattern ties_pattern erased swapped moved improved expected_mean mean_minimum min_mean sample_mean flags',summaries)
    write('worlds','rule condition expected sample difference wins_vs_keep ties losses',worlds)
    write('tables','rule action count',tables)
    write('exploratory_masks','action successes',[[maskstr(j,2),v] for j,v in enumerate(ext[12:268]) if v])
    write('thresholds','percent_exchanged pooled_pass_still_no_loss',[[j,ext[268+j:].sum()] for j in range(101)])
    measure=dict(first=FIRST,last=LAST,settings=N,test_cases=N*100000,training_cases=N*2048,
        exact_and_learned_pass=int(qa[:,0].sum()),exact_only=int(qa[:,1].sum()),learned_only=int(qa[:,2].sum()),
        pooled_beats_local=int(qa[:,3].sum()),pooled_pass_not_local=int(qa[:,4].sum()),
        max_absolute_sample_error=qa[:,5].max()/81920000,max_null_error=qa[:,6].max()/20000,
        largest_pooled_null_error=max(abs(cw[:,9,1]/(20000*N)-.5)),flag_rows=len(winners),
        flagged_phases=len(set(n for n,m,y in winners)),sphere_max_error=qa[:,7].max(),
        exploratory=dict(pass_count=int(ext[1]),mean_pass_gain_over_keep=ext[2]/(2048*ext[1]),mean_pass_cost_vs_pooled=ext[3]/(2048*ext[1]),
        first_pass=FIRST+int(t[:,7].min()),largest_gain_vs_both=t[:,8].max()/2048,
        first_largest=FIRST+int(t[t[:,8]==t[:,8].max(),9].min()),worst_cell_change=t[:,10].min()/256,
        passes_with_cell_loss=int(ext[5]),margin_sphere_error=t[:,11].max()))
    (OUT/'audit.json').write_text(json.dumps(measure,indent=2,default=float)+'\n')
    print(json.dumps(measure,default=float,indent=2))
    print('seconds',time.monotonic()-clock)
if __name__=='__main__':main(*(Path(x) for x in sys.argv[1:]))
