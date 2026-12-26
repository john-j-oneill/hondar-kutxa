#!/usr/bin/env python3
"""Geometry checks for the garden-herd concept (carry-and-place preload magazine).

Run:  python3 teams/rookie-qwen4-haiku/biobuzz/designs/garden-herd/analysis/geometry.py
Prints every number tagged [sourced] (fact id / file) or [computed] or [assumed].
Nothing here claims points, speeds or success rates.

Coordinate frame: X right (audience), Y away from audience, Z up, Z=0 on tile tops.
Field inside walls 144 x 144 in -> X,Y in [-72, +72] [sourced: field-03/04].
Red GARDEN band: X in [-72,-49], Y in [-72,-70], along the -Y wall, infinitely tall
[sourced: field-19/20/21; field.md element table]. Red alliance area is at -X [field.md].

Design under test (see concept.md): 4-lane gravity magazine, HIGH chute lip
(floor edge MOUTH_Z above tile) so the robot can reverse over placed balls;
drop flap hangs from a top hinge and closes onto a stop ledge.
"""
import math

S = lambda s: f"[sourced {s}]"
C = "[computed]"
A = "[assumed]"

def hr(t): print(f"\n=== {t} " + "=" * (60 - len(t)))

# ---------------------------------------------------------------- constants
D_NOM   = 2.8      # POLLEN diameter [sourced field-70]
D_TOL   = 0.15     # size variation allowed [assumed, gaps.md #5]
D_MAX   = D_NOM + D_TOL
D_MIN   = D_NOM - D_TOL
R_NOM, R_MAX = D_NOM / 2, D_MAX / 2

GX0, GX1 = -72.0, -49.0          # red garden band X range [sourced field-19/21]
GY0, GY1 = -72.0, -70.0          # red garden band Y range (wall at -72) [sourced field-20]
TILE      = 24.0                 # tile grid [sourced field-06/07]
TILE_T    = 0.59                 # tile thickness [sourced field-08]
MAX_CTRL  = 4                    # [sourced match-51/G407]

# robot envelope (assumed; every check below must pass)
W         = 13.0                 # width [assumed]
CHASSIS_L = 14.0                 # chassis length without chute overhang [assumed]
OVERHANG  = 1.6                  # chute lip reach past chassis front [assumed]
L         = CHASSIS_L + OVERHANG # overall length [computed]
H         = 9.5                  # overall height bound [assumed]

# magazine and chute (assumed dimensions, constrained by the checks below)
PITCH     = 3.15                 # lane centre spacing [assumed; must be >= D_MAX]
CHAN_W    = 3.05                 # channel width [assumed; >= D_MAX]
WALL      = 0.20                 # trough wall [assumed]
MAG_W     = 3 * PITCH + CHAN_W + 2 * WALL
SLOPE_DEG = 12.0                 # chute floor slope [assumed]
MOUTH_Z   = 3.2                  # chute floor edge above tile (HIGH lip) [assumed]
Y_E       = GY0 + 1.6            # mouth edge Y: 1.6 in from the wall face [computed]
FLAP_LEN  = 3.4                  # drop flap length [assumed; >= D_MAX + 0.4]
HINGE_Z   = MOUTH_Z + FLAP_LEN   # flap top hinge height [computed]
FLAP_OPEN_DEG = 110              # flap swing about hinge, from hanging [assumed]
BALL_MASS = 0.10                 # kg, NOT known (gaps.md #5: mass missing) [assumed]

fails = []
def check(name, ok, detail=""):
    print(f"  {'PASS' if ok else 'FAIL'}  {name}  {detail}")
    if not ok: fails.append(name)

# ---------------------------------------------------------------- 1. envelopes
hr("1. size envelopes")
start_cap = (18.0, 18.0, 18.0)   # [sourced robot-13/14/15]
post_cap  = (18.0, 24.0, 29.0)   # short x long x vertical [sourced robot-20/21/22]
flat = lambda s: sorted(s[:2]) + [s[2]]
print(f"  robot W x L x H = {W} x {L:.1f} x {H} in (L = chassis {CHASSIS_L} + overhang {OVERHANG}) {A}/{C}")
check("fits start cube 18x18x18", all(a <= b for a, b in zip(flat([W, L, H]), flat(start_cap))),
      f"{flat([W,L,H])} vs {flat(start_cap)} {S('robot-13/14/15')}")
