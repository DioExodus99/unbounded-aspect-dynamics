"""Small finite causal models. Run with Python 3.10+ and no third-party packages."""
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
B = (0, 1)
PAIRS = list(product(B, repeat=2))
records = []


def check(ok, text):
    if not ok:
        raise ArithmeticError(text)
    return text


def add(n, question, answer, tests, limit):
    if n != 81 + len(records) or len(set(tests)) != 4 or not question.endswith('?'):
        raise ValueError(n)
    records.append(dict(n=n, question=question, answer=answer, checks=tests, limit=limit))


def best(rows):
    """Best number correct using only a given reading, counting rows equally."""
    c = defaultdict(Counter)
    for reading, truth in rows:
        c[reading][truth] += 1
    return sum(max(group.values()) for group in c.values())


# I. What would changing one part actually show?
cases = list(product(B, repeat=3))


def alarm(g, a, b):
    return g & (a | b)


success = [s for s in cases if alarm(*s)]
add(81, 'Must a necessary component also be enough to produce an action?',
    'No. In an alarm with one enable switch and two alternative triggers, the switch is necessary. Enabling it alone cannot sound the alarm.',
    [check(len(success) == 3, 'Exactly 3 of the 8 switch settings sound the alarm.'),
     check(sum(alarm(0, a, b) for a, b in PAIRS) == 0, 'Turning the enable switch off prevents all four trigger combinations from working.'),
     check(alarm(1, 0, 0) == 0, 'Turning it on with both triggers off gives silence.'),
     check(alarm(1, 0, 1) == alarm(1, 1, 0) == 1, 'Either trigger can replace the other when the switch is on.')],
    'The conclusion concerns the alarm output across these eight settings. A single successful observation would miss the disabled cases.')


def route(source, forced, copy):
    first = source if forced is None else forced
    return first, first if copy else source


add(82, 'If a display always predicts the next action, does the action depend on the display?',
    'It could. A controller that copies the display and one that reads the original source agree during ordinary operation. Forcing the display away from the source separates them.',
    [check(all(route(x, None, 1) == route(x, None, 0) for x in B), 'Both rules give the same display and action for both source values.'),
     check(all(route(x, x, 1) == route(x, x, 0) for x in B), 'Forcing the display to the value it already had also leaves both rules in agreement.'),
     check([route(0, 1, r)[1] for r in B] == [0, 1], 'With source zero and display forced to one, only the copying controller acts.'),
     check([route(1, 0, r)[1] for r in B] == [1, 0], 'With source one and display forced to zero, only the source reader acts.')],
    'The test assumes a change to the display leaves the source untouched.')

rules = [lambda a,b: a, lambda a,b: b, lambda a,b: a | b, lambda a,b: a & b]


def responses(inputs):
    return {tuple(f(*x) for x in inputs) for f in rules}


add(83, 'Can a joint intervention identify which of two routes matters?',
    'Switching both routes together leaves four rules possible. Separate tests resolve whether the output follows the first input, the second, either or both.',
    [check(responses([(0,0), (1,1)]) == {(0,1)}, 'With both off and both on, all four rules give the same two answers.'),
     check(sum(f(1,0) for f in rules) == 2, 'The first input alone activates two rules.'),
     check(sum(f(0,1) for f in rules) == 2, 'The second alone activates two rules, including a different single-input rule.'),
     check(responses([(1,0),(0,1)]) == set(PAIRS), 'Together the two separate tests give four distinct answer pairs.')],
    'A device that changes its rule between trials could evade this classification.')


def silent(x, erased, request):
    memory = x if not erased else 0
    return 0, memory if request else 0


add(84, 'Does a silent output mean that a stored cue has disappeared?',
    'A blocked display and an erased memory both give silence. A second action using the memory can reveal whether the cue survived.',
    [check(len({silent(x,e,0) for x,e in PAIRS}) == 1, 'With the second action idle, all four combinations look identical.'),
     check(silent(0,0,1) == silent(0,1,1), 'Requesting the stored zero cannot expose erasure to zero.'),
     check(silent(1,0,1) != silent(1,1,1), 'Requesting a stored one distinguishes erasure from a blocked display.'),
     check([sum(silent(x,e,1)[1] == x for x in B) for e in B] == [2,1], 'Over balanced cues the intact memory gives 2 correct actions and the erased memory gives 1.')],
    'A working second route must be established independently. Silence on two damaged routes would leave the memory unresolved.')

