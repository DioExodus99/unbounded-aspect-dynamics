"""Leading question. All calculations are finite and synthetic. Run with Python 3.10+."""
from collections import Counter
from itertools import combinations,product
from pathlib import Path
import csv,json,math
HERE=Path(__file__).resolve().parent
def table(name,cols,rows):
    with (HERE/name).open('w',newline='',encoding='utf-8') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(cols.split())
        out.writerows(rows)

def access():
    # An agent's three binary left/right observations, then a delayed location cue.
    # Each possible message has a deterministic response for each of the three
    # cues, hence can be specified as one three-bit word. A codebook suffices.
    x=list(product([0,1],repeat=3))
    rows=[];sizes=[];tested=0
    def label(v):return ''.join(map(str,v))
    for k in range(1,9):
        losses=Counter();best=25;witness=None
        for book in combinations(x,k):
            tested+=1
            assigned=[min(book,key=lambda b:sum(i!=j for i,j in zip(w,b))) for w in x]
            errors=sum(a[i]!=b[i] for i in range(3) for a,b in zip(x,assigned))
            check=sum(min((int(label(a),2)^int(label(b),2)).bit_count() for b in book) for a in x)
            assert errors==check
            losses[errors]+=1
            if errors<best:best=errors;witness=book
        assert sum(losses.values())==math.comb(8,k)
        rows.append((k,24-best,best,losses[best],sum(losses.values()),' '.join(map(label,witness))))
        sizes.append(24-best)
    assert sizes==sorted(sizes) and sizes[0]==12 and sizes[1]==18
    assert sizes[-2:]==[23,24] and tested==255
    table('access.csv','states max_correct_of_24 errors optimal_books all_books example_decoder',rows)
    # Rival 1 has eight internal states and no accessible external signal.
    # Rival 2 saves one internal state and reads an outside record after cue.
    # Rival 3 sees the cue early, so a single bit suffices.
    trials=[]
    for word in x:
        for i in range(3):
            late=word[i]
            stored_msg=label(word)
            inside=int(stored_msg[i])
            outside=word[i]
            early_msg=word[i]
            disrupted=0
            trials.append([stored_msg,i+1,late,inside,outside,early_msg,disrupted])
    assert len(set(t[0] for t in trials))==8 and len(set(t[5] for t in trials))==2
    assert all(t[2]==t[3]==t[4]==t[5] for t in trials)
    assert sum(t[2]==t[6] for t in trials)==12
    table('routes.csv','word cue target internal outside early_answer outside_erased_to_zero',trials)
    return sizes

def unknown_labels():
    # Fix the measured feature and report. Count unobserved, hypothetical
    # experience assignments under an imposed upper bound on disagreements.
    f=tuple([False]*16+[True]*16)
    observed=f
    rows=[]
    for radius in [0,1,2]:
        outcomes=Counter()
        for k in range(radius+1):
            for changed in combinations(range(32),k):
                y=tuple((not r if i in changed else r) for i,r in enumerate(observed))
                assert sum(a!=b for a,b in zip(observed,y))==k
                nec=all((not e) or p for e,p in zip(y,f))
                suf=all((not p) or e for e,p in zip(y,f))
                outcomes[nec,suf]+=1
        counts=[outcomes[v] for v in [(True,True),(True,False),(False,True),(False,False)]]
        assert counts==[[1,0,0,0],[1,16,16,0],[1,136,136,256]][radius]
        assert sum(counts)==sum(math.comb(32,i) for i in range(radius+1))
        rows.append([radius,32-radius,sum(counts),*counts])
    table('labels.csv','max_mismatches min_report_agreements possibilities both necessary_only sufficient_only neither',rows)

def power():
    rows=[]
    for p in (8,13):
        u,v=3*p-9,2*p-4
        a,b=3*p-u,2*p-v
        assert a==9 and b==4 and min(u,v)>=0
        rows.append([p,u,v,a,b,a-b,50*p])
    assert rows[0][3:6]==rows[1][3:6] and rows[1][-1]-rows[0][-1]==250
    table('balance.csv','cycles leak_Na leak_K net_Na net_K net_charge_equivalents ATP_pW',rows)

def main():
    scores=access()
    unknown_labels();power()
    record={
    'n':0,
    'question':'Can an external mathematical observer reconstruct the physical conditions necessary for an internal point of view without directly accessing that point of view?',
    'answer':'Partly. An observer can prove what a defined ability requires under explicit physical and information constraints. These records do not identify which physical properties are necessary or sufficient for subjective experience.',
    'checks':[
    'Physical balance. Two ideal pump models have the same net flows and ionic current. The energy supply is 400 pW in one and 650 pW in the other. Net flow alone cannot fix chemical power.',
    f'Delayed choice. A system sees three left or right locations before it learns which one to recall. Across all 255 possible sets of distinct response patterns, seven memory states achieve at most {scores[6]}/24 correct. Eight can attain {scores[7]}/24 when the only route across the delay is that memory.',
    'Alternative routes. An accessible external copy gives the same 24 answers with one internal delay state. Giving the question early permits two. The behavior alone cannot locate the memory.',
    'Subjective attribution. In 32 invented cases a physical marker matches every report. If one report may differ from experience, 33 possible assignments remain. Some violate necessity and others violate sufficiency. With two possible disagreements, 256 assignments violate both together.'],
    'limit':'The memory bound concerns exact, reliable access in a specified task. The hypothetical experience labels test what the premises entail. No observed trial supplies ground truth for those labels or establishes the presence or absence of a subject.'}
    (HERE/'questions.json').write_text(json.dumps([record],indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
if __name__=='__main__':main()