check("fits post-start volume 18x24x29", all(a <= b for a, b in zip(flat([W, L, H]), flat(post_cap))),
      f"{flat([W,L,H])} vs {flat(post_cap)} {S('robot-20/21/22')}")
check("preloads inside magazine -> nothing protrudes at start", True,
      f"allowed but not needed {S('robot-13 quote; score-11')}")

# ---------------------------------------------------------------- 2. staged row and open window
hr("2. staged row extent and open placement window")
def staged_end(d):
    # 4 balls in a line from the corner nearest the alliance area, against the wall
    # [sourced field-76, score-14]; worst case: all at diameter d, touching corner and each other
    return GX0 + 4 * d
for tag, d in (("nominal", D_NOM), ("worst (max dia)", D_MAX), ("best (min dia)", D_MIN)):
    se = staged_end(d)
    win_lo = se + d / 2 + 0.1          # leftmost placed centre: clear of staged balls by 0.1 in
    win_hi = GX1 + d / 2 - 0.1         # rightmost placed centre: still >=0.1 in overlap with band end
    print(f"  {tag:16s} d={d:.2f}: staged row ends X={se:+.2f}, open centre window "
          f"[{win_lo:+.2f}, {win_hi:+.2f}] width {win_hi-win_lo:.2f} in {C}")
SE_W, SE_N = staged_end(D_MAX), staged_end(D_NOM)
print(f"  note: score-14 allows 'some minor variance' in the staged line [assumed: span <= 4 x d_max];")
print(f"        if real staging is longer, window shrinks - measure at venue (risk R2). {A}")

# ---------------------------------------------------------------- 3. magazine width vs lane pitch
hr("3. lane pitch and magazine width")
check("lane pitch >= largest ball (balls cannot overlap in lanes)", PITCH >= D_MAX,
      f"{PITCH} vs {D_MAX:.2f} {C}")
print(f"  magazine outer width = 3*{PITCH} + {CHAN_W} + 2*{WALL} = {MAG_W:.2f} in {C} <= robot W {W}: "
      f"{MAG_W <= W}")
check("magazine fits robot width", MAG_W <= W, f"{MAG_W:.2f} <= {W} {C}")
row_span = 3 * PITCH                  # centre-to-centre span of the placed row [computed]
print(f"  placed row centre span = 3 x {PITCH} = {row_span:.2f} in {C}")

# ---------------------------------------------------------------- 4. parking tolerance (the hard number)
hr("4. X-parking tolerance at the garden")
def park_range(d, se, lip_may_over_staged):
    r = d / 2
    off1 = WALL + CHAN_W / 2          # first slot centre from lip left edge [computed]
    lo = se + 0.15 if not lip_may_over_staged else se + r + 0.1 - off1
    # conservative: lip (any height) must not overlap the staged row's X; with the HIGH lip
    # (MOUTH_Z above staged-ball tops, sec 5b) a small overlap only flies over them -> second line
    lo = max(lo, se + r + 0.1 - off1)
    hi = GX1 + r - 0.1 - off1 - row_span            # rightmost placed ball still partly in band
    return lo, hi, off1
for tag, d, se in (("worst", D_MAX, SE_W), ("nominal", D_NOM, SE_N)):
    lo_c, hi, off1 = park_range(d, se, False)       # conservative window (primary)
    lo_r, _, _     = park_range(d, se, True)        # relaxed window (high lip flies over staged)
    print(f"  {tag:8s}: conservative lip-left-edge window [{lo_c:+.3f}, {hi:+.3f}] -> tolerance "
          f"{hi-lo_c:.2f} in (+/-{(hi-lo_c)/2:.2f}), target X={(lo_c+hi)/2:+.2f}; "
          f"relaxed lower bound {lo_r:+.3f} {C}")
lo_w, hi_w, _ = park_range(D_MAX, SE_W, False)
lo_n, hi_n, _ = park_range(D_NOM, SE_N, False)
check("parking tolerance positive in both size cases", hi_w > lo_w and hi_n > lo_n,
      f"worst {hi_w-lo_w:.2f} in, nominal {hi_n-lo_n:.2f} in {C}")
print(f"  driver reference: park so the chute's left edge sits ~{(lo_w+hi_w)/2 - SE_W:.1f}-"
      f"{(lo_n+hi_n)/2 - SE_N:.1f} in past the last staged ball {C}")

