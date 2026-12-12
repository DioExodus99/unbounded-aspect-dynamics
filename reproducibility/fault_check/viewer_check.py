"""Node parity checks of the self-contained reader, using simple document stubs."""
from model import *
import subprocess
script=(OUT/'Explorer.html').read_text().split('<script>')[1].split('</script>')[0]
ids=[FIRST+600000*f+(f%6)*100000+8376 for f in range(50)]+[FIRST,6614695,10000000,20000000,30000000,LAST]
prep="const fake={}; const document={getElementById:k=>fake[k]??={value:0}};\n"
tail="""
if(!fake.record.innerHTML.includes('10,000,000'))throw Error('initial');
fake.prev.onclick();fake.next.onclick();fake.mode.onclick();
if(!fake.scores.innerHTML.includes("Exact percentages"))throw Error('mode');
fake.rate.value=0;fake.rate.oninput();
if(!fake.comparison.innerHTML.includes((100*(cur.clean(0)[0]-cur.clean(0)[5])).toFixed(4))) throw Error("slider");
console.log(JSON.stringify(ids.map(solve)));
"""
out=json.loads(subprocess.check_output(['node'],text=True,input=prep+script+'\nconst ids='+json.dumps(ids)+';\n'+tail))
for n,item in zip(ids,out,strict=True):
    f,i=divmod(n-FIRST,600000)
    q,v,e,c=solve(f,i)
    hist=replay([n-FIRST],q)
    hits,cover=sampled(hist,v)
    assert item['n']==n and np.array_equal(hist[0],item['hist']),n
    assert np.array_equal(pack(hits)[0],read((n-FIRST)//300000)[(n-FIRST)%300000]),n
    for a,b in [(e[0],item['exact']),(hits[0]/20000,item['rows']),(cover[0]/10000,item['cover']),(c[0],item['ec'])]:
        assert np.max(abs(a-b))<EPS,n
print('Viewer parity, slider and navigation passed.',len(ids),'phases')
