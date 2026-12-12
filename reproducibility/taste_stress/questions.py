"""Specific question, two operands. Deltas always use left minus right."""
TEXT="""How often does the word qualify early on S13 versus S12|S13|S12
Which is more frequent at the start, joint selection or joint absence|both early|neither early
Do more tasters switch than agree about the beginning|switch|agree
At the finish, which recipe attracts more selections|S13 end|S12 end
Within S12, is the label more frequent at the start|S12 start|S12 end
Could S13 instead be described more frequently at the end|S13 start|S13 end
Across periods, how often do nonzero recipe preferences match or reverse|same direction|opposite
Where does a difference confined to one period occur|start only|end only
Comparing start-only labels, which recipe gets more|S12 start only|S13 start only
Between recipes, where are end-only labels more common|S12 end only|S13 end only

Among all records, does retaining an initial early label outnumber losing it|retained early|lost early
Of all tasters, how many gain an early label versus never select it early|gained early|absent twice
Which period has more switches on repetition|early switch|late switch
How does selection in both periods change between tastings|both original|both repeat
Does early-only selection persist at the same group rate|early only original|early only repeat
Can late-only selection distinguish the two occasions|late only original|late only repeat
When both answers are tracked, how often do both persist or both change|stable pair|both switch
If both periods change, which direction pattern accounts for more records|together|opposed
Where do complete shifts of period go more often|early to late|late to early
Across both tastings, is an exclusive early pattern more common than an exclusive late one|early twice|late twice

What signed state remains at the end of bin four|compensated|simple
Before the second pulse, how much is captured by the shifted clock|compensated|simple
Does compensation reduce absolute terminal residue|compensated|simple
Across the four scored bins, which shape leaves a larger signed sum|compensated|simple
After the packet, which shape leaves more absolute signal through bin eight|compensated|simple
Where is the greatest upward deviation on the shifted trace by magnitude|compensated|simple
How far below baseline does each scored trace reach|compensated|simple
Could adding compensation change the sum of squared deviations|compensated|simple
Using the shifted clock, how large is apparent terminal residue|compensated|simple
By bin eight, which apparent residual is smaller|compensated|simple

How much of the initial oral deviation reaches the sensor in bin one|mouth|sensor
At the end of bin four, do the two states share a sign and size|mouth|sensor
Which positive peak is larger|mouth|sensor
Where does the measured trough sit relative to the oral trough|mouth|sensor
Over four bins, how do the two net deviations compare|mouth|sensor
Beyond the packet, which trace has more absolute residual through bin eight|mouth|sensor
Does the sensor retain the same sum of squares|mouth|sensor
Against the commanded trace, which mean absolute deviation is smaller|mouth error|sensor error
Before the compensating pair, how much of the first-to-second drop remains|mouth drop|sensor drop
Can compression account for the entire mean absolute sensor discrepancy|sensor vs mouth|compression change

How much preference survives a delay without substitution|initial|retained
Would the delayed choice change if the finish cue reversed|aligned input|reversed input
With no informative finish, what is lost relative to an immediate choice|neutral delayed|immediate
Given identical starts, can the ending alone induce a preference|end cue only|chance
Does an aligned input raise the choice rate above retention alone|aligned input|retained
Under a reversed input, does the choice remain above chance|reversed input|chance
Which source supplies more aligned-input target choices|substitution|retention
Between isolated sources, which produces the larger absolute departure from chance|start only|finish only
If immediate and reversed-input answers were independent, which switch would prevail|lose target|gain target
Across balanced endings, does the average match the neutral prediction|neutral|balanced

What does sham contact change relative to no contact|sham|untouched
Beyond contact, how much does sampling itself change preference|active|sham
Does retaining only recovered samples distort the active rate|recovered|active
Compared with sham, what change appears among recoveries|recovered|sham
Against the untouched reference, what net shift remains visible|recovered|untouched
Which response contributes more missing probability mass|yes missing|no missing
How wide is the completion interval for active preference|lower|upper
Even under the lower completion, could active exceed sham|lower|sham
Under the upper completion, could active exceed sham|upper|sham
Can selective loss outweigh the absolute removal effect|selection bias|removal effect

How often would every judgment favor the target|group model|pooled
What is the probability of never choosing it|group model|pooled
Across consecutive trials, how many switches are expected|group model|pooled
Does the chance of a strict majority change|group model|pooled
When all answers are counted, how likely is a tie|group model|pooled
Under repeated sampling, how variable are individual choice fractions|group model|pooled
Following a unanimous history, how much does that history predict the final choice|all yes before|all no before
Could at least one change occur more often under pooling|group model|pooled
Which unanimous response is more frequent|all yes|all no
Among response patterns, how often is exactly one answer negative|group model|pooled

Does truncation shift the mirror preference|short mirror|full mirror
How does the both-high versus both-low comparison drift|short both|full both
With high finish held fixed, what changes after truncation|short start H|full start H
Under a low finish, what preference survives early stopping|short start L|full start L
Holding a high start fixed, is the finish effect preserved|short finish H|full finish H
Given a low start, how does the ending preference change|short finish L|full finish L
Could an identical pair expose position or line imbalance|short identical|full identical
Would shortening the block distort the simulated positive control|short positive|full positive
Across retained mirror trials, how much does first position matter|A first|A second
Between lines, how much does retained mirror preference vary|A line 1|A line 2

Which geometry gives lower held-out Brier loss on the repeat|raw|chord
Does the raw kernel improve on a smoothed training rate|raw|baseline
Can spherical proximity improve on that same training rate|chord|baseline
Against repeating the original binary answer, how does the sphere forecast fare|copy|chord
After correcting local scale, is the planar loss recovered|corrected|raw
How well does the raw mean forecast match repeat prevalence|raw forecast|observed
Where does the mean sphere forecast sit relative to repeat prevalence|chord forecast|observed
Compared with adding raw geometry to the baseline, how large is the geometry switch|raw to chord|baseline to raw
Using absolute error instead of squared error, which rule fares better|chord|raw
At a half-probability decision threshold, which method classifies more repeats correctly|raw accuracy|chord accuracy

How much does label error alter primary detection|with flips|clean
Could a nonsignificant control be mistaken for equivalence|equivalent|nonsignificant
Which boundary of the equivalence test is harder to clear|lower cleared|upper cleared
Between detection and equivalence, which gate is harder to pass|primary|control
Assuming independent endpoints, how much would the shortcut change joint passage|strict joint|shortcut joint
Without a dependence assumption, what are the bounds on joint passage|lower|upper
Does independent joint passage reach the planning reference|strict joint|reference
When the control rules disagree, which discrepancy occurs more often|quiet only|equivalent only
Relative to an exactly centered control, what equivalence probability is lost|actual|centered
In which direction would the primary test reject more often|negative|positive"""
ITEMS=[[tuple(line.split("|")) for line in block.splitlines()] for block in TEXT.split("\n\n")]
assert len(ITEMS)==10 and all(len(r)==10 and len({q.split()[0] for q,u,v in r})==10 for r in ITEMS)
ORIGINS=[92460,50199,96545,96548,98845,46177,103415,98960,50200,103419]
STRESS=["minimum and maximum after deleting one person"]*2+[
 "actual carry −0.05 and +0.05","sensor carry −0.05 and +0.05",
 "retention −0.10 and +0.10","half and twice the loss probability",
 "first share −0.10 and +0.10","one fewer and one more retained slot",
 "kernel width 0.125 and 0.5","half and twice N"]
UNITS=[["fraction"]*10,["fraction"]*10,
 ["relative level"]*3+["level sum","absolute sum","relative level","relative level","squared sum","relative level","relative level"],
 ["relative level"]*4+["level sum","absolute sum","squared sum"]+["relative level"]*3,
 ["probability"]*10,["probability"]*10,
 ["probability","probability","switch count","probability","probability","variance"]+["probability"]*4,
 ["probability"]*10,["Brier loss"]*5+["fraction"]*5,["probability"]*10]
