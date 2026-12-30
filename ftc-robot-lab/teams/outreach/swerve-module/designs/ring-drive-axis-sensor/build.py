"""Walks the build order: each group moves in along its path past what is already there, gear teeth at full tip size,
then checks that a 3 mm hex key reaches each screw. Also: radial screws swept as they turn, each print one piece,
a 7 mm deep 4.2 hole with plastic round it behind each blind insert, both belt slides at their ends, wires clear."""
import json, math, sys
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[4] / 'games/swerve-module'))
import check_design as cd
from build123d import Location, Rotation

c = json.load(open(HERE/'design.json'))
ADD = 1.25   # one module: gear teeth from pitch to tip
TEETH = {'ring_teeth', 'ring_gear', 'jack_gear', 'pod_pinion', 'crown_pinion'}
P = {p['name']: p for p in c['parts']}
def make(p):
    q = dict(p)
    if p['name'] in TEETH: q['d'] = p['d'] + 2*ADD
    return cd.solid(q)
S = {n: make(p) for n, p in P.items()}
BB = {n: s.bounding_box() for n, s in S.items()}
def pick(*keys):
    out = []
    for k in keys:
        hit = [n for n in P if (n.startswith(k[:-1]) if k.endswith('*') else n == k)]
        assert hit, k
        out += hit
    return out

def vol(a, b):
    both = a & b
    return sum(x.volume for x in both.solids()) if both else 0

def sweep(group, present, off, step=1.0):
    """Move group from off to home. Returns the overlaps with what is present."""
    bad = {}
    way = [(0, 0, 0)] + (list(off) if isinstance(off, list) else [off])
    path = []
    for a, z in zip(way, way[1:]):
        n_ = max(1, int(math.dist(a, z)/step))
        path += [[a[i]+(z[i]-a[i])*k/n_ for i in range(3)] for k in range(n_+1)]
    for v in reversed(path):
        T = Location(v)
        for n in group:
            b = BB[n]
            for q in present:
                o = BB[q]
                if any(getattr(b.min, a)+v[i] > getattr(o.max, a) or getattr(o.min, a) > getattr(b.max, a)+v[i] for i, a in enumerate('XYZ')):
                    continue
                if cd.allowed(P[n], P[q]): continue
                x = vol(T*S[n], S[q])
                if x > 2: bad.setdefault((n, q), (round(x), [round(t, 1) for t in v]))
    return bad

def key_free(start, direction, present, skip, reach=60, dia=3.0):
    """Is a straight hex key clear from the screw head outwards?"""
    i = 'xyz'.index(direction[1])
    sgn = 1 if direction[0] == '+' else -1
    mid = list(start); mid[i] += sgn*(reach/2 + 0.3)
    key = cd.solid(dict(shape='cyl', d=dia, len=reach, at=mid, axis=direction[1]))
    kb = key.bounding_box(); hits = []
    for q in present:
        if q in skip: continue
        o = BB[q]
        if any(getattr(kb.min, a) > getattr(o.max, a) or getattr(o.min, a) > getattr(kb.max, a) for a in 'XYZ'): continue
        if vol(key, S[q]) > 1: hits.append(q)
    return hits

def head_end(n, direction):
    p = P[n]; i = 'xyz'.index(direction[1]); at = list(p['at'])
    at[i] += (1 if direction[0] == '+' else -1)*p['len']/2
    return at

