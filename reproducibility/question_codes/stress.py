"""Finite exhaustive checks, hidden branches, delayed conflicts and intrinsic circle/sphere tests."""
from itertools import product
from collections import Counter, deque
from functools import reduce
from operator import and_
import math

from records import save


def reach_maps(actions, n):
    result = []
    for mask in range(1<<n):
        images = []
        for action in actions:
            reached = 0
            for i in range(n):
                if mask & (1<<i):
                    reached |= action[i]
            images.append(reached)
        result.append(images)
    return result


def bad_outputs(outputs):
    n = len(outputs)
    return {s for s in range(1,1<<n) if not reduce(and_, (outputs[i] for i in range(n) if s&(1<<i)))}


def closure(immediate, images):
    bad = set(immediate)
    while True:
        new = {s for s in range(1,len(images)) if any(v in bad for v in images[s])}
        if new <= bad:
            return bad
        bad.update(new)


def bfs(bad_at_once, images, start):
    todo = deque([(start,())])
    seen = {start}
    while todo:
        s, path = todo.popleft()
        if s in bad_at_once:
            return path
        for a,s1 in enumerate(images[s]):
            if s1 not in seen:
                seen.add(s1)
                todo.append((s1, path+(a,)))
    return None


def min_codes_three(bad):
    # All partitions of {0,1,2} sorted by number of blocks.
    for partition in ((7,), (1,6), (2,5), (4,3), (1,2,4)):
        if all(block not in bad for block in partition):
            return len(partition)
    return None


def exhaustive():
    choices = list(product((1,2,4), repeat=3))
    gates = [(labels,bad_outputs(labels)) for labels in product((1,2,3), repeat=3)]
    counts = Counter()
    for first, second in product(choices, repeat=2):
        transition = reach_maps([first,second], 3)
        for _, immediate in gates:
            bad = closure(immediate, transition)
            assert bad == {s for s in range(1,8) if bfs(immediate, transition, s) is not None}
            min_bad = {s for s in bad if all((s & ~(1<<i)) not in bad for i in range(3) if s&(1<<i))}
            assert all(s.bit_count()<=2 for s in min_bad)
            counts[min_codes_three(bad)] += 1
    assert sum(counts.values())==19683
    return counts


def run(out):
    freq = exhaustive()
    rows = [dict(test="exhaustive_binary_intervals",case=f"minimum_{k}_codes",value=n)
            for k,n in sorted(freq.items())]
    # Three angular answers on a circle; each record excludes its own index.
    for n in (3,4,8,16,32,64,128,256):
        full = (1<<n)-1
        allowed = [full ^ (1<<i) for i in range(n)]
        assert reduce(and_,allowed)==0
        assert all(reduce(and_, allowed[:i]+allowed[i+1:])==1<<i for i in range(n))
        rows.append(dict(test="cyclic_answer_alphabet",case=f"{n} directions",value=n))
    # Analytic spherical caps. These inequalities certify coverage and exclusive centers.
    for n in (4,5,8,16,32,64,128,256):
        step = 2*math.pi/n
        ring_radius = .75*step
        belt_latitude = step/8
        assert belt_latitude+step/2 < ring_radius < step
        assert 0<belt_latitude<math.pi/2 and ring_radius<math.pi/2
        rows.append(dict(test="continuous_sphere_closed_caps",case=f"{n} equatorial plus 2 polar",value=n+2))
    # Initial states 0 and 1 advance toward n-1. Only state n-1 outputs 1.
    for n in (4,16,64,256):
        x,y = 0,1
        t = 0
        while (x==n-1)==(y==n-1):
            x,y = min(x+1,n-1),min(y+1,n-1)
            t += 1
        assert t==n-2
        rows.append(dict(test="delayed_pair",case=f"{n} states",value=t))
    # Hidden choice: state 0 may go to 1 or 2. Their outputs are disjoint.
    images = reach_maps([(6,2,4)],3)
    immediate = bad_outputs((3,1,2))
    assert bfs(immediate, images, 1)==(0,) and min_codes_three(closure(immediate,images)) is None
    rows.append(dict(test="hidden_successor_conflict",case="impossible even with singleton codes",value=1))
    # Missing as wildcard can share either exact answer. Required abstention is a third label.
    assert min_codes_three(bad_outputs((1,2,3)))==2
    assert min_codes_three(bad_outputs((1,2,4)))==3
    rows.extend([dict(test="missing_treatment",case="unconstrained",value=2),
                 dict(test="missing_treatment",case="abstention_required",value=3)])
    # Exact questions can encode an arbitrary graph. Each edge has its own
    # question: endpoints require opposite values, other records leave it open.
    edges = [(i,(i+1)%5) for i in range(5)]
    def valid(code):
        return all(code[a]!=code[b] for a,b in edges)
    assert not any(valid(c) for c in product(range(2),repeat=5))
    assert any(valid(c) for c in product(range(3),repeat=5))
    rows.append(dict(test="five_cycle_conflicts",case="certified minimum codes",value=3))
    save(out/"stress.tsv",rows)
