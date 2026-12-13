"""Validate the exact script embedded in Explorer.html under Node with a small DOM stub."""
from model import *
import subprocess
html=(OUT/'Explorer.html').read_text()
js=html.split('<script>')[1].split('</script>')[0]
tests=sorted(set([FIRST+1000000*i for i in range(100)]+[LAST,97125512,97152576,100000000,36005468,100015054]))
stub="""
const assert=require('node:assert/strict')
const elements={cond:{value:'0'},mix:{value:'25'}};
const document={getElementById(id){return elements[id]??={}},querySelectorAll(s){return []}}
"""
after="""
for (let n of TESTS){
 show(n)
 console.log(JSON.stringify(current))
}
show(first);assert.ok($('prev').disabled);$('next').onclick();assert.equal(current.n,first+1);
show(last);assert.ok($('next').disabled);$('prev').onclick();assert.equal(current.n,last-1)
const go=value=>{$('number').value=value;$('lookup').onsubmit({preventDefault(){}})}
go('hello');assert.ok($('problem').textContent);
go('100,000,000');assert.equal($('problem').textContent,'');assert.ok($('verdict').textContent.includes('passes'))
assert.ok($('limit').textContent.includes('35.71%'))
$('cond').value='9';$('cond').onchange();assert.ok($('methods').innerHTML.includes('50.00%'))
$('mix').value='100';$('mix').oninput();assert.ok($('sweep').innerHTML.includes('-21.09'))
"""
out=subprocess.check_output(['node','-'],input=stub+js+after.replace('TESTS',json.dumps(tests)),text=True).splitlines()
assert len(out)==len(tests)
for n,line in zip(tests,out):
    a=json.loads(line);d=solve(n)
    for key in ['p','y','a']:assert np.array_equal(a[key],d[key]),(n,key)
    assert np.array_equal(a['q'],d['cal'])
    assert np.array_equal(a['e'],d['e']/4096) and np.array_equal(a['o'],d['o']/20000)
    assert np.array_equal(a['pass'],d['ok'])
    assert np.array_equal(a['alt'],alternative(d)[1]) and a['limit']==boundary(d)[2]
print(len(tests),'JS replays plus navigation, threshold and condition controls passed')
