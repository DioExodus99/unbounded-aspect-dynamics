"""Offline JavaScript parity test. Uses Node 22+ and a minimal DOM stub."""
from ledgers import *
import json,subprocess
src=(OUT/'Explorer.html').read_text().split('<script>')[1].split('</script>')[0]
ids=[405205,427645,493834,595205,712098,898080,905204]
front="""
const tags={};
const document={getElementById:(name)=>tags[name]??=( {value:'',textContent:'',innerHTML:''} )};
"""
end="""
await new Promise(r=>setTimeout(r,300));
if(!tags.result.innerHTML.includes('595,205'))throw Error(tags.status.textContent);
tags.id.value='905204';
tags.choose.onsubmit({preventDefault:()=>{}});
await new Promise(r=>setTimeout(r,100));
if(!tags.next.disabled||!tags.result.innerHTML.includes('905,204'))throw Error('last');
tags.prev.onclick();
await new Promise(r=>setTimeout(r,100));
if(!tags.result.innerHTML.includes('905,203'))throw Error('previous');
console.log(JSON.stringify(numbers.map(n=>replay(n).counts)));
"""
out=subprocess.check_output(['node','--input-type=module'],text=True,input=front+src+'\nconst numbers='+json.dumps(ids)+';\n'+end)
for n,vals in zip(ids,json.loads(out),strict=True):
    f,i=divmod(n-START,10000)
    assert np.array_equal(np.array(vals).reshape(10,2,6),read(f)[i])
print('7 replays x 120 counts, rendering strings and navigation logic passed')
