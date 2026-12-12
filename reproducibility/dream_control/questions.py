"""Ten different first words within each set. Numbers in prompts specify settings."""
START=305205
NAMES=['insight','volition','timing','dialogue','limits']
TITLE=['Recognizing and influencing a dream','What counts as control','Imagery around sleep onset',
       'Responding during lucid REM','What is missing from the reports']
PARAMS=[['A cutoff','B cutoff','A shift','B shift','overlap fraction'],
        ['weight row'],['early s','late s','omit day','weight','early missing credit','late missing credit'],
        ['DE','FR','NL','ambiguous thirds','silent thirds'],
        ['stratum','weight','impression credit','negative credit','assumed ability']]
STRESS=['decrease A and increase B by 50 respondents, then reverse those shifts',
        'move halfway to equal weights, then separately remove the largest weight',
        'favor the early time, then the late time, by changing each missing credit by 0.10 with clipping',
        'exclude the French team, then separately equalize task shares within each team',
        'decrease, then increase, the hypothetical ability rate by five percentage points']
KIND=['Survey sensitivity calculation','Alternative weights on six published group means',
      'Sleep-onset report sensitivity calculation','Scored signal and hypothetical response calculation',
      'Logical bounds with an unobserved ability']
QUESTIONS=[
[
('How many people would clear each frequency cutoff','A','B'),
('Where can the joint count lie given these margins','minimum','maximum'),
('Are both answers frequent more often than neither','both','neither'),
('Which cutoff is more often passed alone','A only','B only'),
('Does disagreement exceed agreement','different','same'),
('Among people above one cutoff what fraction also clear the other','B given A','A given B'),
('Relative to independence how large is the overlap','paired','independent'),
('Beyond the forced minimum how many clear only A','A only','minimum'),
('Could every B-positive answer fit inside A in this pairing','B only','zero'),
('Without frequent B how common is A compared with when B is frequent','A given no B','A given B')],
[
('Which state scores higher on this definition of control','waking','lucid'),
('Does lucidity outrank ordinary dreaming','lucid','nonlucid'),
('Compared with ordinary dreams how does waking score','waking','nonlucid'),
('Between planning and acting which contribution is larger','planning lead awake','acting lead lucid'),
('How do the contributions favoring each state balance','awake leads','lucid leads'),
('Is the lucid composite closer to waking than to ordinary dreaming','gap to waking','gap to nonlucid'),
('Using all six scores which state is nearer to lucid dreaming','distance to waking','distance to nonlucid'),
('After removing overall size which profile is nearer to lucid dreaming','chord to waking','chord to nonlucid'),
('For the waking profile which dream profile is farther in raw space','to nonlucid','to lucid'),
('Once only direction remains which dream profile is farther from waking','to nonlucid','to lucid')],
[
('When is the theme share higher under these assumptions','late','early'),
('Restricting to usable reports which time has a higher theme rate','late usable','early usable'),
('Are reports more often usable at the later delay','late usability','early usability'),
('Counting unusable reports as negative which time leads','late minimum','early minimum'),
('Supposing every unusable report carried the theme which time leads','late maximum','early maximum'),
('Must the later rate exceed the earlier rate under every completion','late minimum','early maximum'),
('Could any completion give the later rate an advantage','late maximum','early minimum'),
('Where does imputing unusable reports change the rate more toward positive','late shift','early shift'),
('At which time are the included days less consistent','late range','early range'),
('Across days which direction is more common','late higher','early higher')],
[
('Do correct signals outnumber wrong signals across attempts','correct','wrong'),
('How often are signals definite versus unresolved','definite','unresolved'),
('Which contributes more to unresolved attempts','ambiguous','silent'),
('By restricting to definite answers how much does the rate increase','given definite','all attempts'),
('Under these hidden-answer credits what share could be internally correct','scenario','verified'),
('Between unclear and absent signals which adds more hypothetical successes','ambiguous credit','silent credit'),
('Would the credited share exceed its complement','credited','remaining'),
('Where are the extremes if unresolved trials can go either way','ceiling','floor'),
('Excluding only silence gives what rate relative to excluding all unresolved trials','non-silent','definite'),
('Can the assumed internal rate reach the observed conditional rate','scenario','given definite')],
[
('What is the credited experience rate beside the assumed ability rate','credited','ability'),
('Where could their joint probability lie','minimum','maximum'),
('How much credited experience could occur without the ability','minimum','maximum'),
('Conversely how often could the ability occur without credited experience','minimum','maximum'),
('Under the marginals what fraction could have neither','minimum','maximum'),
('Above the minimum how much overlap would independence predict','independent','minimum'),
('Compared with independence how high could overlap go','maximum','independent'),
('Across all pairings what disagreement range remains','minimum','maximum'),
('Which unmatched group is mathematically unavoidable','experience only floor','ability only floor'),
('Does the credited rate differ from counting all reported impressions','credited','recorded')]
]
UNITS=[['people']*5+['fraction','people','people','people','fraction'],
       ['points']*7+['chord','points','chord'],['fraction']*10,['fraction']*10,['fraction']*10]
WHO=['People answering paired frequency questions in a 16-country survey',
     'Ten frequent lucid dreamers who rated three states',
     'Sixteen participants in the trained group of a nap study, with repeated reports',
     'Four research teams recording answers from lucid dreamers',
     'Participants with coded reports in one study and stage']
WHEN=['Recalled frequencies during the pandemic','Ratings of waking, lucid and nonlucid states',
      'Probes after recorded stage 1 onset','Communication attempts in signal-verified lucid REM periods',
      'Reports after a probe or awakening, grouped by the preceding recorded stage']
LIMIT=['Different frequency answers cannot count failed attempts in a dream.',
       'A composite ranking depends on what it rewards. These means cannot recover individual rankings.',
       'A repeated theme cannot date the loss of voluntary control.',
       'An absent signal cannot distinguish no experience from a missed cue or failed response.',
       'The ability is unmeasured. Bounds alone cannot establish a minimum number of layers.']
METHOD=['Intersect two margins within the possible count bounds, then partition the sample',
        'Apply the specified weights to mean ratings and compare raw and normalized profiles',
        'Compare day-by-delay counts, separating unusable reports from negatives',
        'Reweight published counts and vary credit on unresolved trials',
        'Apply the sharp overlap bounds to a credited report rate and an assumed ability rate']
GATE=['Both shifted counts are strictly between zero and the sample size',
      'The six weights sum to one and each weighted profile has positive length',
      'Both times have usable reports on every retained day',
      'Correct and incorrect counts give a nonempty set of definite answers',
      'Both marginals lie in the unit interval and a complete report subset exists']
NEXT=['Obtain attempt, success and confidence for the very same episode.',
      'Ask separately about making a plan, remembering it and carrying it out.',
      'Measure voluntary edits and spontaneous changes at the same delays.',
      'Pair the in-sleep signal with an immediate account of cue detection and intent.',
      'Measure the missing ability on the same probe before making a necessity claim.']


def explain(b,q,setting):
    return QUESTIONS[b][q][0]+' ('+', '.join(f'{k} {v}' for k,v in zip(PARAMS[b],setting,strict=True))+')?'