# (what, parts, travel it arrives from, screws to drive as (name, side the key comes from))
FORK = ('fk_*', 'neck_foot', 'neck_low', 'neck_seat', 'neck_seat2', 'neck', 'neck_top', 'neck_groove', 'neck_tip', 'ins_axle')
DECK = ('dk_*', 'ins_br_*')
STAGES = [
 ('fork on the bench', FORK, None, []),
 ('steel core up into the neck', ('neck_core',), (0, 0, -60), []),
 ('608 A from above', ('brg_A',), (0, 0, 30), []),
 ('608 B in from the right, then up', ('brg_B',), [(0, 0, -9), (0, 30, -9)], []),
 ('wheel, bearings and sleeves up between the arms', ('tyre_and_hub', 'hub_*', 'crown_disc', 'crown_teeth', 'wheel_brg_*', 'sleeve*'), (0, 0, -75), []),
 ('axle from the right', ('axle',), (0, 60, 0), []),
 ('axle set screw', ('set_axle_*',), (0, 0, -15), [('set_axle_h', '-z')]),
 ('crown pinion from the right onto the post', ('cp_floor', 'crown_pinion', 'cp_boss'), (0, 30, 0), []),
 ('side shaft from above', ('side_shaft',), (0, 0, 50), []),
 ('pod pinion from above', ('pp_*', 'pod_pinion'), (0, 0, 50), []),
 ('ring with its 6003 from above', ('ring_*', 'brg_ring'), (0, 0, 70), []),
 ('spacer 1.2', ('spacer1',), (0, 0, 70), []),
]
BENCH_DECK = [
 ('deck on the bench', DECK, None, []),
 ('lower neck 6003 from below', ('brg_neck_low',), (0, 0, -40), []),
 ('spacer 10 from above', ('spacer2',), (0, 0, 40), []),
 ('upper neck 6003 from above', ('brg_neck_up',), (0, 0, 40), []),
 ('jack 608 lower from below', ('brg_jack_low',), (0, 0, -30), []),
 ('jack 608 upper from above', ('brg_jack_up',), (0, 0, 30), []),
 ('jack gear and shaft from below', ('jack_gear', 'jg_*', 'jack_shaft', 'ins_jg'), (0, 0, -50), []),
 ('jack set screw', ('set_jg_*',), (-15, 0, 0), [('set_jg_h', '-x')]),
]
def rest(names): return [n for n in names]
def run():
    problems, present, deck = [], [], []
    def stage(what, keys, off, screws, have):
        g = pick(*keys)
        if off:
            for (n, q), (v, at) in sweep(g, have, off).items():
                problems.append(f'{what}: {n} hits {q} ({v} mm3 at offset {at})')
        have += g
        for n, side in screws:
            stem = n[:-2]
            hits = key_free(head_end(n, side), side, have, {stem+'_h', stem+'_s'} | {'set_boss': {'motor_boss'}, 'set_clamp': {'npu_hub'}, 'br_scr_a': {'br_bar'}, 'br_scr_b': {'br_bar'}}.get(stem, set()))  # its own hole
            if hits: problems.append(f'{what}: key to {stem} blocked by {hits[:4]}')
    for s in STAGES: stage(*s, present)
    for s in BENCH_DECK: stage(*s, deck)
    for (n, q), (v, at) in sweep(deck, present, (0, 0, 90), 1.5).items():
        problems.append(f'deck unit down onto the neck: {n} hits {q} ({v} mm3 at {at})')
    present += deck
    for s in [
     ('jack pulley from above', ('jp_*', 'ins_jp'), (0, 0, 40), []),
     ('jack pulley set screw', ('set_jp_*',), (-15, 0, 0), [('set_jp_h', '-x')]),
     ('neck clutch pulley from above', ('npu_*', 'neck_pulley', 'ins_clamp'), (0, 0, 40), []),
     ('clamp screw through the groove', ('set_clamp_*',), (15, 0, 0), [('set_clamp_h', '+x')]),
     ('magnet', ('magnet',), (0, 0, 20), []),
    ]: stage(*s, present)
    # motor, shaft and boss screw on the bench, then up under the plate
    motor = []
    stage('motor on the bench', ('motor', 'motor_boss'), None, [], motor)
    stage('motor shaft', ('motor_shaft',), (0, 0, 30), [], motor)
    stage('boss set screw', ('set_boss_*',), (0, -10, 0), [('set_boss_h', '-y')], motor)
    for (n, q), (v, at) in sweep(motor, present, (0, 0, -130), 2.0).items():
        problems.append(f'motor up: {n} hits {q} ({v} mm3 at {at})')
    present += motor
    mot = [(f'mot_scr{i}_h', '+z') for i in range(2)]; srv = [(f'srv_scr{i}_h', '+z') for i in range(2)]
    for s in [('motor screws', ('mot_scr*',), (0, 0, 20), mot),
              ('motor pulley', ('mp_*', 'ins_mp'), (0, 0, 40), []),
              ('motor pulley set screw', ('set_mp_*',), (-15, 0, 0), [('set_mp_h', '-x')]),
              ('servo with horn and pulley from above', ('servo', 'servo_ears', 'servo_spline', 'servo_horn', 'servo_pulley'), (0, 0, 70), []),
              ('servo screws, washers, nylocks', ('srv_*',), None, srv),
              ('belts', ('belt_*',), None, []),
              ('tension with both belts on', (), None, mot + srv)]:
        stage(*s, present)
    bench = []
    stage('bridge on the bench', ('br_post_*', 'br_bar', 'br_pin*', 'ins_sn'), None, [], bench)
    stage('board and screw', ('sensor', 'sensor_chip', 'sn_scr*'), (0, 0, -30), [('sn_scr_h', '-z')], bench)
    for (n, q), (v, at) in sweep(bench, present, (0, 0, 40), 1.0).items():
        problems.append(f'bridge down: {n} hits {q} ({v} mm3 at {at})')
    present += bench
    stage('bridge screws', ('br_scr*',), (0, 0, 30), [(f'br_scr_{n}_h', '+z') for n in 'ab'], present)
    stage('flange screws', ('frame_scr*', 'ins_frame*'), None, [(f'frame_scr{i}_h', '+z') for i in range(4)], present)
    stage('plugs and wires', ('plug_*', 'w_*'), None, [], present)
    missing = sorted(set(P) - set(present))
    if missing: problems.append(f'never placed: {missing}')
    # setting the clutch: with everything on, turn the wheel until the key reaches the screw
    axis = P['neck']['at'][:2]
    skip = {'set_clamp_h', 'set_clamp_s', 'npu_hub', 'npu_wall', 'ins_clamp'}
    head = head_end('set_clamp_h', '+x')
    key = cd.solid(dict(shape='cyl', d=3.0, len=60, at=[head[0]+30.3, head[1], head[2]], axis='x'))
    open_at = []
    for deg in range(0, 360, 15):
        T = Location((*axis, 0))*Rotation(0, 0, deg)*Location((-axis[0], -axis[1], 0))
        k = T*key
        if not any(vol(k, S[q]) > 1 for q in present if q not in skip and not P[q].get('steers')): open_at.append(deg)
    if not open_at: problems.append('no wheel angle lets a key reach the clamp screw once built')
    else: print('clamp screw can be set with the wheel turned to', open_at, 'deg')
    slides = json.load(open(HERE/'bodies.json'))
    # belt slides: everything that moves, at both ends of its travel
    for sl in slides['slides']:
        moving = pick(*sl['moves']); rest_ = [n for n in P if n not in moving and not n.startswith(('belt_', 'w_'))]
        for end in sl['travel']:
            d = end - sl['centre']                       # longer centres = away from the other pulley
            off = [-sl['toward'][0]*d, -sl['toward'][1]*d, 0]
            T = Location(off)
            for n in moving:
                b = BB[n]
                if b.max.X+off[0] > 100.05 or b.max.Y+off[1] > 100.05 or b.min.X+off[0] < -0.05 or b.min.Y+off[1] < -0.05:
                    problems.append(f"{sl['what']} at centres {end}: {n} leaves the 100 square")
                for q in rest_:
                    if cd.allowed(P[n], P[q]) or (n.startswith(('plug', 'mot_scr', 'srv_')) and q.startswith(('w_', 'plug_w'))): continue
                    x = vol(T*S[n], S[q])
                    if x > 2: problems.append(f"{sl['what']} at centres {end}: {n} hits {q} ({x:.0f} mm3)")
    # the motor at both ends of its slide, against the pod turned every 3 degrees
    sl = slides['slides'][0]
    for end in sl['travel']:
        d = end - sl['centre']; T = Location((-sl['toward'][0]*d, -sl['toward'][1]*d, 0))
        mot_ = T*S['motor']; bm = mot_.bounding_box(); hit = None
        near_ = [n for n in P if P[n].get('steers') and BB[n].max.Z > bm.min.Z]
        for deg in range(0, 360, 3):
            R_ = Location((*axis, 0))*Rotation(0, 0, deg)*Location((-axis[0], -axis[1], 0))
            for n in near_:
                if cd.reach(P[n], S[n], axis) < 33: continue
                if vol(R_*S[n], mot_) > 1: hit = (n, deg)
        if hit: problems.append(f'motor at centres {end}: {hit[0]} hits it with the wheel at {hit[1]}')
        print(f'motor at centres {end}: pod turned, {"hit" if hit else "clear"}')
    # every screw reaches at least 3 mm into its insert (J6)
    for n in P:
        if not n.startswith('ins_') or n.startswith('ins_frame') and False: continue
        key_ = n[4:]
        name = {'axle': 'set_axle', 'clamp': 'set_clamp', 'jg': 'set_jg', 'jp': 'set_jp', 'mp': 'set_mp', 'br_a': 'br_scr_a',
                'br_b': 'br_scr_b', 'sn': 'sn_scr'}.get(key_, 'frame_scr' + key_[-1])
        sh, ins = P[name+'_s'], P[n]; i = 'xyz'.index(ins.get('axis', 'z'))
        lap = min(sh['at'][i]+sh['len']/2, ins['at'][i]+ins['len']/2) - max(sh['at'][i]-sh['len']/2, ins['at'][i]-ins['len']/2)
        if lap < 3: problems.append(f'{name}: only {lap:.1f} mm in its insert')
    # blind inserts: a 4.2 hole 7 deep from the mouth, inside its own print, nothing else in it
    d_ = slides['hole'][0]
    for ins, body, ax_, way, deep in slides['holes']:
        i = 'xyz'.index(ax_); at = list(P[ins]['at']); mouth = at[i] + way*P[ins]['len']/2
        c_ = list(at); c_[i] = mouth - way*deep/2
        hole = cd.solid(dict(shape='cyl', d=d_, len=deep, at=c_, axis=ax_))
        ring = cd.solid(dict(shape='tube', d=d_+1.6, hole=d_, len=deep, at=c_, axis=ax_))
        host = [cd.solid(P[n]) for n in slides['bodies'][body]]
        u = host[0]
        for h in host[1:]: u = u + h
        inside = vol(hole, u)/hole.volume; round_ = vol(ring, u)/ring.volume
        if inside < 0.93 or round_ < 0.8:
            problems.append(f'{ins}: only {inside:.0%} of the 7 mm hole and {round_:.0%} of a 0.8 wall are in {body}')
        for q in P:
            if q in slides['bodies'][body] or q.startswith(('ins_', 'set_', 'br_scr', 'sn_scr', 'br_post', 'br_bar')): continue
            if vol(hole, cd.solid(P[q])) > 2: problems.append(f'{ins}: {q} is in its 7 mm hole')
    # radial screws turn with their gear: sweep them as a full ring against everything that doesn't share the axis
    for stem, own in (('set_jg', ('jg_', 'jack_', 'ins_jg', 'set_jg', 'brg_jack', 'jp_', 'ring_gear')),
                      ('set_jp', ('jp_', 'jack_', 'ins_jp', 'set_jp', 'brg_jack', 'jg_', 'belt_drive'))):
        h = P[stem+'_h']; hub = P['jg_hub' if stem == 'set_jg' else 'jp_hub']
        R = math.dist(h['at'][:2], hub['at'][:2]) + h['len']/2
        ring = cd.solid(dict(shape='tube', at=[*hub['at'][:2], h['at'][2]], d=2*(R+0.3), hole=hub['d'], len=h['d']))
        for q in P:
            if not q.startswith(own) and vol(ring, S[q]) > 2: problems.append(f'{stem} hits {q} as it turns')
    # each printed body is one piece (solids that touch or overlap)
    for body, names in json.load(open(HERE/'bodies.json'))['bodies'].items():
        own = {n: cd.solid(P[n]) for n in names}
        left = set(names); groups = []
        while left:
            todo = [left.pop()]; g = []
            while todo:
                x = todo.pop(); g.append(x)
                for y in list(left):
                    if own[x].distance_to(own[y]) < 0.02: left.remove(y); todo.append(y)
            groups.append(sorted(g))
        if len(groups) > 1:
            groups.sort(key=len)
            problems.append(f'{body} is in {len(groups)} pieces: {groups[:-1]}')
    return problems

if __name__ == '__main__':
    p = run()
    print('\n'.join(p) or 'build order: 0 problems')
    sys.exit(bool(p))