# II. A reference frame and the information actually available to its user.
sites = range(5)
locations = list(product(sites, repeat=2))
relative = lambda a,b: (b-a) % 5
add(85, 'Can an outside observer infer an absolute location from a perfectly known local view?',
    'A sensor on a five-site ring measures the clockwise distance to a beacon. Every local distance fits five absolute observer positions.',
    [check(len(locations) == 25, 'Five sensor positions and five beacon positions give 25 possibilities.'),
     check(all({a for a,b in locations if relative(a,b)==i}==set(sites) for i in sites), 'Each of the five readings fits five distinct positions of the sensor.'),
     check(all(relative(a,b) == relative((a+d)%5,(b+d)%5) for a,b in locations for d in sites), 'All 125 common translations preserve the reading.'),
     check(all((b-relative(a,b))%5 == a for a,b in locations), 'Labeling the absolute beacon site recovers all 25 sensor positions.')],
    'Clockwise direction is shared. If direction is unknown, a second orientation cue may be needed.')

movement = list(product((-1,0,1), repeat=2))  # self and target displacement
add(86, 'Does a changing local view tell us who moved?',
    'A sensor and beacon can each move one site either way or stay still. The change in their separation leaves the motion ambiguous in seven of nine cases.',
    [check(Counter(b-a for a,b in movement)[0] == 3, 'No relative change fits standing still or moving together in either direction.'),
     check(sum(abs(b-a)==1 for a,b in movement) == 4, 'A one-site change in either direction leaves two explanations per direction.'),
     check(sum(abs(b-a)==2 for a,b in movement) == 2, 'Each two-site change requires opposite motions and fixes both signs.'),
     check(len({(b-a,a) for a,b in movement}) == 9, 'A record of actual self-motion paired with relative change distinguishes all nine cases.')],
    'A motor command is a usable substitute for actual displacement only if the motion is known to have succeeded.')

# The external cue x is public to an observer. The local controller only knows y=x XOR key.
views = [(x,k,x^k) for x,k in PAIRS]
add(87, 'Does an external observer always have better information than the controller?',
    'The advantage depends on the question. One reader gets the external cue and the other gets a local direction reversed by a hidden switch.',
    [check(best((x,x) for x,k,y in views) == 4, 'The outside reader knows the external cue in all four cases.'),
     check(best((y,x) for x,k,y in views) == 2, 'From local direction alone the controller can recover the cue in at most two cases.'),
     check(best((x,y) for x,k,y in views) == 2 and best((y,y) for x,k,y in views) == 4, 'For local direction the advantage reverses, 2 versus 4 correct.'),
     check(best(((x,y),k) for x,k,y in views) == 4, 'Combining the records identifies the reversing switch in all four cases.')],
    'The four input combinations have equal weight. The result concerns access to variables and says nothing about what either reader feels.')

targets = range(4)
questions = (1,2,3)  # Is target below this threshold?
fixed = [len({(x<a,x<b) for x in targets}) for a,b in product(questions,repeat=2)]
adaptive = [(x<2,x<(1 if x<2 else 3)) for x in targets]
add(88, 'Can choosing a second observation after seeing the first improve a local view?',
    'Yes. A controller can locate one of four ordered sites using two adaptive threshold questions. Two fixed thresholds leave at least one pair of sites together.',
    [check(max(len({x<t for x in targets}) for t in questions) == 2, 'One threshold gives at most two answers.'),
     check(len(fixed) == 9 and max(fixed) == 3, 'All nine ordered pairs of fixed thresholds give at most three distinct outcomes.'),
     check([sum((x<2)==b for x in targets) for b in B] == [2,2], 'Splitting at 2 leaves two targets on each branch.'),
     check(len(set(adaptive)) == 4, 'Then splitting the lower branch at 1 and the upper at 3 identifies all four targets.')],
    'The target must remain fixed while the controller changes its question. Other allowed questions could remove the advantage.')

