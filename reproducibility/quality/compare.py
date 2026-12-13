"""Compare all three sample streams and raw ledger hashes with the release."""
from model import *
ref=json.loads((OUT/'runtime.json').read_text())
for mode in ['first','repeat','confirm']:
    src=Path(sys.argv[2 if mode=='confirm' else 1])
    data=json.loads((src/(mode+'.json')).read_text())
    assert len(data)==len(ref[mode])==100
    for i,(a,b) in enumerate(zip(data,ref[mode])):
        assert a['start']==b['start']==FIRST+i*1000000 and a['sha256']==b['sha256']
        if mode=='repeat':
            for j in ['ledger0','ledger1']:assert a[j][:2]==b[j][:2]
print('All 300 sample digests and 200 raw ledger hashes match the release.')
