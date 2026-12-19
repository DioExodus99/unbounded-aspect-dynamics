"""Link each main result to its frozen diagnostic predictions and six conditions."""
from pathlib import Path
import csv,json
WHO={
 'central':'A hypothetical device under a delayed query, together with an observer who can restrict its information routes.',
 'pump':'An observer of modelled sodium, potassium and energy flows. No physical instrument has been calibrated in this study.',
 'paths':'The recorded local neighborhood of a tracked sodium in two selected rotary-motor simulations and a decoder of masked counts.',
 'signals':'A simulated observer or measurement channel. The sensory and report effects are stipulated.',
 'people':'Participants in earlier human studies supplied the underlying summaries. The new measurement comparison is simulated.',
 'causal':'A mathematical device and an outside observer restricted to the stated signals.'}
GATES={
 'central':'The project asks which necessary conditions can be established from an outside record.',
 'pump':'The main answer allows a physical property to be tested against alternative hidden flows.',
 'paths':'The main answer permits a reconstruction check where the hidden physical value can be revealed afterward.',
 'signals':'The main answer leaves a reported change compatible with multiple causes. Test a specific measurement assumption.',
 'people':'The main answer distinguishes an observable ability from a report. Test that distinction in archived human summaries.',
 'causal':'The main answer makes the information routes part of a claim about necessity. Vary a route or the observer’s access.'}
TIMES={
 'central':'The three observations precede the recall cue. The outside record can be removed after encoding.',
 'pump':'Use the archived thermodynamic settings or the stated synthetic time window before varying the measurement errors.',
 'paths':'Use only retained simulation times in each run. Retrospective schedule selection can use future fractions. An immediate rule cannot.',
 'signals':'Assign the model effects and allowed response process before computing the readouts. Calibration precedes the simulated comparison.',
 'people':'The source summaries were available before this reanalysis. The measurement grid was fixed after the reanalysis and before scoring.',
 'causal':'Fix the device rule and the accessible signals before comparing states or interventions.'}
def load_observer(work,folder):
    reg=json.loads((work/'registry.json').read_text(encoding='utf-8'))
    def read(fn):
        with (folder/fn).open(encoding='utf-8') as f:return {(int(x['n']),x['condition']):x for x in csv.DictReader(f)}
    scores=read('scores.csv'); paired=read('paired.csv')
    def make(rec,chapter):
        n=rec['n'];m=reg[n];key=m['chapter'];assert key==chapter and rec['question']==m['question']
        def pct(k):return scores[n,k]['correct_pct']+'%'
        r=scores[n,'ordinary'];a=paired[n,'ordinary'];net=int(a['net'])
        status='improved' if net>0 else 'reduced' if net<0 else 'tied'
        text=f"Adding Y {status} the correct count relative to X alone. It gained {int(a['gained']):,} cases and lost {int(a['lost']):,}."
        change=(f"With shared errors the correct fraction was {pct('shared')}. With selective loss it was {pct('drop')}. "
                f"Ordinary and shared readings were both wrong in {int(paired[n,'shared']['both_wrong_vs_ordinary']):,} cases.")
        clean='The two clean signals coincide.' if int(scores[n,'clean']['ties']) else 'The clean pair distinguishes these two accounts.'
        branches={
          'Who':WHO[key],
          'What':rec['question'],
          'Where':m['where'],
          'Why':rec['checks'][0],
          'When':TIMES[key],
          'How':f"X measures {m['x']}. Y measures {m['y']}. The model centers are A {tuple(m['a'])} and B {tuple(m['b'])} with resolution {tuple(m['scale'])}.",
          'If':change,
          'Can':clean+' '+text+' The broader conclusion stops at the stated limit.'}
        summary=f"Ordinary {pct('ordinary')} correct, X alone {pct('first')}. {text} {change} Spherical DNE tied the plane in all six conditions. Correct fractions count abstentions in the denominator."
        return dict(prerequisite=GATES[key],parent=m['parent'],model=m,questions=branches,summary=summary,
                    counts=[{k:v for k,v in scores[n,name].items() if k in ('condition','correct','wrong','ties','decided_pct_correct','min_pct','max_pct')} for name in ['clean','first','ordinary','shared','drop','null']])
    return make
def markdown(d,safe,n):
    m=d['model']
    parent='Root question.' if not n else '[Parent](2609739519.md#phase-2609739519) · Follow-up '+str(n)+'.'
    p=['<details>', '', '<summary>Eight perspectives, competing predictions and stress results</summary>', '',
       f"{parent} **Opening condition met.** {d['prerequisite']}",'']
    for k,v in d['questions'].items():p.extend([f'**{k}?** {safe(v)}',''])
    p.extend([f"**Account A**  {safe(m['A'])}",'',f"**Account B**  {safe(m['B'])}",'',safe(m['basis']),'',
        f"**What could change the conclusion?** {safe(m['change'])}",'',
        '**Paired measurement test** · 100,000 indexed cases shared across conditions. Both scoring methods produced the counts below. The last column gives the correct fraction across the five severity settings, with all cases in the denominator.','',
        '| Condition | Correct | Wrong | Abstained | Correct among decisions | Severity range |','|---|---:|---:|---:|---:|---:|'])
    for z in d['counts']:
        acc=z['decided_pct_correct']
        acc='Undefined' if acc=='NA' else f"{float(acc):.3f}%"
        p.append(f"| {z['condition']} | {int(z['correct']):,} | {int(z['wrong']):,} | {int(z['ties']):,} | {acc} | {z['min_pct']}–{z['max_pct']}% |")
    p+=['',d['summary'],'',f"Case IDs {n*100000:,}–{n*100000+99999:,}. [Decision rules and map](../../reproducibility/outside_observer/PLAN.md) · [Case reader](../../reproducibility/outside_observer/case.py) · [Paired counts](../../results/outside_observer/paired.csv)",'','</details>','']
    return p