# III. Memory, hidden gaps and continuity of a physical carrier.
def trace(position, steps):
    return tuple((position+t)%6 == 0 for t in range(steps+1))


wheel = range(6)
def groups(steps):
    return len({trace(i,steps) for i in wheel})


add(89, 'Can two internal states look the same now but require different predictions?',
    'Yes. A wheel with six positions lights a lamp only at zero. Five dark positions look alike now. Four subsequent turns distinguish every starting position.',
    [check(groups(0)==2, 'Reading the current lamp gives two classes.'),
     check(trace(1,3)==trace(2,3), 'Starting positions 1 and 2 both stay dark through three turns.'),
     check(trace(1,4)[-1] != trace(2,4)[-1], 'On turn four, position 2 reaches zero while position 1 remains dark.'),
     check([groups(i) for i in range(5)]==[2,3,4,5,6], 'Counting all traces gives 2, 3, 4, 5 and then 6 distinguishable starts.')],
    'We assumed exact steps and a working lamp. The time requirement is specific to this wheel.')


def wire(x,n,ticks,loop):
    state=[x]+[0]*(n-1)
    obs=[]
    for _ in range(ticks):
        obs.append(max(state))
        state=[state[-1] if loop else 0]+state[:-1]
    return obs


add(90, 'Can persistent behavior prove that a signal circulates in a loop?',
    'A finite chain can imitate a loop for its entire length. A known bound on chain length would turn waiting into a discriminating test.',
    [check(wire(1,4,4,1)==wire(1,4,4,0)==[1]*4, 'Four active readings fit both a four-slot ring and a four-slot chain.'),
     check([wire(1,4,5,r)[-1] for r in B]==[0,1], 'The fifth reading separates those two devices.'),
     check(wire(0,4,10,1)==wire(0,4,10,0)==[0]*10, 'With no initial pulse even ten readings give no distinction.'),
     check(all(wire(1,n,n,1)==wire(1,n,n,0) for n in range(1,33)), 'Every tested horizon from 1 to 32 has a matching chain. For any length n the pulse visits n positions before falling off.')],
    'The meter detects a pulse anywhere. Locating the pulse or inspecting the wiring would be a different observation.')

# A functional task signal can pause while a separate record of its initial cue persists.
def response(x, status):
    return tuple(x if bit else None for bit in status)


schedules = [(1,)+m+(1,) for m in product(B,repeat=4)]
add(91, 'Can correct delayed recall establish uninterrupted access to a cue?',
    'A separate store can retain a cue during gaps in the route that uses it. Perfect endpoint recall leaves all 16 intervening access patterns possible.',
    [check(len({(response(1,s)[0],response(1,s)[-1]) for s in schedules})==1, 'All patterns begin and end with the same correct action.'),
     check(sum(all(s) for s in schedules)==1, 'Only one of the 16 schedules keeps the action route open throughout.'),
     check(max(s.count(0) for s in schedules)==4, 'Four consecutive unavailable times still allow correct recall.'),
     check(sum(s[2]==s[4]==1 for s in schedules)==4, 'Successful checks at two fixed interior times leave four schedules possible.')],
    'These counts describe possible sampled access patterns. They are neither probabilities nor evidence of a gap in subjective experience.')


def storage(x, route, clear):
    a,b = (x,0) if route==0 else (0,x)
    return (a if clear!=0 else 0) | (b if clear!=1 else 0)


add(92, 'Does preserving a memory require preserving the original carrier?',
    'A bit can stay in register A or move to B and still be recalled. Selective resets can reveal where it was stored at the time of the reset.',
    [check(all(storage(x,r,None)==x for x,r in PAIRS), 'With no reset, both storage routes preserve both inputs.'),
     check([storage(1,r,0) for r in B]==[0,1], 'Clearing A loses a stored one only on the route that stayed in A.'),
     check([storage(1,r,1) for r in B]==[1,0], 'Clearing B reverses that pattern.'),
     check(all(storage(0,r,c)==0 for r,c in PAIRS), 'A zero cue hides all four reset effects. A positive control is needed.')],
    'A reset must act only on the chosen register. Preserving a stored bit does not decide personal identity.')

