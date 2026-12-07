"""Download only the public BrainVision byte ranges needed for the paired EEG pilot."""
import argparse
import csv
import hashlib
import re
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen

from records import gabor_records, matched_pairs

HERE=Path(__file__).resolve().parent
KEYS=["person","pair","seen","onset_sample","byte_start","byte_end","etag","sha256"]
ETAGS={10:"b37e54566f3ad44a8f4911d1ab8b2ac8-2",11:"b1c7fea9b8e1b88987d7602c76729e03-2",
       12:"633878dc8a1a0e273f25d48dce827846-2",13:"3df9f22cd5f0dd08eea7f1f79cb18756-2",14:"a083400b7ece5dac8719b9abec99950a-2"}


def filename(person,rank,seen):
    return f"s{person}_pair{rank:02d}_seen{seen}.bin"


def header(root,person):
    text=(root/f"sub-{person}.vhdr").read_text(encoding="utf-8-sig")
    assert all(x in text for x in ("DataOrientation=MULTIPLEXED","SamplingInterval=1000","BinaryFormat=IEEE_FLOAT_32","NumberOfChannels=63"))
    channels=re.findall(r"(?m)^Ch(\d+)=(\w+),[^,]*,([.\d]+),µV\s*$",text)
    assert [int(i) for i,_,_ in channels]==list(range(1,64))
    return channels


def acquire(behavior,cache,manifest):
    cache.mkdir(exist_ok=True,parents=True)
    work=[]
    for person,rank,a,b in matched_pairs(gabor_records(behavior)):
        header(behavior,person)
        for seen,sample in ((1,a),(0,b)):
            work.append((person,rank,seen,sample))
    def retrieve(item):
        person,rank,seen,sample=item
        path=cache/filename(person,rank,seen)
        start,stop=(sample-200)*63*4,(sample+500)*63*4-1
        etag=ETAGS[person]
        if not path.exists():
            base=f"https://s3.amazonaws.com/openneuro.org/ds005273/sub-{person}/eeg/sub-{person}_task-1_eeg.eeg"
            req=Request(base+f"?uad_epoch={start}",headers={"Range":f"bytes={start}-{stop}","If-Match":f'"{etag}"'})
            for attempt in range(4):
                try:
                    with urlopen(req,timeout=40) as response:
                        if response.status!=206 or not response.headers["Content-Range"].startswith(f"bytes {start}-{stop}/") or response.headers["ETag"].strip('"')!=etag:
                            raise ValueError("Unexpected byte range or object version")
                        body=response.read(stop-start+2)
                    assert len(body)==stop-start+1
                    path.write_bytes(body)
                    break
                except (OSError,ValueError):
                    if attempt==3: raise
                    time.sleep(attempt+1)
        data=path.read_bytes()
        assert len(data)==stop-start+1
        return (person,rank,seen,sample,start,stop,etag,hashlib.sha256(data).hexdigest())
    with ThreadPoolExecutor(max_workers=10) as pool:
        rows=list(pool.map(retrieve,work))
    with manifest.open("w") as f:
        w=csv.writer(f,delimiter="\t",lineterminator="\n")
        w.writerow(KEYS)
        w.writerows(rows)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for arg in ("behavior","cache","manifest"):
        p.add_argument(arg,type=Path)
    args=p.parse_args()
    acquire(args.behavior,args.cache,args.manifest)