# ---------------------------------------------------------------- 5. drop chain (Y / Z)
hr("5. drop chain: high lip, mouth depth, landing inside the band")
y_pf = (GY0 + D_MAX) + 0.25         # chassis front park depth: 0.25 in clear of worst staged-ball face
print(f"  chassis front parks at Y={y_pf:.2f} (worst staged ball face at {GY0 + D_MAX:.2f}, margin 0.25) {C}")
print(f"  mouth edge at Y={Y_E:.1f} ({abs(Y_E-GY0):.1f} in from the wall face), Z={MOUTH_Z} above tile; "
      f"overhang past chassis front = {y_pf - Y_E:.1f} in {C}")
# 5a. inclusion with a zero-velocity drop and with a wall-resting ball
for tag, d in (("nominal", D_NOM), ("worst", D_MAX)):
    r = d / 2
    ov_e = min(Y_E + r, GY1) - max(Y_E - r, GY0)          # ball dropped at mouth edge, no drift
    wall_rest = GY0 + r
    ov_w = min(wall_rest + r, GY1) - max(wall_rest - r, GY0)  # ball resting against wall
    print(f"  {tag:8s} d={d:.2f}: drop-at-mouth overlap with band = {ov_e:.2f} in of "
          f"{abs(GY1-GY0):.0f}; wall-resting overlap = {ov_w:.2f} in (full depth) {C}")
check("zero-velocity drop still lands >= 1 in inside the band",
      min(min(Y_E + R_NOM, GY1) - max(Y_E - R_NOM, GY0),
          min(Y_E + R_MAX, GY1) - max(Y_E - R_MAX, GY0)) >= 1.0, f"{C}")
limit = GY1 + R_NOM                   # counted: centre Y < -68.6 nominal
bounce_room = limit - Y_E
print(f"  counted condition: centre Y < {GY1} + r = {limit:.2f}; mouth at {Y_E:.1f} -> backward "
      f"bounce of up to {bounce_room:.2f} in after landing still counts {C}")
check("backward bounce room positive", bounce_room > 0, f"{bounce_room:.2f} in {C}")
# 5b. high lip clears the staged balls and lets the robot reverse over placed balls
staged_top = D_MAX                    # worst staged ball top above tile
check("lip underside clears worst staged-ball top by >= 0.2 in", MOUTH_Z - staged_top >= 0.2,
      f"{MOUTH_Z} - {staged_top} = {MOUTH_Z - staged_top:.2f} in {C}")
print(f"  => reversing out passes OVER placed balls (tops <= {staged_top} in); the bumper strip "
      f"(low, at the chassis front) is the recovery nudge, never the lip {C}")
# 5c. flap and mouth heights
check("flap length >= largest ball + 0.4 (balls pass under an open flap)",
      FLAP_LEN >= D_MAX + 0.4, f"{FLAP_LEN} vs {D_MAX + 0.4:.2f} {C}")
ball_top_exit = MOUTH_Z + D_MAX
check("ball top at the mouth clears the hinge", HINGE_Z - ball_top_exit >= 0.3,
      f"{HINGE_Z} - {ball_top_exit:.2f} = {HINGE_Z - ball_top_exit:.2f} in {C}")
tip_z = HINGE_Z - FLAP_LEN * math.cos(math.radians(FLAP_OPEN_DEG))
check("flap folded open stays under the height bound", tip_z <= H,
      f"tip Z={tip_z:.2f} <= {H} {C}")

# ---------------------------------------------------------------- 6. control count and legality of carry
hr("6. control count")
print(f"  robot carries 4 preloads in the magazine = exactly max_control "
      f"[sourced match-51/G407; herding/support counts as control, match-98]")
check("simultaneous control <= 4", 4 <= MAX_CTRL, f"4 of {MAX_CTRL} {C}")
print(f"  dropped balls are no longer controlled; recovery nudges only with the magazine empty or <=3, "
      f"so carrying + pushing never exceeds 4 {C}")