# IV. Synchrony, cooperation and information carried by a message.
def tick(state, clock, coupled):
    a,b=state
    if coupled:
        return 1-b,1-a
    return 1-clock,1-clock


sync=[]
for r in B:
    z=(0,0)
    seq=[]
    for t in range(8):
        z=tick(z,t%2,r)
        seq.append(z)
    sync.append(seq)
add(93, 'Does perfect synchrony imply that two parts influence each other?',
    'Two lamps can follow one shared clock or each invert the other’s previous state. They blink together either way. A local disturbance exposes the difference.',
    [check(sync[0]==sync[1] and all(a==b for a,b in sync[0]), 'Eight ordinary ticks give identical synchronized histories.'),
     check(tick((1,0),0,0)==(1,1), 'After flipping the left lamp only, the shared clock restores agreement at the next tick.'),
     check(tick((1,0),0,1)==(1,0), 'With cross-coupling the same disturbed pair remains split.'),
     check(tick((0,1),0,1)==(0,1) and tick((0,1),0,0)==(1,1), 'Flipping the right lamp instead reverses the persistent split only in the coupled device.')],
    'The external clock is fixed during each local disturbance. A clock affected by the disturbance would provide an indirect route.')

add(94, 'Can a joint decision be perfect when neither component can solve the task alone?',
    'Yes. Each part sees one bit. The goal is to signal whether the bits differ. Each individual reading is uninformative under equal input frequencies.',
    [check(best((x,x^y) for x,y in PAIRS)==2, 'The first bit alone allows at most 2 correct answers in 4.'),
     check(best((y,x^y) for x,y in PAIRS)==2, 'The second bit alone gives the same ceiling.'),
     check(best(((x,y),x^y) for x,y in PAIRS)==4, 'The pair determines all four answers.'),
     check(all(((x^1)^y)!=(x^y) and (x^(y^1))!=(x^y) for x,y in PAIRS), 'Flipping either bit alone reverses the required answer in every case.')],
    'Joint information in the input pair does not establish that one subject experiences both inputs.')

letters = range(4)


def agrees(encoding):
    return best(((encoding[x],y),x==y) for x,y in product(letters,repeat=2))


capacity = [max(agrees(s) for s in product(range(m),repeat=4)) for m in range(1,5)]
add(95, 'How much one-way communication is needed to compare two four-valued readings?',
    'For error-free equality testing, the sender needs four possible messages, equivalent to two bits. The receiver already knows its own reading.',
    [check(capacity[0]==12, 'With one constant message the best receiver gets 12 of 16 input pairs right by always saying different.'),
     check(capacity[1]==agrees((0,1,1,1))==13, 'The best of the 16 binary codes reaches 13 of 16 by separating one sender value from the other three.'),
     check(capacity[2]==14, 'With three messages the best code reaches 14 of 16. At least two sender values still collide.'),
     check(capacity[3]==16 and agrees(tuple(letters))==16, 'Four distinct messages let the receiver test equality on every pair.')],
    'This is a deterministic one-way problem with equal weighting. A change of task, protocol or input distribution changes the comparison.')

# One public message can help different receivers who already know different facts.
parity = [x^y for x,y in PAIRS]
broadcasts=list(product(B,repeat=4))


def swapped(code):
    return (best(((x,m),y) for (x,y),m in zip(PAIRS,code)),
            best(((y,m),x) for (x,y),m in zip(PAIRS,code)))


good=[s for s in broadcasts if swapped(s)==(4,4)]
add(96, 'Can one broadcast serve two different local viewpoints?',
    'Yes. Two receivers each know their own bit and want the other one. Broadcasting whether the bits differ lets each reconstruct its missing bit.',
    [check(swapped(parity)==(4,4), 'Both receivers recover every missing bit by combining the broadcast with their own bit.'),
     check(best(zip(parity,PAIRS))==2, 'An outsider with only the same broadcast can recover the whole pair in at most 2 of 4 cases.'),
     check(swapped([x for x,y in PAIRS])==(2,4), 'Sending the first bit directly helps only the second receiver.'),
     check(set(good)=={tuple(parity),tuple(1-v for v in parity)}, 'Of all 16 binary broadcasts only the difference flag and its inverse solve both tasks.')],
    'The private bits supply the missing context. The ability to exchange information does not establish a shared first-person viewpoint.')

