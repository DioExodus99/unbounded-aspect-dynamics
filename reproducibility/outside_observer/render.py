"""Deterministic public Markdown, JSON and HTML for the 101 outside-observer questions."""
from pathlib import Path
import json,re
import diagnostics
START=2609739519
CHAPTERS=[
 ('central',0,0,'The main question','Proof and counterexamples','When can an outside observer infer a requirement for a defined ability?'),
 ('pump',1,20,'What the energy budget permits','Physical model','An ideal sodium–potassium pump can spend more energy while leaving both net ion flows unchanged. Rates here are synthetic.'),
 ('paths',21,40,'What the contact history reveals','Archived simulations','Two selected rotary sodium motor simulations supply 1,000 retained checkpoints. A contact counts a nearby oxygen atom. This motor differs from the sodium–potassium pump.'),
 ('signals',41,60,'Perception and reporting','Synthetic measurement models','A visual cue could affect a location report through felt location, response bias or both. S is a hypothetical sensory change, U is a change in reporting and W is their sum.'),
 ('people',61,80,'What people reported','Human data reanalysis','These are retrospective comparisons of published task summaries. Reported visibility, decisions and electrical activity are separate outcomes.'),
 ('causal',81,100,'Memory, access and perspective','Finite models','Fully specified devices show how timing, alternative routes and assumptions about access change the conclusions. No device is assigned a verified subjective state.')]
def filename(lo,hi):
    return str(START+lo)+('' if lo==hi else '-'+str(START+hi))+'.md'
def phase_range(lo,hi):
    return f'{START+lo:,}'+('' if lo==hi else f'–{START+hi:,}')
def at(n):
    return next(filename(l,h)+f'#phase-{START+n}' for _,l,h,_,_,_ in CHAPTERS if l<=n<=h)
def safe(s):
    # Keep arithmetic signs intact in GitHub Markdown.
    return re.sub(r'([*<>])',r'\\\1',s)
def assemble(work,folder=None):
    extra=diagnostics.load_observer(work,folder or work.parents[1]/"results"/"outside_observer")
    records=[];pages={};files={}
    idx=['# The outside observer','',
         '**Can a third-person observer establish what an internal point of view requires?** Start with the main question, then follow 100 tests of the assumptions behind the answer. Each record has an answer, four checks and a limit.','',
         '[Research summary](../../results/outside_observer/README.md) · [Reproduce the calculations](../../reproducibility/outside_observer/README.md) · [All phases](../README.md)','',
         'The numbers continue the project ledger. The public index skips 2,041,194,879–2,609,739,518. Those identifiers are outside this release. This collection includes 101 questions and 404 checks. Repeated use of a record adds no new participants or observations.','']
    for i,(key,lo,hi,title,evidence,explain) in enumerate(CHAPTERS):
        data=json.loads((work/key/'questions.json').read_text(encoding='utf-8'))
        assert [t['n'] for t in data]==list(range(lo,hi+1)),key
        prefix=filename(lo,hi)
        idx+=['## '+title,'',f'{evidence} · [Open the chapter]({prefix})','']
        page=['# '+title,'',f'**{evidence}** · {phase_range(lo,hi)}','',explain,'',
              f'[All 101 questions](README.md) · [Methods](../../reproducibility/outside_observer/{key}/README.md) · [Calculation](../../reproducibility/outside_observer/{key}/run.py)','']
        for q in data:
            assert set(q)=={'n','question','answer','checks','limit'} and len(q['checks'])==len(set(q['checks']))==4
            assert q['question'].endswith('?')
            assert all(isinstance(v,str) and v.strip() and '\n' not in v for v in (q['question'],q['answer'],q['limit'],*q['checks']))
            n=q['n'];code=START+n
            entry=dict(phase=code,chapter=key,evidence=evidence,**q)
            entry["diagnostic"]=extra(q,key)
            records.append(entry)
            idx.append(f"- [{code:,} · {safe(q['question'])}]({at(n)})")
            page+=[f'## Phase {code}','',f"**{safe(q['question'])}**",'',safe(q['answer']),'']
            page+=[f"**Four checks** · {evidence}",""]
            page+=[f"{j}. {safe(v)}" for j,v in enumerate(q['checks'],1)]
            page+=['',f"**Limit**  {safe(q['limit'])}",'']
            page+=diagnostics.markdown(entry['diagnostic'],safe,n)
            if n<100:page+=[f"[Next question · {START+n+1:,}]({at(n+1)})",""]
            else:page+=["This completes the series. The proposed link to an experience still needs independent evidence.",""]
        idx+=['']
        nav=[]
        if lo:nav.append(f'[Previous question]({at(lo-1)})')
        nav.append('[All questions](README.md)')
        if hi<100:nav.append(f'[Next question]({at(hi+1)})')
        page+=[' · '.join(nav),'']
        pages[prefix]='\n'.join(page)
    assert [x['phase'] for x in records]==list(range(START,START+101))
    assert len({x['question'].strip().casefold() for x in records})==101
    pages['README.md']='\n'.join(idx)
    for n,s in pages.items():files['phases/outside_observer/'+n]=s
    files['results/outside_observer/records.json']=json.dumps(records,ensure_ascii=False,indent=2)+'\n'
    template=(work/'reader.template.html').read_text(encoding='utf-8')
    assert template.count('__DATA_JSON__')==1
    files['results/outside_observer/Reader.html']=template.replace('__DATA_JSON__',json.dumps(records,ensure_ascii=False).replace('<',r'\u003c'))
    return files
if __name__=='__main__':
    work=Path(__file__).resolve().parent
    for name,body in assemble(work).items():
        p=work.parents[1]/name
        p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(body,encoding='utf-8',newline='\n')
