"""Draws sketch.svg from design.json: a section through the steering axis and a top view, one scale.
python3 sketch.py [also.png]"""
import json, math, sys
from pathlib import Path
sys.dont_write_bytecode = True
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D.parents[4] / 'games/swerve-module'))
import check_design as cd, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon
from build123d import Box, Location
c = json.load(open(D/'design.json')); ax = c['axis'][0]; P = {p['name']: p for p in c['parts']}
col = dict(motor='#8a8a8a', motor_part='#8a8a8a', servo='#4477cc', servo_part='#88aadd', sensor='#22aa55', sensor_part='#22aa55',
           magnet='#dd2222', wheel='#333333', bearing='#ee9922', shaft='#aa44aa', gear='#44bbbb', belt='#111111', printed='#d9c9a3',
           plug='#ff88aa', wire='#e0662a', fastener='#666666')
plt.rcParams['svg.fonttype'] = 'none'
fig, (a1, a2) = plt.subplots(1, 2, figsize=(17, 9.5), facecolor='white', gridspec_kw=dict(width_ratios=[1, 1]))
slab = Location((ax, 50, 80))*Box(0.2, 200, 200)
for p in c['parts']:
    s = cd.solid(p); b = s.bounding_box(); g = p['group']
    hit = (s & slab) if b.min.X <= ax <= b.max.X else None
    if hit and hit.solids():
        for q in hit.solids():
            bb = q.bounding_box()
            a1.add_patch(Rectangle((bb.min.Y, bb.min.Z), bb.max.Y-bb.min.Y, bb.max.Z-bb.min.Z, fc=col[g], ec='black', lw=.4,
                                   zorder=3 if g in ('shaft', 'fastener', 'magnet') else 2))
    elif g in ('motor', 'motor_part', 'servo') or p['name'] in ('jack_gear', 'jp_teeth', 'mp_teeth', 'servo_pulley', 'jack_shaft'):
        a1.add_patch(Rectangle((b.min.Y, b.min.Z), b.max.Y-b.min.Y, b.max.Z-b.min.Z, fill=False, ec=col[g], ls='--', lw=1, zorder=5))
for p in sorted(c['parts'], key=lambda p: p['at'][2]):
    g = p['group']; x, y = p['at'][:2]
    if g == 'fastener' and not p['name'].startswith(('frame', 'mot', 'srv_scr', 'br_scr', 'set_clamp')): continue
    kw = dict(fill=False, ec=col[g] if g != 'printed' else '#a08850', lw=1)
    if p['shape'] in ('cyl', 'tube') and p.get('axis', 'z') == 'z':
        a2.add_patch(Circle((x, y), p['d']/2, **kw))
    elif p['shape'] == 'box':
        w, h = p['size'][:2]; t = math.radians(p.get('rot', [0, 0, 0])[2])
        a2.add_patch(Polygon([(x+dx*math.cos(t)-dy*math.sin(t), y+dx*math.sin(t)+dy*math.cos(t))
                              for dx, dy in ((-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2))], **kw))
    else:
        b = cd.solid(p).bounding_box(); a2.add_patch(Rectangle((b.min.X, b.min.Y), b.max.X-b.min.X, b.max.Y-b.min.Y, **kw))
sweep = math.hypot(P['tyre_and_hub']['d']/2, P['tyre_and_hub']['len']/2)
a2.add_patch(Rectangle((0, 0), 100, 100, fill=False, ec='red', lw=1.5, ls='-.'))
a2.add_patch(Circle((ax, ax), sweep, fill=False, ec='black', ls=':')); a2.plot(ax, ax, 'r+', ms=14)
for z, ls, color in ((0, '-', 'black'), (10, ':', 'red'), (150, ':', 'red')): a1.axhline(z, color=color, lw=.8, ls=ls)
a1.axvline(ax, color='red', lw=.7, ls='-.'); a1.axvline(0, color='red', lw=.7); a1.axvline(100, color='red', lw=.7)

def at(n, dy=0, dz=0): p = P[n]['at']; return (p[1]+dy, p[2]+dz)
def labels(a, items, x_text, ha, lo, hi):
    """items = [(text, point)], stacked between lo and hi in the order of the points' heights."""
    items = sorted(items, key=lambda i: i[1][1])
    ys = [lo + (hi-lo)*k/max(1, len(items)-1) for k in range(len(items))]
    for (txt, xy), ty in zip(items, ys):
        a.annotate(txt, xy=xy, xytext=(x_text, ty), ha=ha, va='center', fontsize=9, zorder=10,
                   arrowprops=dict(arrowstyle='-', lw=.6, color='#444'))