# V. What could distinguish the remaining possibilities?
def inspect(value, destructive, inspect_now):
    observed = value if inspect_now else None
    after = 0 if inspect_now and destructive else value
    return observed, after


add(97, 'Could reading a memory change the very behavior we want to explain?',
    'A destructive read can reveal a bit correctly and erase it immediately afterward. Comparing recall with and without the read reveals the effect.',
    [check(all(inspect(x,0,1)[0]==inspect(x,1,1)[0]==x for x in B), 'Both readers report the correct original bit on every trial.'),
     check(sum(inspect(x,1,1)[1]==x for x in B)==1, 'After a destructive read, only one of the two original bits is recalled correctly.'),
     check(sum(inspect(x,1,0)[1]==x for x in B)==2, 'Skipping the destructive read preserves both values.'),
     check(all(inspect(x,0,1)[1]==inspect(x,0,0)[1] for x in B), 'When the read leaves the store intact, inspecting and skipping give identical later actions.')],
    'A difference would demonstrate an effect of measurement on later behavior. Its mechanism would require a separate test.')

# Eight input triples index a complete candidate response table.
truth=[int(sum(x)>=2) for x in cases]
policies=list(product(B,repeat=8))
fits=[p for p in policies if list(p[:6])==truth[:6]]
live = lambda x: int(sum(x)>=2)
table = dict(zip(cases,truth))
add(98, 'Can a complete set of input and output tests expose how a decision was computed?',
    'It fixes a deterministic response table on the tested domain. A lookup device and a vote counter still implement the same table.',
    [check(len(policies)==256, 'There are 256 binary rules on the eight three-switch inputs.'),
     check(len(fits)==4 and len({p[-2:] for p in fits})==4, 'After six distinct tests, four rules fit and each assigns different answers to the last two inputs.'),
     check(sum(list(p)==truth for p in policies)==1, 'Testing all eight inputs selects one complete rule.'),
     check(all(table[x]==live(x) for x in cases), 'Reading the stored table and counting at least two active switches agree in all eight cases.')],
    'The table covers a fixed input domain without hidden memory. Distinguishing the implementations requires evidence about their internal operation.')

# Select binary questions for a two-bit state with at most one corrupted response.
def codeword(state, queries):
    x,y=state
    return tuple((x,y,x^y)[index] for index in queries)


def distance(a,b):
    return sum(x!=y for x,y in zip(a,b))


def separation(queries):
    return min(distance(codeword(a,queries),codeword(b,queries)) for a,b in combinations(PAIRS,2))


def read_noisy(sequence):
    possible=[]
    for state in PAIRS:
        w=codeword(state,sequence)
        for i in range(-1,len(sequence)):
            altered=tuple(v^(j==i) for j,v in enumerate(w))
            possible.append((state,[z for z in PAIRS if distance(codeword(z,sequence),altered)<=1]))
    return possible


short_schedules=[q for n in range(1,5) for q in product(range(3),repeat=n)]
q5=(0,1,2,0,1)
outcomes=read_noisy(q5)
add(99, 'What is the shortest fixed test that can recover two hidden bits despite one wrong answer?',
    'Five binary questions suffice when we may ask for either bit or whether they differ. Ask for each bit twice and ask once whether they differ.',
    [check(separation((0,1,2))==2 and any(len(xs)>1 for _,xs in read_noisy((0,1,2))), 'Asking each question once gives answer strings separated by at least two positions. A single error can cause a tie.'),
     check(len(short_schedules)==120 and max(separation(q) for q in short_schedules)==2, 'None of the 120 nonempty schedules of at most four questions attains the three-position separation needed to correct one error.'),
     check(separation(q5)==3, 'The five-question schedule raises the minimum separation to three.'),
     check(len(outcomes)==24 and all(xs==[x] for x,xs in outcomes), 'All 24 cases decode uniquely, covering each state with no error and with one error at every possible position.')],
    'The state must stay fixed and the questions must have known meanings. A systematic error affecting two answers escapes the guarantee.')

