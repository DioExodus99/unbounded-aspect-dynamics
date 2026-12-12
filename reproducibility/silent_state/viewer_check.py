"""Test the offline JavaScript against archived counts and enumerated probabilities."""
from run import *
import json,subprocess
script=(OUT/'Explorer.html').read_text().split('<script>')[1].split('</script>')[0]
head="""
const elements={};
const document={getElementById:k=>elements[k]??={value:50}};
"""
tail="""
if (!elements.record.innerHTML.includes("1,000,000"))throw Error("initial");
elements.prev.onclick();elements.next.onclick();elements.mode.onclick();
if(!elements.scores.innerHTML.includes("72 records"))throw Error("table");
if(elements.ans.textContent!=="50.00%")throw Error("uncalibrated");
elements.ref.value=100;elements.ref.oninput();
if(elements.ans.textContent!=="78.50%")throw Error("orientation");
console.log(JSON.stringify(ids.map(n=>solve(n))));
"""
ids=[FIRST+i*5000+1234 for i in range(20)]+[FIRST,1000000,LAST]
reports=json.loads(subprocess.check_output(['node'],text=True,input=head+script+'\nconst ids='+json.dumps(ids)+';\n'+tail))
for n,item in zip(ids,reports,strict=True):
    b,i=divmod(n-FIRST,5000)
    f,j=divmod(n-FIRST,10000)
    assert item['n']==n
    assert np.array_equal(read(b)[i].ravel(),item['counts']),n
    assert abs(np.array(item['exact'])-experiment(f,[j])[2][0]).max()<1.e-12,n
print(len(ids),'viewer replays and reference slider checked')
