#!/usr/bin/env python3
"""Builds design.json's module in step order: moves each part in along its path past what is already there,
and puts a hex key (3 across, 45 long) on each screw head. Prints every collision."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[4] / 'games/swerve-module'))
from check_design import solid, allowed
from build123d import Location, Cylinder, Rotation

d = json.load(open(HERE/'design.json'))
P = {p['name']: p for p in d['parts']}
S = {n: solid(p) for n, p in P.items()}
BB = {n: s.bounding_box() for n, s in S.items()}

def hit(a, sa, ba, n):
    b = BB[n]
    if any(getattr(ba.max, i) <= getattr(b.min, i)+0.01 or getattr(ba.min, i) >= getattr(b.max, i)-0.01 for i in 'XYZ'): return 0
    both = sa & S[n]
    return sum(x.volume for x in both.solids()) if both else 0

def positions(path, stride=2.0):
    pts = [tuple(map(float, q)) for q in path]
    if pts[-1] != (0, 0, 0): pts.append((0, 0, 0))
    for a, b in zip(pts, pts[1:]):
        n = max(1, int(max(abs(x-y) for x, y in zip(a, b))/stride))
        for i in range(n):
            yield tuple(x+(y-x)*i/n for x, y in zip(a, b))

# sub-assemblies: a part is checked only against parts in groups that have been joined with its own
groups = {}
def present(g):
    keys = {'wheel': ['wheel'], 'yoke': ['yoke'], 'tt': ['tt'], 'mid': ['mid'], 'deck': ['deck'],
            'yoke+tt': ['yoke', 'tt'], 'yoke+tt+mid': ['yoke', 'tt', 'mid'], 'all': ['yoke', 'tt', 'mid'], 'all+deck': ['yoke', 'tt', 'mid', 'deck']}[g]
    return [n for k in keys for n in groups.get(k, [])]

problems, checked = [], 0
def sweep(i, st, movers, others, path):
    global checked
    worst = {}
    for off in positions(path):
        T = Location(off)
        for m in movers:
            s = T * S[m]; b = s.bounding_box()
            for o in others:
                if allowed(P[m], P[o]): continue
                v = hit(m, s, b, o)
                if v > 2 and v > worst.get((m, o), (0,))[0]: worst[m, o] = (v, off)
        checked += 1
    for (m, o), (v, off) in sorted(worst.items(), key=lambda x: -x[1][0])[:4]:
        problems.append(f"step {i} '{st['step']}': {m} hits {o} ({v:.0f} mm3) at offset {tuple(round(x) for x in off)}")

JOIN = {'lower the turntable': ('tt', 'yoke'), 'lower the mid plate': ('mid', 'yoke+tt'), 'lower deck and motor': ('deck', 'all')}
for i, st in enumerate(d['assembly'], 1):
    g = st['group']
    join = next((v for k, v in JOIN.items() if st['step'].startswith(k)), None)
    if join:   # move one sub-assembly onto another
        mover, onto = join
        sweep(i, st, groups[mover], present(onto), st['path'])
        continue
    if g is None: continue
    movers = [n for n in st['parts']]
    have = present(g)
    if movers and st['path']:
        sweep(i, st, movers, [n for n in have if n not in movers], st['path'])
    if st['key']:
        head = [n for n in movers if n.endswith('head')]
        if head:
            h = P[head[0]]; k = st['key']
            ax = 'xyz'[max(range(3), key=lambda j: abs(k[j]))]
            half = (h['len'] if 'len' in h else h['size']['xyz'.index(ax)]) / 2
            start = [h['at'][j] + k[j]*(half+0.1) for j in range(3)]
            rot = {'x': Rotation(0, 90, 0), 'y': Rotation(90, 0, 0), 'z': Rotation(0, 0, 0)}[ax]
            key = Location([start[j] + k[j]*22.5 for j in range(3)]) * rot * Cylinder(1.5, 45)
            kb = key.bounding_box()
            for o in have:
                if o in movers or o in h.get('ok_with', {}): continue
                v = hit(None, key, kb, o)
                if v > 1: problems.append(f"step {i} '{st['step']}': the key hits {o} ({v:.0f} mm3)")
    target = 'mid' if g == 'mid' else 'deck' if g == 'deck' else 'yoke' if g in ('yoke', 'yoke+tt', 'all', 'all+deck') else g
    for n in movers:
        here = next((k for k, v in groups.items() if n in v), None)
        if here == 'wheel' and target == 'yoke': groups[here].remove(n); here = None
        if here is None: groups.setdefault(target, []).append(n)

placed = {n for v in groups.values() for n in v}
unplaced = [n for n in P if n not in placed and P[n]['group'] not in ('fastener',)]
print(f'{checked} positions checked; parts never placed by a step: {unplaced}')
print('\n'.join(problems) or '0 assembly problems')