# The interventions fix physical rules. The rival assignments below have
# no additional arrows into the recorded outputs. This is a premise to test,
# not a claim about the direction of influence in minds.
def record(s):
    memory,gate,motor=s
    available=memory & gate
    return s,available,available & motor


def assign(s,law):
    memory,gate,motor=s
    return (memory, memory & gate)[law]


def augmented(s,law):
    return record(s),assign(s,law)


same_record=[s for s in cases if augmented(s,0)[0]==augmented(s,1)[0]]
conflict=[s for s in cases if assign(s,0)!=assign(s,1)]
add(100, 'If we reconstruct every physical variable in a model, have we established when experience occurs?',
    'The physical reconstruction alone cannot choose between two proposed links to experience if both predict every observable outcome equally well. The missing evidence is a reason to favor one link.',
    [check(len({record(s) for s in cases})==8, 'The observer is given all eight settings of a memory flag, an access gate and a motor gate, plus the accessible bit and the action.'),
     check(len(same_record)==8, 'Assigning a hypothetical experience flag to stored content or to accessible content changes none of those eight records.'),
     check(set(conflict)=={(1,0,0),(1,0,1)}, 'The proposed flags disagree in two settings. Content is stored while access is closed, for either motor setting.'),
     check(all(augmented(s,0)!=augmented(s,1) for s in conflict) and all(record(s)[2]==0 for s in conflict), 'Both disputed cases are silent under both rules. An independently justified reading of the disputed flag would separate them.')],
    'The flag has no extra effect on recorded variables by construction. A theory that predicts a distinct observable effect faces a different test. This example cannot decide which systems have experience.')

if len(records)!=20 or len({r['question'] for r in records})!=20:
    raise ValueError('Expected twenty distinct questions.')
if len({s for r in records for s in r['checks']})!=80:
    raise ValueError('Expected eighty distinct check statements.')

notes = """# Which questions can a third-person observer settle?

This chapter contains twenty questions and eighty checked statements about small, fully specified devices. They explore what can be learned about functional access, causal influence, stored information and shared signals. All examples are mathematical constructions. They contribute no new human, animal or AI observations.

Run `python3 -B run.py` with Python 3.10 or later. Standard-library code evaluates each statement and rewrites [the records](questions.json) and this guide in the script directory. The local number n counts follow-up questions in the complete study. It is not a participant count or an independent study identifier.

## How to read the examples

- **81–84.** In a device with binary switches, 1 means on and 0 means off. A forced input replaces the ordinary input while leaving the other specified routes in place. A cause is necessary for an action within this model if the action never occurs without it. A condition is sufficient if the action always follows when it holds.
- **85–88.** A five-site ring supplies a moving reference frame. In the private-view task each reader has only the stated data. The best score for any reader is found by grouping rows with the same available information and choosing the most frequent target in each group. Ties permit more than one equally good choice.
- **89–92.** Future probes can separate states with the same present observation. A six-position wheel, a moving pulse, a recall route and two registers illustrate different questions about memory. Time is discrete. The access route in question 91 can close while the separate store persists.
- **93–96.** Synchrony and communication are examined separately. An equality test takes place between a sender who knows the first value and a receiver who knows the second. In the broadcast example a sender knows both bits and each receiver already has one. A difference flag equals one exactly when the two bits differ.
- **97–100.** Reading can disturb memory. A complete behavioral rule can fit distinct implementations. A repeatable signal can be protected against a single error if all possible answer strings differ in at least three places. With only two differences a corrupted string can lie one answer away from either original, making correction ambiguous. In the final model we give the observer every physical bit. Two proposed assignments of an experience flag are still compatible because the flag adds no distinct observable consequence.

Each fraction of correct decisions counts the enumerated cases with equal weight. The last example is a conditional proof of ambiguity. It makes no assumption that actual experience is causally inert. To challenge its premise, propose an independently motivated bridge between a physical state and experience, specify an observable prediction unique to that bridge, and test a condition where the competing predictions separate.
"""

if __name__=='__main__':
    (HERE/'questions.json').write_text(json.dumps(records,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    (HERE/'README.md').write_text(notes,encoding='utf-8')
    print('Verified 20 questions and 80 check statements, numbers 81–100.')