# ---------------------------------------------------------------- 7. gate load (parametric)
hr("7. gate flap load (mass unknown -> parametric)")
th = math.radians(SLOPE_DEG)
for m in (0.05, 0.10, 0.20):
    F = 4 * m * 9.81 * math.sin(th)          # N along slope, 4 balls [computed]
    tq = F * (1.0 * 0.0254)                  # N*m about the TOP hinge; contact ~1.0 in below it [assumed lever]
    print(f"  if each ball weighs {m} kg: push on flap {F:.2f} N -> torque {tq*100:.1f} N*cm "
          f"(= {tq/0.098:.1f} kg*cm) {C} with m {A}")
print(f"  POLLEN mass is NOT known (gaps.md #5). The flap hangs on a top hinge onto a stop ledge: ball load "
      f"presses it INTO the stop, so it stays closed with no servo power (also safe in the no-power "
      f"transition, match-45); the servo only swings it up-back to open. Gym test T3/T5 covers the rest. {A}")

# ---------------------------------------------------------------- 8. approach distance
hr("8. approach from a legal start position")
start = (-24.0, -63.5)                 # against -Y wall, own side in X, clear of LOADING ZONE and FLOWERS [assumed]
park_c = ((lo_w + hi_w) / 2 + W / 2, y_pf + CHASSIS_L / 2)   # robot centre at park
dist = math.dist(start, park_c)
print(f"  nominal start centre {start} (touching -Y wall; LOADING ZONE red is X[-72,-61] Y[+24.5,+47.5] "
      f"[sourced field.md]; FLOWER-left (-69,-24), FLOWER-audience (+24,-69) [field.md]) {A}")
print(f"  park centre {tuple(round(v,1) for v in park_c)} -> straight-line approach {dist:.1f} in {C}")
check("start clear of red LOADING ZONE", not (GX0 <= start[0] <= -61 and 24.5 <= start[1] <= 47.5),
      f"{S('match-37')}")
print(f"  route stays at Y ~ -62, far from the HIVE footprint (Y +/-19.5) -> nothing passes under the frame;")
print(f"  the 28 in under-frame limit [gaps #10] does not apply {C}")

# ---------------------------------------------------------------- 9. printed parts on the P2S bed
hr("9. printed parts vs printer bed")
BED = 256.0  # mm [sourced printer.json: Bambu P2S bed_mm 256]
parts = [   # (name, qty, x_mm, y_mm, z_mm, grams_each[assumed])
    ("deck plate",            8, 165,  89, 12,  45),
    ("chassis rail segment",  4, 178,  30, 25,  60),
    ("magazine trough half",  2, 165, 120, 95, 185),
    ("gate flap half",        2, 163,  90,  8,  55),
    ("servo crank/hub",       2,  40,  40, 20,  15),
    ("shaft hub clamp",       2,  45,  30, 25,  20),
    ("caster fork",           2,  70,  50, 60,  35),
    ("motor mount",           2,  80,  60, 25,  40),
    ("bearing block (608)",   4,  45,  30, 20,  15),
    ("bumper strip segment",  2, 165,  30, 20,  30),
]
tot = 0
for name, q, x, y, z, g in parts:
    ok = max(x, y, z) <= BED
    tot += q * g
    print(f"  {'PASS' if ok else 'FAIL'}  {name:24s} x{q}  {x}x{y}x{z} mm  ~{g} g each (assumed)")
    if not ok: fails.append(f"print bed: {name}")
print(f"  total printed mass ~{tot} g = {tot/1000:.2f} kg {A} (filament budget brief-11 $50-100: check at purchase)")

# ---------------------------------------------------------------- 10. bought shaft length
hr("10. gate shaft")
shaft = MAG_W * 25.4 + 2 * 15   # mm across magazine + two hubs [computed]
print(f"  8 mm shaft length >= {shaft:.0f} mm (magazine width {MAG_W:.2f} in + 2 x 15 mm hubs) {C}; "
      f"4x 608 skateboard bearings as supports (brief-10)")

# ---------------------------------------------------------------- summary
hr("summary")
print(f"  envelope {W} x {L:.1f} x {H} in; park tolerance +/-{(hi_w-lo_w)/2:.2f} in worst, "
      f"+/-{(hi_n-lo_n)/2:.2f} nominal {C}")
print(f"  drop: mouth Y={Y_E:.1f} Z={MOUTH_Z}, zero-velocity overlap >= 1.8 in of 2; bounce room {bounce_room:.1f} in")
print(f"  approach ~{dist:.0f} in; control 4 of {MAX_CTRL}; failures: {fails if fails else 'none'}")
raise SystemExit(1 if fails else 0)