labels(a1, [('floor gap 10', (ax+40, 10)), ('right arm', at('fk_legb', 2)), ('right wheel 608', at('wheel_brg_right', 0, 8)),
            ('crown pinion 13T on the post', at('crown_pinion', 6)), ('608 B', at('brg_B', 8)), ('608 A', at('brg_A', 8)),
            ('pod pinion 16T, held under the ring', at('pod_pinion', 7)), ('6003 in the ring, under a lip', at('brg_ring', 15)),
            ('ring 23T + 34T', at('ring_gear', 20)), ('6003 frame bearing, lower', at('brg_neck_low', 15)),
            ('6003 frame bearing, upper', at('brg_neck_up', 15)), ('clutch pulley 30T on the neck', at('neck_pulley', 8)),
            ('magnet in the neck', at('magnet', 2)), ('AS5600 board', at('sensor', 9)), ('sensor bridge', at('br_bar', 5))], 78, 'left', 4, 163)
labels(a1, [('wheel 60 x 25, TPU tyre', (ax-9, 6)), ('axle: 5 hex, 41', (ax-18, 30)), ('left wheel 608, set out', at('wheel_brg_left', 0, -8)),
            ('left arm', at('fk_armL', 0, -8)), ('crown teeth 27T', (ax+16, 46)), ('pod fork: arms, deck, neck (one print)', at('fk_deck', -10)),
            ('5 hex steel core, z 61 to 106', (ax, 78)), ('neck 16.9: weakest at z 84', (ax-6, 86)), ('motor (behind, dashed)', (66, 108)),
            ('jack gear and shaft (behind)', (62, 130))], -12, 'right', 4, 152)
labels(a2, [('motor, shaft up,\nslides 2', (90, 86)), ('drive belt 200, 40T:40T', (50, 80)), ('motor cables up\nthe clip leg', (99, 45)),
            ('servo MG995,\nslides 2.5', (90, 22)), ('steering belt 160, 36T:30T', (62, 49)), ('sensor lead', (80, 13))], 112, 'left', 6, 94)
labels(a2, [('jackshaft + 19T gear', (11, 66)), ('frame flanges (4)', (5, 92)), ('sensor bridge', (14, 38)),
            (f'wheel sweep r{sweep:.1f}', (ax-sweep*.7, ax-sweep*.7)), ('100 mm square\n(corner at 0,0)', (0, 3))], -8, 'right', 3, 92)
# the slide slots: each screw's run
for sl in json.load(open(D/'bodies.json'))['slides']:
    for n, p in P.items():
        if n.endswith('_s') and n.startswith('mot_scr' if sl['what'] == 'motor' else 'srv_scr'):
            q = [(p['at'][0]-sl['toward'][0]*(t-sl['centre']), p['at'][1]-sl['toward'][1]*(t-sl['centre'])) for t in sl['travel']]
            a2.plot(*zip(*q), color='red', lw=3.5, solid_capstyle='round', zorder=20)
a1.set_xlim(-75, 160); a1.set_ylim(-5, 170); a1.set_aspect('equal'); a1.set_title(f'Section through the steering axis (y-z plane at x = {ax:g}), mm')
a2.set_xlim(-45, 150); a2.set_ylim(-12, 115); a2.set_aspect('equal'); a2.set_title('Top view, mm (x, y from the robot corner)')
plt.tight_layout()
# one scale in both views
fig.canvas.draw()
s = [a.get_window_extent().width/(a.get_xlim()[1]-a.get_xlim()[0]) for a in (a1, a2)]
i = int(s[1] > s[0]); a = (a1, a2)[i]
lim = a.get_xlim(), a.get_ylim(); k = max(s)/min(s)
for get, set_ in ((0, a.set_xlim), (1, a.set_ylim)):
    m = sum(lim[get])/2; h = (lim[get][1]-lim[get][0])/2*k; set_(m-h, m+h)
plt.savefig(D/'sketch.svg', facecolor='white')
if len(sys.argv) > 1: plt.savefig(sys.argv[1], dpi=90, facecolor='white')
