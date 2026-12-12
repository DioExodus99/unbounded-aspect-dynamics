"""Materialize the eight perspectives and evidence gate for any numbered result."""
from pathlib import Path
import csv
import gzip
import sys
from questions import (START,NAMES,TITLE,STRESS,QUESTIONS,WHO,WHEN,LIMIT,METHOD,
                       GATE,NEXT,explain)

BASE = Path(__file__).resolve().parents[2]/'results/ion_trigger'


def records(b,base=BASE):
    with gzip.open(base/(NAMES[b]+'.tsv.gz'),'rt') as stream:
        yield from csv.DictReader(stream,delimiter='\t')


def card(row,root):
    n = int(row['phase'])
    b = (n-START)//20000
    q = int(row['q'])-1
    k = row['setting'].split(',')
    question = explain(b,q,k)
    _,a,c = QUESTIONS[b][q]
    source = 'computed model' if b in (0,4) else 'secondary EEG calculation'
    gate = (f"Root {root['phase']}. "+explain(b,0,k)+
            f" {GATE[b]}. Parent difference {root['delta']} {root['unit']}.")
    why = (f"{a} = {row['A']} and {c} = {row['B']} ({row['unit']}). "+
           f"Difference {row['delta']}. All four checks computed.")
    stress = (f"Under {STRESS[b]} the differences are {row['stress1']} and {row['stress2']}.")
    if b==3:
        stress += f" Under the alternate setting the difference is {row['alt_delta']}."
    relation = 'ties' if abs(float(row['delta']))<=1e-10 else (
        'exceeds' if float(row['delta'])>0 else 'falls below')
    stop = NEXT[b] if q==9 else f'Next comparison {n+1} uses the same root evidence.'
    return [f"{n} · {TITLE[b]} · {source}",gate,'Who? '+WHO[b]+'.','What? '+question,
            'Where? '+row['setting']+' in '+NAMES[b]+'.tsv.gz.','Why? '+why,
            'When? '+WHEN[b]+'.','How? '+METHOD[b]+'. DNE = ('+
            ', '.join(row[t] for t in ('X','Y','Z'))+').',
            'If? '+stress,'Can? '+a+' '+relation+' '+c+' numerically. '+LIMIT[b]+' '+stop]


if __name__=='__main__':
    n = int(sys.argv[1])
    if not START<=n<START+100000:
        raise SystemExit('Choose 205205 through 305204')
    for r in records((n-START)//20000):
        if r['q']=='1':
            parent=r
        if int(r['phase'])==n:
            print('\n'.join(card(r,parent)))
            break
