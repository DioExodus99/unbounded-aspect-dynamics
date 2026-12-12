"""Ten perspectives on each of five families of comparisons."""
START = 205205
NAMES = ['ions','time','space','dreams','memory']
TITLE = ['Ion gradients and pump work','Timing of a visual response','Pattern across the scalp',
         'Dream reports and recall','Temporary signals and persistent memory']
PARAMS = [
    ['K mM','rise mM','PNa/PK','Na mM','pulse ms'],
    ['short ms','long ms','train','test','sample','held-out rank'],
    ['short ms','long ms','train','test','sample','held-out rank'],
    ['cohort','seconds','endpoint','window','train weight','width'],
    ['cue','retention','threshold','on steps','off steps']]
STRESS = ['5 and 20 ms time constants','odd and even positions in training order',
          'odd and even positions in training order','half and double squared eye distance',
          'one step less and one step more silence']
QUESTIONS = [
[
('How far does voltage shift when external K rises','high','baseline'),
('Would K alone overstate the mixed equilibrium shift','K only','mixed'),
('Does the pulse reach the limiting voltage change','peak','limit'),
('After 20 ms of recovery, how much remains of the peak','residual','peak'),
('Could continued input be distinguished from removal','removed','held'),
('Which equal concentration step has the larger peak','K','Na'),
('Can a rescaled Na change reproduce the same final voltage','K step','matched Na'),
('At equal final voltage, is pump work also equal','K step','matched Na'),
('Where does work at the new equilibrium sit relative to baseline','K step','baseline'),
('Before relaxation finishes, how different is the work','pulse end','limit')],
[
('Can P1 order these two conditions','P1','zero'),
('Does N2 retain the learned direction','N2','zero'),
('Will P3b transfer the ordering','P3b','zero'),
('Together do P1 and N2 identify the longer delay','P1+N2','zero'),
('Without N2 is the ordering correct','P1+P3b','zero'),
('Ignoring P1 do the later windows order the pair','N2+P3b','zero'),
('Across all three windows is the ordering correct','all','zero'),
('How does the full margin compare with P1','all','P1'),
('Versus N2 alone is the combined margin larger','all','N2'),
('Relative to P3b does adding both prior windows help the margin','all','P3b')],
[
('Do the full maps agree in direction','full','zero'),
('Once average voltage is removed does alignment remain','shape','zero'),
('Using only mean voltage is the ordering correct','level','zero'),
('Which signed contribution is larger','shape','level'),
('In absolute terms which component dominates','abs shape','abs level'),
('Must centered agreement survive every one-sensor omission','minimum','zero'),
('Might any one-sensor omission leave positive centered agreement','maximum','zero'),
('Are a majority of centered sensor products positive','positive share','half'),
('Within the test map does spatial variance exceed squared mean','variance','mean²'),
('For the training map which kind of power dominates','variance','mean²')],
[
('Does eye and stage context beat the training frequency','context','prior'),
('Beyond stage alone does adding eye motion reduce error','context','stage'),
('Has O1 improved on context alone','O1','context'),
('Adding C3 alone lowers error by how much','C3','context'),
('Could both scalp channels outperform context','joint','context'),
('Under square-root geometry do both channels beat context','sphere joint','context'),
('Between geometries which joint forecast has less error','sphere joint','joint'),
('With O1 present does C3 lower error','joint','O1'),
('Given C3 how much does O1 change error','joint','C3'),
('Among single-channel sphere forecasts which is better','sphere O1','sphere C3')],
[
('Is the cue strong enough to cross threshold','peak','threshold'),
('Following silence does the passive trace remain above threshold','trace','threshold'),
('When do a retained flag and a current-state detector disagree','retained','current'),
('Reversing the order of cue and silence changes the end state by how much','cue first','cue last'),
('Spreading the same total input evenly changes the final trace by how much','block','spread'),
('Changing the cue sign leaves which signed trace gap at equal unsigned output','trace gap','zero'),
('If the passive state is explicitly erased what residual disappears','retained trace','cleared trace'),
('Resetting the stored flag removes which recorded value','stored bit','cleared bit'),
('Applying one opposite pulse shifts the next trace by how much','opposite','silence'),
('Compared with the preceding decision does an opposite pulse change detection','new bit','old bit')]
]
UNITS = [['mV']*7+['kJ/mol']*3,['µV']*10,['µV²']*7+['fraction']+['µV²']*2,
         ['Brier']*10,['a.u.','a.u.','bit','a.u.','a.u.','a.u.','a.u.','bit','a.u.','bit']]
WHO = ['Two ideal ionic baths and a hypothetical Na/K pump',
       'A person held out of an averaged face or ring EEG template',
       'A person held out of a 14-sensor N2 template',
       'People with coded reports in one DREAM cohort, held out one at a time',
       'A simulated leaky unit and a binary register']
WHEN = ['At equilibrium or around a finite step, with a 20 ms recovery check',
        '100–140, 250–290 and 300–500 ms from face onset',
        '250–290 ms after the face','Two consecutive windows ending two seconds before recording ends',
        'Cue onset, offset, silent interval and optional opposite pulse']
LIMIT = ['Voltage and reversible work do not reveal experience or actual energy consumption.',
         'Physical mask delay is known. The time experience began is unknown.',
         'Scalp agreement does not identify a neural source or a viewer.',
         'Recorded answers can reflect recall and report criteria.',
         'A retained flag does not establish a point of view.']
METHOD = ['Two-cation Goldman voltage, first-order relaxation and ideal reversible transport work',
          'Project the held-out contrast on a training difference of unit length',
          'Decompose the mean sensor product into mean-voltage and centered products',
          'Compare held-out Brier scores averaged within person first, lower is better',
          'Integrate a pulse, test a threshold and compare the state with a retained crossing']
GATE = ['Both bath voltages are defined at positive concentrations',
        'The matched delay contrast and a nonzero P1 training template exist',
        'Both complete sensor maps and their full product exist',
        'Every scored case has other participants for training and a defined prior',
        'The peak and threshold are defined, including subthreshold examples']
NEXT = ['Measure ion activity, voltage and pump flux together.',
        'Obtain an independent visibility measure at matched delays.',
        'Collect independent source constraints before discussing anatomical origin.',
        'Separate immediate impression, later recall and confidence under matched sleep stages.',
        'Compare measured activity after withdrawal and reset at matched initial response.']


def explain(b,q,setting):
    return QUESTIONS[b][q][0]+' ('+', '.join(f'{k} {v}' for k,v in zip(PARAMS[b],setting,strict=True))+')?'
