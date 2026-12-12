"""Offline JavaScript parity in Node using simple document elements."""
from model import *
import subprocess
script=(OUT/'Explorer.html').read_text().split('<script>')[1].split('</script>')[0]
ids=[FIRST+100000*f+8376 for f in range(50)]+[FIRST,*range(2000000,6000001,1000000),LAST]
prep="const fake={}; const document={getElementById:k=>fake[k]??={value:0}};\n"
tail="""
if(!fake.record.innerHTML.includes('6,000,000'))throw Error('initial');
fake.prev.onclick();fake.next.onclick();fake.mode.onclick();
if(!fake.scores.innerHTML.includes('Exact scores'))throw Error('mode');
if(!fake.response.innerHTML.includes('6.679 percentage'))throw Error('paired');
fake.rate.value=0;fake.rate.oninput();
if(!fake.response.innerHTML.includes('-3.209 percentage'))throw Error('unpaired');
console.log(JSON.stringify(ids.map(solve)));
"""
out=json.loads(subprocess.check_output(['node'],text=True,input=prep+script+'\nconst ids='+json.dumps(ids)+';\n'+tail))
for n,item in zip(ids,out,strict=True):
    f,i=divmod(n-FIRST,100000)
    w=profiles(f,i)
    hist=sample([n-FIRST],w)
    decisions0=decisions(w[:,0])
    y,c=decode(hist,decisions0)
    assert item['n']==n and np.array_equal(hist[0],item['hist']),n
    assert np.array_equal(encode(y,c)[0],stored(f)[i]),n
    for a,b in [(metrics(w,decisions0)[0][0],item['exact']),(y[0]/20000,item['rows']),(c[0]/10000,item['coverage'])]:
        assert np.max(abs(a-b))<EPS,n
print('Viewer parity, slider and navigation passed.',len(ids),'phases')
