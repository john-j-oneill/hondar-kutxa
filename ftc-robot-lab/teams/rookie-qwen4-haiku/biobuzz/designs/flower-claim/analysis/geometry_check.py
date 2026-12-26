#!/usr/bin/env python3
"""geometry_check.py — flower-claim concept v2 (team rookie / biobuzz), stage 3.

Computes every geometry and timing number quoted in concept.md.
Run:  python3 teams/rookie-qwen4-haiku/biobuzz/designs/flower-claim/analysis/geometry_check.py

Tags on every number:
  [S] sourced   — from a file in this workspace; the citation is printed with it.
  [C] computed  — derived here from sourced/assumed inputs by this script.
  [A] assumed   — a design choice or estimate with no source; stage-3/4 must verify.

Sources used (paths relative to repo root /work/ftc-robot-lab):
  games/biobuzz/facts/{field,scoring,match,robot}.jsonl   rule/field facts by id
  games/biobuzz/limits.json                               which fact holds each limit
  games/biobuzz/field.md                                  field layout; red LZ and flowers
  games/biobuzz/gaps.md                                  assumed ranges (#3 #5 #7)
  games/biobuzz/manual/text/p087.txt + Figure 10-5        ordering of a filled FLOWER
  teams/rookie-qwen4-haiku/brief.jsonl                               team constraints (must brief-05/06)
  teams/rookie-qwen4-haiku/printer.json                              bed 256 mm [S]
  teams/rookie-qwen4-haiku/biobuzz/action_values.json                shared low/mid/high values [S]
  inventory/dimensions.csv                               vendor-sourced part dimensions

Robot v2.1: flat-lane head with a tall flat-face stop wall, a twin sliding-panel trap,
a blade pusher and a deck rack of preload POLLEN, on the same 2-link arm as v1.
t0: 3 POLLEN in the rack + 1 POLLEN in the lane (panels closed) = 4 contacts [match-39].
AUTO opens the panels so the lane ball drops onto the tile ahead and is abandoned; a wide
arc off the wall clears it. Cargo = TWO scooped NECTARs captured in one reverse pass
([wall][N1][N2], N1 innermost per Fig 10-5 ordering); at the flower N1 falls through the
aperture, then the blade pushes N2 over the bore and N2 stacks on N1 (holds = 2).
Fallback without any human preload handling: single-NECTAR trip (flat 2 pts + alt bottom
bonus). The head NEVER queues more balls than the aperture allows; release order is set by
the trap/blade sequence, not by ball position.
"""
import json, math
from pathlib import Path

ROOT = Path("/work/ftc-robot-lab")
OUT = []
def p(s=""):
    OUT.append(s); print(s)

FAILS = []
def check(ok, label):
    p(("  PASS  " if ok else "  FAIL  ") + label)
    if not ok: FAILS.append(label)

# ---------------------------------------------------------------- inputs ----
G_IN = 386.4       # in/s^2 [A standard]
# Field / flower geometry, inches, z=0 on tile top [S]
RING_FACE      = 21.5   # [S] field-53/61: top ring face height
OPENING_D      = 4.0    # [S] field-52/59: top opening diameter
BACKSTOP_H     = 1.25   # [S] field-54/62
BACKSTOP_FACE  = 1.89   # [S] field-67 centre->backstop inner face (wall side)
ANGLED_SEG     = 1.94   # [S] field-68 centre->angled segment
RING_EDGE_FAR  = 2.40   # [S] field-66 centre->far ring edge (field side)
TOL1           = 1.0    # [S] field-01/02 +/-1 in on drawn dims
RETRIEV_UND    = 3.55   # [S] field-55/63 underside of middle ring above tiles
MID_TH_NOM     = 0.4    # [A] middle-ring thickness not given; field-57/65 lower ring 0.4/0.43
MID_TOP_NOM    = RETRIEV_UND + MID_TH_NOM          # [C] 3.95 nominal top face
MID_TOP_FIG    = 5.37   # [A] conservative figure read of Fig 9-12/10-5 (gaps #3)
LOWER_HOLE     = 2.79   # [S] field-58/60 lower/middle ring hole
BALL_POL, BALL_NEC = 2.8, 3.6                      # [S] field-70/71 nominals
BALL_TOL       = 0.15   # [S] gaps #5 +/-0.15 on dia
MAX_POL, MAX_NEC = BALL_POL+BALL_TOL, BALL_NEC+BALL_TOL   # [C] 2.95 / 3.75
MIN_POL, MIN_NEC = BALL_POL-BALL_TOL, BALL_NEC-BALL_TOL   # [C] 2.65 / 3.45
C_NOM = 3.0                    # flower stand-off from its wall [S bounds field.md, A nominal]
RIM_CASES = (2.4, 3.5)         # field-side radial extent of rim/pipe sweep [S field-66 / A]

# Limits [S] robot-13/14/15 start cube; robot-20/21/22 post-start volume; match-51 cap.
CUBE = (18.0, 18.0, 18.0)
ENV_SHORT, ENV_LONG, ENV_VERT = 18.0, 24.0, 29.0
CTRL_MAX    = 4         # [S] match-51/G407; brief-05/06 must lines: <=4 motors, <=4 servos

# Sourced part data (inventory/dimensions.csv) [S]
CORE_HEX_MASS  = 0.198      # [S] REV-41-1300
CORE_HEX_STALL = 3.2        # [S] REV-41-1300 stall torque N.m
WHEEL_D_MM     = 90.0       # [S] REV-41-1354
SERVO_MASS     = 0.062      # [S] REV-41-3334 (mass only; torque/speed NEED DATASHEET)
BED_IN         = 256/25.4   # [S] printer.json -> 10.08 in

# Robot geometry (all [A] unless noted) --------------------------------------
CH_W, CH_L     = 12.0, 13.0        # chassis width/length [A]
DECK_Z         = 4.0               # deck top height [A]
PIVOT          = (0.0, 7.25)       # shoulder pivot, robot frame x fwd, z up [A]
L1 = L2         = 11.5             # link lengths [A]
OVER_WHEEL     = 0.6               # overall width = CH_W + 2*OVER_WHEEL [A]
CH_REAR, CH_FRONT = -CH_L/2, CH_L/2
AXLE_FRONT     = 6.0               # front axle robot-frame x [A]: moved aft-of-CoM fix — at
AXLE_REAR      = -6.5              # rear support at the back face [A]; section 7 checks CoM
JOINT_BLOB = 0.9                   # half-width of link/joint envelope for bbox padding [A]

# Head v2 local frame: origin at wrist (pitch) axis; +x forward (= s), +z up.
# APOFF offsets the wrist axis BEHIND the aperture centre (bore-relative lane dims + APOFF =
# head-local s). Same trick as v1's +3.55 throat offset: it keeps the PLACE wrist ~8 in ahead
# of the pivot instead of ~10, which is what makes bend >= 30 deg and reach margin >= 1 in.
APOFF         = 2.0                # [A] wrist axis sits 2.0 in field-side of aperture centre
HEAD_W        = 8.4                # head width across y [A]: 3.9 lane + 2x1.95 pockets + walls
AP_W          = 3.9                # [C] aperture width = MAX_NEC + 0.15 clr (gaps #5 rule)
FLOOR_Z       = -3.2               # floor TOP plane local z [A] (floor plate -3.6..-3.2)
PLATE_X1      = 1.85 + APOFF       # head BOTTOM-plate front edge, bore-relative 1.85 [A/C]:
                                   # < BACKSTOP_FACE so nothing on the head crosses the
                                   # backstop plane at any height (local value 3.85)
WALL_X        = 1.82 + APOFF       # stop-wall INNER face, bore-relative 1.82 [C]
WALL_T        = 0.25               # wall thickness outward [A]; wall stands ON the floor,
WALL_H        = 2.0                #   so wall body lives at z >= floor plane only
HEAD_X1       = WALL_X + WALL_T    # head front plane s (above floor only)
HEAD_X0       = -4.5               # head rear plane s (blade pocket mouth) [A]
BLADE_POCKET  = -4.0               # blade face at rest s [A]
AP_S0, AP_S1  = -2.0 + APOFF, WALL_X   # aperture s extent [C]: front forced by wall face;
                                   # length 3.82 >= MAX_NEC + 0.07 (min-ball corridor)
THROAT_S      = (AP_S0 + AP_S1)/2  # aperture centre local s = +1.91 (bore-relative -0.09)
PANEL_T       = 1.95               # each sliding panel y-coverage [A]
SEAM_GAP      = 0.1                # gap between closed panels [A]
BLADE_STROKE_ENVELOPE = 5.0        # printed rail length available [A]
WEDGE_RUN     = 1.3                # mouth wedge horizontal run [A]

# Cargo / masses [A unless noted]
HEAD_MASS     = 1.70               # shell+panels+blade+cradle+4 servos+hw, balls excl [A]
FOREARM_MASS  = 0.35
UARM_MASS     = 0.40
ELBOW_CLUSTER = CORE_HEX_MASS + 0.08
CHASSIS_MASS  = 2.30               # [A] v1 carried figure
CARGO_CASES   = (0.0, 0.6, 1.0)    # [A] two-NECTAR carry mass cases (gaps #5: ball masses unknown)

# Poses ----------------------------------------------------------------------
STOW_WRIST, STOW_TH = (4.2, 5.0), 0.0        # [A] head nested in deck cradle
SCOOP_WRIST, SCOOP_TH = (-10.62, 3.65), 0.0   # [A] head folded back, level, mouth to ball;
                                              # head front (wrist+HEAD_X1) clears chassis rear by 0.05
PLACE_WRIST_Z = 27.0                          # [C] release plane band, section 4
PLACE_TH      = 0.0
PLACE_D       = 10.0               # [A/C] robot centre -> bore centre at PLACE, see section 4c

# ------------------------------------------------------------- kinematics ---
def rot(th_deg, x, z):
    t = math.radians(th_deg); c, s = math.cos(t), math.sin(t)
    return (x*c - z*s, x*s + z*c)

def to_world(wrist, th, local):
    rx, rz = rot(th, local[0], local[1])
    return (wrist[0]+rx, wrist[1]+rz)

def ik(wx, wz, branch):
    dx, dz = wx-PIVOT[0], wz-PIVOT[1]
    R = math.hypot(dx, dz)
    if R > L1+L2-1e-9 or R < abs(L1-L2)+1e-9: return None
    a0 = math.atan2(dz, dx)
    b  = math.acos(max(-1.0, min(1.0, (L1*L1+R*R-L2*L2)/(2*L1*R))))
    th1 = a0 + branch*b
    elbow = (PIVOT[0]+L1*math.cos(th1), PIVOT[1]+L1*math.sin(th1))
    interior = math.degrees(math.acos(max(-1.0, min(1.0, (L1*L1+L2*L2-R*R)/(2*L1*L2)))))
    return dict(R=R, th1=math.degrees(th1), elbow=elbow, bend=180.0-interior)

HEAD_CORNERS = [(HEAD_X0,FLOOR_Z-0.4),(HEAD_X0,FLOOR_Z+WALL_H+0.2),
                (PLATE_X1,FLOOR_Z-0.4),(HEAD_X1,FLOOR_Z+WALL_H+0.2)]
def head_pts(wrist, th):
    pts = {f"corner({i})": to_world(wrist, th, c) for i, c in enumerate(HEAD_CORNERS)}
    pts["floor_rear"]  = to_world(wrist, th, (HEAD_X0, FLOOR_Z))
    pts["floor_front"] = to_world(wrist, th, (WALL_X, FLOOR_Z))
    pts["plate_front"] = to_world(wrist, th, (PLATE_X1, FLOOR_Z-0.4))
    pts["wall_top_f"]  = to_world(wrist, th, (HEAD_X1, FLOOR_Z+WALL_H))
    return pts

# ================================================================= SECTION 1
p("="*78); p("SECTION 1 — sources and hard inputs"); p("="*78)
p(f"  top ring face            {RING_FACE} in   [S field-53/61]")
p(f"  top opening dia          {OPENING_D} in   [S field-52/59]")
p(f"  backstop height / face   {BACKSTOP_H} in / {BACKSTOP_FACE} in from centre  [S field-54/62,67]")
p(f"  middle-ring underside    {RETRIEV_UND} in [S field-55/63]; top face {MID_TOP_NOM} [C nom] "
  f"or {MID_TOP_FIG} [A figure read]")
p(f"  ball dia nom/max/min  POLLEN {BALL_POL}/{MAX_POL}/{MIN_POL}   NECTAR "
  f"{BALL_NEC}/{MAX_NEC}/{MIN_NEC}  [S field-70/71 + gaps #5]")
p(f"  start cube {CUBE} [S robot-13/14/15]; post-start {ENV_SHORT}x{ENV_LONG}x{ENV_VERT} "
  f"[S robot-20/21/22]; control cap {CTRL_MAX} [S match-51]")

# ================================================================= SECTION 2
p(""); p("="*78); p("SECTION 2 — head lane: seating corridor and trap geometry"); p("="*78)
# Head-local s = bore-relative s + APOFF. Bore-relative values are quoted for field claims;
# lane-internal fits below use head-local values consistently.
WALL_BR  = WALL_X - APOFF          # stop-wall inner face, bore-relative = 1.82 [C]
PLATE_BR = PLATE_X1 - APOFF        # bottom-plate front edge, bore-relative = 1.85 [A/C]
FRONT_BR = HEAD_X1 - APOFF         # head front plane, bore-relative = 2.07 [C]
p(f"  stop-wall inner face f = +{WALL_BR} in bore-relative [C = {BACKSTOP_FACE} - 0.07 clr to "
  f"backstop plane]; head-local s = +{WALL_X} (wrist axis sits {APOFF} in behind the aperture)")
p(f"  aperture s in [{AP_S0-APOFF}, +{AP_S1-APOFF}] bore-relative = {AP_S1-AP_S0:.2f} in long, "
  f"{AP_W} in wide [C/A]; bottom-plate front edge +{PLATE_BR} < backstop plane {BACKSTOP_FACE} [C]")
check(PLATE_BR < BACKSTOP_FACE, f"bottom plate clears the backstop plane by {BACKSTOP_FACE-PLATE_BR:.2f} "
      f"in at every height => nothing on the head crosses that plane [C]")
floor_place = PLACE_WRIST_Z + FLOOR_Z
single_top = RING_FACE + TOL1 + BACKSTOP_H          # ring +1 only  = 23.75 [C]
double_top = RING_FACE + 2*TOL1 + BACKSTOP_H        # ring +1 AND backstop +1 = 24.75 [C]
p(f"  wall body (bore-relative s {WALL_BR}..+{FRONT_BR}) stands ON the floor => it lives at "
  f"z >= floor plane; single-extreme worst backstop top = {RING_FACE}+{TOL1}+{BACKSTOP_H} = "
  f"{single_top:.2f}; floor plane at PLACE = {floor_place:.2f} => clearance "
  f"{floor_place-single_top:.2f} in [C]")
check(floor_place > single_top, "floor plane clears the single-extreme worst backstop top [C]")
p(f"  DOUBLE-EXTREME window (ring +1 AND backstop +1 => top {double_top:.2f}) rises above the "
  f"{floor_place:.2f} floor plane; it can only touch the head if the backstop FACE also sits "
  f"field-side of s=+{FRONT_BR} (plate edge {PLATE_BR} gives {FRONT_BR-PLATE_BR:.2f} in of "
  f"shield); mitigation: measure face and top on the match-day flower (T405) and add a park "
  f"offset; contact during scoring is legal [S match-72]. FLAG.")
p("")
p("  Seating corridor: ball tangent to wall seats with centre c = f - r (bore-relative):")
p("    size        dia     r      c=f-r   upper margin(1.89-f)  aperture slack behind ball")
for nm, d in (("POLLEN min", MIN_POL), ("POLLEN nom", BALL_POL), ("POLLEN max", MAX_POL),
              ("NECTAR nom", BALL_NEC), ("NECTAR max", MAX_NEC)):
    r = d/2; c = WALL_BR - r
    p(f"    {nm:<11} {d:5.2f}  {r:5.3f}  {c:+7.3f}      {BACKSTOP_FACE-WALL_BR:6.2f}"
      f"            {(AP_S1-AP_S0)-d:6.2f}")
check(abs((BACKSTOP_FACE-WALL_BR)-0.07) < 1e-9, "upper margin constant 0.07 in for every size [C]")
check(all(-2.0 <= WALL_BR-d/2 <= AP_S1-APOFF for _, d in
          (("p",MIN_POL),("p",BALL_POL),("p",MAX_POL),("n",BALL_NEC),("n",MAX_NEC))),
      "every seated centre inside the aperture s-range [C]")
p(f"  one-at-a-time is geometric: aperture {AP_S1-AP_S0:.2f} in long; two min POLLEN = "
  f"{2*MIN_POL:.2f} in > aperture [C]")
p(f"  lateral clearance in aperture: ({AP_W}-{MAX_NEC})/2 = {(AP_W-MAX_NEC)/2:.3f} in per side "
  f"[C]; print play ~0.02 [A] leaves ~{(AP_W-MAX_NEC)/2-0.02:.3f} - FLAG tight, bench item")
p(f"  wall height {WALL_H} vs max ball radius {MAX_NEC/2:.3f}: wall crown stands "
  f"{WALL_H-MAX_NEC/2:.2f} in above a seated ball [C] - not climbable by rolling")
p(f"  panels: 2 leaves {AP_S1-AP_S0:.2f} x {PANEL_T} slide +/-y into side pockets; closed seam "
  f"gap {SEAM_GAP} [A]; panel bottoms flush with floor underside [C] - closed panels make the "
  f"floor continuous, so a carried ball rides on the panels; open => it falls")
p(f"  head width = {AP_W} + 2x{PANEL_T} + 0.6 walls = {AP_W+2*PANEL_T+0.6:.1f} in [C] "
  f"<= chassis {CH_W+2*OVER_WHEEL} [A] and <= bed {BED_IN:.2f} [S]")

# Carry chain, worst case: two max NECTARs, inner one tangent to the wall (head-local s).
rN = MAX_NEC/2
cN1 = WALL_X - rN                     # inner NECTAR centre (seated against the wall)
cN2 = cN1 - 2*rN                      # outer NECTAR centre behind it
chain_ok = ((AP_S0 <= cN1 - rN) and (cN1 + rN <= WALL_X)          # N1 fully over the aperture
            and (cN2 - rN < AP_S0)                                 # N2 rear edge on solid floor
            and (cN2 - rN >= HEAD_X0) and (BLADE_POCKET < cN2 - rN))
p("")
p(f"  carry chain worst case (2x MAX NECTAR {MAX_NEC}): N1 centre {cN1:+.2f} "
  f"(spans {cN1-rN:+.2f}..{cN1+rN:+.2f}); N2 centre {cN2:+.2f} "
  f"(spans {cN2-rN:+.2f}..{cN2+rN:+.2f}); blade face at rest {BLADE_POCKET}")
check(chain_ok, "chain [wall][N1][N2][blade-at-rest] fits: N1 fully over the aperture, N2 "
      "supported by solid floor with its nose over the aperture edge [C]")
p(f"  N2 front edge overhangs the aperture rear edge by {max(0.0,(cN2+rN)-AP_S0):.2f} in while "
  f"carried [C] - the rest of N2 rides on solid floor/panels, so opening the trap drops N1 "
  f"only; FLAG cantilever creep, bench item")
air  = (cN2 - rN) - BLADE_POCKET                  # blade slack before it touches N2
push = THROAT_S - cN2                             # move N2 centre onto the aperture/bore centre
travel = air + push
p(f"  blade working stroke: air {air:.2f} in + push {push:.2f} in (N2 centre {cN2:+.2f} -> "
  f"{THROAT_S:+.2f}) = {travel:.2f} in of blade travel vs envelope {BLADE_STROKE_ENVELOPE} "
  f"[C/A]; after the push N2 spans {THROAT_S-rN:+.2f}..{THROAT_S+rN:+.2f}, fully over the "
  f"aperture [C]")
check(travel <= BLADE_STROKE_ENVELOPE, "blade stroke fits its printed rail envelope [C]")
check(THROAT_S - rN >= AP_S0 and THROAT_S + rN <= WALL_X,
      "pushed N2 lies fully over the aperture before it drops [C]")

# ================================================================= SECTION 3
p(""); p("="*78); p("SECTION 3 — scooped NECTAR seating and the N-on-N stack"); p("="*78)
def nect_centre(mt):
    r = BALL_NEC/2
    drop = math.sqrt(max(0.0, r*r - (LOWER_HOLE/2)**2)) if LOWER_HOLE/2 < r else 0.0
    return mt + r - drop
for mt, tag in ((MID_TOP_NOM, "nominal"), (MID_TOP_FIG, "figure-read")):
    cz = nect_centre(mt)
    lo, hi = cz - BALL_NEC/2, cz + BALL_NEC/2
    in_vol = hi > mt and hi < RING_FACE
    p(f"  NECTAR at {tag} middle top {mt}: centre z {cz:.2f}, spans {lo:.2f}..{hi:.2f}; "
      f"above middle plane {hi>mt}, below top ring {hi<RING_FACE} => in volume: {in_vol} [C]")
    check(in_vol, f"NECTAR seated at {tag} top lies partly in scoring volume [C]")
for mt in (MID_TOP_NOM, MID_TOP_FIG):
    zN = nect_centre(mt)
    z2 = zN + BALL_NEC                      # N2 resting on same-dia N1
    p(f"    stack N2 on N1: centre z {z2:.2f}, spans {z2-BALL_NEC/2:.2f}..{z2+BALL_NEC/2:.2f}; "
      f"below top ring {RING_FACE}: {z2+BALL_NEC/2 < RING_FACE} => in volume: "
      f"{z2+BALL_NEC/2 < RING_FACE and z2-BALL_NEC/2 > mt} [C]")
    check(z2 + BALL_NEC/2 < RING_FACE, f"stacked N2 stays below the top ring at middle z {mt} [C]")
p("  NOTE: Fig 10-5 (manual p.87) draws POLLEN stacked on a middle-ring NECTAR as scoring; an "
  "N-on-N stack is NOT depicted - it relies on the gaps #3 assumption that the middle-ring hole")
p("  blocks a low NECTAR so the upper one rests on the lower one. FLAG: bench item #3.")
p("  Fig 10-5 (manual p.87): balls below the middle ring are marked not-in; a NECTAR in the")
p("  middle ring with POLLEN stacked above scores [S Figure 10-5, score-35/39/40/41] => the")
p("  only release order that matches the figure is first element in, second element after.")

# ================================================================= SECTION 4
p(""); p("="*78); p("SECTION 4 — arm poses: STOW / SCOOP / PLACE"); p("="*78)
# 4a STOW cube ---------------------------------------------------------------
pts = head_pts(STOW_WRIST, STOW_TH)
st = ik(STOW_WRIST[0], STOW_WRIST[1], +1)
check(st is not None and st["bend"] >= 30 and st["elbow"][1] > 1.0,
      f"STOW IK ok: bend {st['bend']:.1f} >= 30, elbow z {st['elbow'][1]:.2f} [C]")
hx0 = min(pts[k][0] for k in pts) - JOINT_BLOB
hx1 = max(pts[k][0] for k in pts) + JOINT_BLOB
hz1 = max(max(pts[k][1] for k in pts), st["elbow"][1]) + JOINT_BLOB*0.5
STOW_W = CH_W + 2*OVER_WHEEL
st_front = max(CH_FRONT, hx1, st["elbow"][0]+JOINT_BLOB, AXLE_FRONT+WHEEL_D_MM/50.8)
st_rear  = min(CH_REAR, hx0)
STOW_L = st_front - st_rear
STOW_H = hz1
p(f"  STOW: head x [{pts['corner(0)'][0]:.2f},{pts['corner(3)'][0]:.2f}], elbow z "
  f"{st['elbow'][1]:.2f}; box {STOW_W:.1f} w x {STOW_L:.1f} l x {STOW_H:.1f} h [C/A]")
check(STOW_W <= CUBE[0] and STOW_L <= CUBE[1] and STOW_H <= CUBE[2],
      f"STOW fits the {CUBE} start cube [C]")
p("  deck rack pockets and folded mouth wedge stay inside the chassis outline [A].")

# 4b SCOOP pose --------------------------------------------------------------
sc = ik(SCOOP_WRIST[0], SCOOP_WRIST[1], -1)
check(sc is not None and sc["elbow"][1] > 1.0 and sc["bend"] >= 30.0,
      f"SCOOP IK ok: R={sc['R']:.2f} <= {L1+L2}, elbow z {sc['elbow'][1]:.2f} > 1, "
      f"bend {sc['bend']:.1f} >= 30 [C]")
sp = head_pts(SCOOP_WRIST, SCOOP_TH)
head_rear_x  = min(sp[k][0] for k in sp)
head_front_x = max(sp[k][0] for k in sp)
floor_wz     = sp["floor_rear"][1]
p(f"  SCOOP: wrist robot-frame {SCOOP_WRIST}; head spans x [{head_rear_x:.2f},"
  f"{head_front_x:.2f}], floor plane z {floor_wz:.2f} [C]")
check(head_front_x <= CH_REAR - 0.05 + 1e-9,
      f"head clears chassis rear face ({CH_REAR}) by {CH_REAR-head_front_x:.2f} in [C]")
check(floor_wz >= 0.05, f"scoop floor plane {floor_wz:.2f} in above tiles >= 0.05 [C]")
ramp_ang = math.degrees(math.atan2(floor_wz, WEDGE_RUN))
tip_x = head_rear_x - WEDGE_RUN
p(f"  mouth wedge run {WEDGE_RUN} rise {floor_wz:.2f} => ramp {ramp_ang:.1f} deg [C]; ball climbs "
  f"it at driver reverse speed (~5 in/s [A]); on a pause it rolls back down at "
  f"{G_IN*math.sin(math.radians(ramp_ang)):.0f} in/s^2 [C] - FLAG rehearsal item")
p(f"  wedge tip x {tip_x:.2f}; scoop overall length {CH_FRONT-tip_x:.1f} in <= {ENV_LONG} "
  f"(margin {ENV_LONG-(CH_FRONT-tip_x):.1f}) [C]")
check(CH_FRONT - tip_x <= ENV_LONG, "scoop pose inside post-start length envelope [C]")

# 4c PLACE ------------------------------------------------------------------
# Robot centre -> bore distance D: the chassis front face must stop field-side of the flower's
# SOLID column. Sourced far ring edge is RING_EDGE_FAR [S field-66]; ring radial width ~0.4 [A]
# gives a solid column of ~2.8. The pipe OD is not given (gaps #7 silent on it), so RIM_CASES[1]
# 3.5 is only a conservative sweep: sensitivity printed below, measurement at T405.
D = PLACE_D
wr_r = D - THROAT_S                # aperture centre (wrist + THROAT_S) sits over the bore centre
pl = ik(wr_r, PLACE_WRIST_Z, +1)
check(pl is not None and pl["bend"] >= 30 and pl["elbow"][1] > 1.0,
      f"PLACE IK ok at wr_x {wr_r:.2f}: R={pl['R']:.2f}, reach margin "
      f"{(L1+L2)-pl['R']:.2f}, bend {pl['bend']:.1f} >= 30, elbow z {pl['elbow'][1]:.2f} [C]")
check((L1+L2)-pl["R"] >= 1.0, "PLACE reach margin >= 1.0 in [C]")
column_R = RING_EDGE_FAR + 0.4                # [C from S+A] solid column radius, field side
chassis_front_from_bore = D - CH_FRONT
p(f"  PLACE: robot centre {D} in from bore; chassis front face {chassis_front_from_bore:.2f} in "
  f"field-side of the bore vs solid column ~{column_R:.1f} in [C from S field-66 + A] ")
check(chassis_front_from_bore >= column_R + 0.5,
      f"chassis stops {chassis_front_from_bore-column_R:.2f} in beyond the solid column "
      f"(>= 0.5 required) [C]")
D2 = CH_FRONT + RIM_CASES[1] + 0.5
pl2 = ik(D2 - THROAT_S, PLACE_WRIST_Z, +1)
p(f"  sensitivity: if the unmeasured pipe sweep {RIM_CASES[1]} [A] is the real solid limit, D "
  f"must grow to {D2:.1f} => wr_x {D2-THROAT_S:.2f}, R={pl2['R']:.2f}, reach margin "
  f"{(L1+L2)-pl2['R']:.2f}, bend {pl2['bend']:.1f} [C] - still feasible; measure pipe OD T405")
plate_under = PLACE_WRIST_Z + FLOOR_Z - 0.4
p(f"  release plane: floor top world z {floor_place:.2f}; head bottom-plate underside "
  f"{plate_under:.2f} clears the worst single-extreme ring face {RING_FACE+TOL1:.2f} by "
  f"{plate_under-(RING_FACE+TOL1):.2f} in, and the plate never crosses the backstop plane "
  f"(front edge {PLATE_BR} < {BACKSTOP_FACE}) [C]")
p(f"  park rule: stop so aperture centre is over bore centre; stand-off c nominal {C_NOM} [A] "
  f"is absorbed by the {((L1+L2)-pl['R']):.2f} in reach margin [C]")

# ================================================================= SECTION 5
p(""); p("="*78); p("SECTION 5 — drop kinematics"); p("="*78)
floor_top = PLACE_WRIST_Z + FLOOR_Z
for nm, d in (("NECTAR", BALL_NEC), ("POLLEN", BALL_POL)):
    r = d/2
    cz0 = floor_top + r
    for mt, tag in ((MID_TOP_NOM, "nom"), (MID_TOP_FIG, "fig")):
        drop = cz0 - (mt + r)
        p(f"  {nm} onto middle ring ({tag}): fall {drop:.2f} in, impact "
          f"{math.sqrt(2*G_IN*drop):.0f} in/s [C]")
zN1 = nect_centre(MID_TOP_NOM)
cz0_n = floor_top + BALL_NEC/2
drop_nn = cz0_n - (zN1 + BALL_NEC)
p(f"  N2 onto stacked N1 (N-on-N, our scheme): fall {drop_nn:.2f} in, impact "
  f"{math.sqrt(2*G_IN*drop_nn):.0f} in/s [C]")
drift = 0.5   # [A] horizontal exit-velocity bound for a vertical-from-rest release
t_fall = math.sqrt(2*(floor_top + BALL_NEC/2 - (MID_TOP_NOM + BALL_NEC))/G_IN)
p(f"  vertical-from-rest release: drift <= {drift} in/s [A] => <= {drift*t_fall:.2f} in lateral "
  f"over the {t_fall:.2f} s NECTAR fall [C]; bore slack {OPENING_D-MAX_NEC:.2f} in total [C]")

# ================================================================= SECTION 6
p(""); p("="*78); p("SECTION 6 — routing on the field (world inches)"); p("="*78)
LZ = (-72.0, -61.0, 24.5, 47.5)      # [S] field.md red LOADING ZONE, tape included
# Start: facing -Y; width CH_W along X so it touches the -X wall; long axis CH_L along Y.
start_c = (-66.0, 10.0)              # [A] start centre
foot = (start_c[0]-CH_W/2, start_c[0]+CH_W/2, start_c[1]-CH_L/2, start_c[1]+CH_L/2)
p(f"  start footprint X [{foot[0]:.1f},{foot[1]:.1f}] Y [{foot[2]:.1f},{foot[3]:.1f}]; centre "
  f"{start_c}, facing -Y, long axis along Y [A]")
check(foot[0] <= -72.0+1e-9, "touches perimeter wall at setup [S match-35]")
check(foot[0] >= -72.0 and foot[1] <= 0.0, "fully on own side (column A) [S match-34]")
check(foot[3] < LZ[2], f"clear of LZ tape: gap {LZ[2]-foot[3]:.1f} in at setup [S match-37]")
p("")
p("  t0 preload layout: A,B,C in the printed deck rack, D in the head lane with panels")
p("  closed = exactly 4 contacts on own side at setup [S score-11/field-78/match-39]. All 4")
p("  are CONTROL at t0 (cap [S match-51] - FLAG); nothing is on a tile, so no field ball is")
p("  controlled [S match-98]; no routing face is blocked by a preload.")
# ---- staging: drop D ahead of the chassis ------------------------------------
cy = start_c[1]
DROP_WRIST_X = 6.5                   # [A] head extended forward for the drop pose
DROP_LIFT_Z  = 7.0                   # [A] lift height so the head clears the dropped ball
drop_pose = ik(DROP_WRIST_X, STOW_WRIST[1], +1)
lift_pose  = ik(DROP_WRIST_X, DROP_LIFT_Z, +1)
check(drop_pose is not None and lift_pose is not None
      and drop_pose["bend"] >= 30 and drop_pose["elbow"][1] > 1.0,
      f"drop-pose IK ok: R={drop_pose['R']:.2f}, bend {drop_pose['bend']:.1f} [C]")
ap_lo_w = cy - (DROP_WRIST_X + AP_S1)     # world Y band of the aperture at the drop pose
ap_hi_w = cy - (DROP_WRIST_X + AP_S0)
front_y = cy - CH_FRONT                   # world Y of the chassis front face
D_x, D_y = start_c[0], (ap_lo_w+ap_hi_w)/2
fall_D = STOW_WRIST[1] + FLOOR_Z          # head floor plane height above tiles [C]
chassis_gap = front_y - (D_y + BALL_POL/2)
p(f"  staging drop: extend head to wrist x {DROP_WRIST_X} (D rides on closed panels), open =>")
p(f"  D falls from floor plane z {fall_D:.2f}: fall {fall_D:.2f} in, impact ~"
  f"{math.sqrt(2*G_IN*fall_D):.0f} in/s [C]; lands at world Y [{ap_lo_w:.2f},{ap_hi_w:.2f}],"
  f" centre ({D_x:.1f},{D_y:.2f}); chassis front face Y {front_y:.1f} => ball clears it by "
  f"{chassis_gap:.2f} in, fully field-side of the robot [C]")
check(chassis_gap >= 0.3, "D lands fully ahead of the chassis front face with >= 0.3 in margin [C]")
lift_clear = (DROP_LIFT_Z + FLOOR_Z - 0.25) - BALL_POL   # plate underside vs ball top [A/C]
p(f"  lift before retract: wrist z {DROP_LIFT_Z} puts the floor-plate underside "
  f"{DROP_LIFT_Z+FLOOR_Z-0.25:.2f} above the ball top {BALL_POL:.2f} by {lift_clear:.2f} in [C/A]; "
  f"retract to STOW only after lifting, else the plate edge sweeps through D [A]")
check(lift_clear >= 0.2, "lifted head clears the dropped ball by >= 0.2 in before retracting [C]")
p("  D rests on tiles => NOT controlled [S match-98]; own side, column A, clear of LZ. The")
p("  robot then waits at the start pose until the chime - no departure around D is needed")
p("  before capture, because capture happens by REVERSING away from it (next paragraph).")
p("  Dropping onto a tile scores nothing [S score-37]; rules are silent on robot motion")
p("  during staging beyond the setup limits - minor FLAG, ask coach.")
# ---- chime: staging NECTARs and reverse capture ------------------------------
N1 = (-66.0, 29.0); N2 = (-66.0, 37.0)   # [A] human-placed staging spots, inside LZ
check(all(LZ[0] <= n[0]-MAX_NEC/2 and n[0]+MAX_NEC/2 <= LZ[1]
          and LZ[2] <= n[1]-MAX_NEC/2 and n[1]+MAX_NEC/2 <= LZ[3] for n in (N1, N2)),
      "both NECTAR spots lie fully inside the LZ [S match-90: human places before robot contact]")
band_lo = cy - head_front_x; band_hi = cy - head_rear_x    # scoop deploy sweep, world Y [C]
tip_w = cy - tip_x                                          # wedge tip reach, world Y [C]
near1 = N1[1] - BALL_NEC/2
p(f"  chime: human has placed N1 ({N1[0]:.0f},{N1[1]:.0f}) and N2 ({N2[0]:.0f},{N2[1]:.0f}) on the")
p(f"  LZ tile before any robot contact [S match-90]. Scoop deploy sweeps world Y "
  f"[{band_lo:.1f},{band_hi:.1f}], wedge tip Y {tip_w:.1f}; N1 near edge +{near1:.1f} => clear "
  f"at deploy by {near1-tip_w:.2f} in [C]")
check(near1 > tip_w, "head deploy does not touch the placed NECTARs [C]")
seat1 = (N1[1]) - tip_w + 2.5          # [A] ramp climb + roll-to-wall allowance
tip_after1 = tip_w + seat1
seat2 = (N2[1] - BALL_NEC/2) - tip_after1 + 2.5
p(f"  reverse capture: leg1 ~{seat1:.1f} in (N1 climbs the ramp, seats against the stop wall),"
  f" leg2 ~{seat2:.1f} in (N2 climbs, seats behind N1) [A approx]; total ~{seat1+seat2:.1f} in")
p(f"  ~ {(seat1+seat2)/5:.1f} s at reverse 5 in/s [A] - unpriced maneuver (no scoop parameter")
p("  in action_values.json [S]); driver rehearses it. Capture ends near "
  f"({start_c[0]:.0f},{cy+seat1+seat2:.0f}).")
check(seat1 > 0 and seat2 > 0, "both capture legs are positive-length reverses [C]")
# ---- forward run to the flower: stay clear of D ------------------------------
park = (-69.0 + PLACE_D, -24.0)   # [A] PLACE_D field-side of the left FLOWER bore
cap_end = (start_c[0], cy + seat1 + seat2)
path = [cap_end, (-56.0, 6.0), park]
def aabb_gap(px, py):
    dx = max(abs(D_x-px)-CH_W/2, 0.0); dy = max(abs(D_y-py)-CH_L/2, 0.0)
    return math.hypot(dx, dy) - BALL_POL/2
min_gap, min_at = 1e9, None
for a_, b_ in zip(path, path[1:]):
    n = max(2, int(math.hypot(b_[0]-a_[0], b_[1]-a_[1])/0.25))
    for i in range(n+1):
        t = i/n; g = aabb_gap(a_[0]+t*(b_[0]-a_[0]), a_[1]+t*(b_[1]-a_[1]))
        if g < min_gap: min_gap, min_at = g, (round(a_[0]+t*(b_[0]-a_[0]),1),
                                              round(a_[1]+t*(b_[1]-a_[1]),1))
R_SWEEP = math.hypot(CH_W/2, CH_L/2)   # [C] corner-sweep radius about the centre
disc_margin = min(math.hypot(px-D_x, py-D_y) - R_SWEEP - BALL_POL/2 for px, py in path)
p(f"  forward run {cap_end} -> (-56,6) -> park {park}: min chassis-to-D AABB clearance "
  f"{min_gap:.2f} in at {min_at} [C]; conservative worst-yaw corner-sweep margin "
  f"{disc_margin:+.2f} in (sweep radius {R_SWEEP:.2f}) [C]")
check(min_gap >= 0.3, "forward run never touches abandoned D (>= 0.3 in AABB margin) [C]; "
      "touching it would be herding => control again [S match-98]")
p("  corner-sweep figure assumes arbitrary yaw at the waypoint; actual heading stays near -Y,")
p("  so the AABB number is the operative one. Departure route = REHEARSAL item (tape it, roll")
p("  it out with D in place before match day). FLAG.")
flower = (-69.0, -24.0)   # [S] field.md left FLOWER, red's own half
leg = math.hypot(flower[0]-start_c[0], flower[1]-cy)
p(f"  drive leg start area -> left FLOWER bore {leg:.1f} in [C]; priced as 1x drive_s + place_s")
p("  AUTO/end-of-AUTO plan: drop D at the start pose during staging, then hold; the assessment")
p("  is LEAVE [S score-48/46/27]. No points are claimed here.")
p("")
p("  timing budget for the last 60 s (chime = 1:00 remaining [S match-02]):")
for nm, drv, plc in (("low", 10, 20), ("mid", 7, 12), ("high", 5, 6)):
    tot = drv + plc + 8   # +8 s [A] unpriced: reverse double-capture + drop + arc allowance
    p(f"    {nm}: drive {drv} + place {plc} + maneuvers 8 = {tot} s <= 60 "
      f"(margin {60-tot}) [S values + A maneuver]")
    check(tot <= 60, f"{nm} case fits the 60 s flower window [C]")

# ================================================================= SECTION 7
p(""); p("="*78); p("SECTION 7 — control timeline, moments, stability"); p("="*78)
p("  PRIMARY plan (flat 4): double capture; driver offloads one rack preload during staging.")
tl = [("t0 setup: A,B,C in rack + D in lane = 4 contacts [match-39]", 4),
      ("staging: D drops ahead, rests on tiles => uncontrolled [match-98]", 3),
      ("staging: driver lifts preload A from the rack onto a tile beside robot", 2),
      ("chime; human places N1, N2 in LZ [match-90]", 2),
      ("reverse capture: N1 seats against the stop wall", 3),
      ("reverse capture: N2 seats behind N1", 4),
      ("at FLOWER: panels open => N1 falls into bore", 3),
      ("blade pushes N2 over bore; N2 on head until release => still 3", 3),
      ("end: B,C still in rack; N1+N2 scored in the owned FLOWER", 2)]
for nm, n in tl:
    p(f"    {nm}: controlled = {n} <= {CTRL_MAX}")
    check(n <= CTRL_MAX, f"control cap at '{nm}' [C]")
p("  FLAG legality: 'driver lifts preload A onto a tile' - no fact covers post-start handling")
p("  of preloads; match-90 is the NECTAR analogue (human places, robot may not); ask coach.")
p("  FALLBACK plan (zero new flags): skip the offload and the second capture - t0 control 4;")
p("  drop D => 3; capture N1 => 4 (cap, FLAG); drop N1 into the bore => 3. Flat 2 pts, plus")
p("  +5 in the alt bottom-bonus model if we own the FLOWER.")
p("  NOTE both plans peak at exactly the cap: any stray ball contacted becomes a 5th control")
p("  [S match-51/98] - driver keeps clear of strays. FLAG.")

head_cog_s = (HEAD_X0 + HEAD_X1)/2
lev_head = wr_r + head_cog_s
c_cargo = ((WALL_BR - MAX_NEC/2) + (WALL_BR - 3*MAX_NEC/2))/2   # bore-relative mean centre
lev_cargo = D + c_cargo          # pair sits ~1.9 in robot-side of the bore => shorter lever
M_per_kg = 9.81*0.0254             # N.m per kg per inch [C]
p(f"  shoulder levers at PLACE: head shell {lev_head:.2f} in; cargo pair CoM {lev_cargo:.2f} in")
p(f"  (max-NECTAR centres bore-relative {(WALL_BR-MAX_NEC/2):+.2f} and "
  f"{(WALL_BR-3*MAX_NEC/2):+.2f}, mean {c_cargo:+.2f}) [C]")
for mc in CARGO_CASES:
    M = (HEAD_MASS*lev_head + mc*lev_cargo + (ELBOW_CLUSTER*0.5+FOREARM_MASS*0.8)*4.0) * M_per_kg
    p(f"    cargo {mc:.1f} kg [A]: static shoulder moment {M:.2f} N.m [C] vs Core HEX stall "
      f"{CORE_HEX_STALL} N.m [S]; spring/geometry must carry {max(0.0, M-CORE_HEX_STALL):.2f} "
      f"N.m - gas-spring sizing unproven [A], or 2:1 reduction (a second 30T/60T pair is an")
    p("    extra purchase, price TBD) - FLAG bench item #1; OpMode hold is legal [S robot-18]")

p("")
p("  elbow + wrist static demand [C] (masses distal to each axis, horizontal levers):")
GEAR_EFF = 0.9                  # [A] printed gear-pair efficiency
for nm_, sol, wx, mc, cx_ in (("PLACE worst cargo", pl, wr_r, CARGO_CASES[-1], lev_cargo),
                              ("SCOOP empty", sc, SCOOP_WRIST[0], 0.0, 0.0)):
    ex = sol["elbow"][0]
    items = [("forearm", FOREARM_MASS, 0.5*(ex+wx)), ("head shell", HEAD_MASS, wx+head_cog_s)]
    if mc > 0.0:
        items.append(("cargo pair", mc, cx_))
    M_el = sum(mm*abs(x-ex) for _, mm, x in items) * M_per_kg
    M_wr = (HEAD_MASS*abs(head_cog_s) + (mc*abs(cx_-wx) if mc > 0.0 else 0.0)) * M_per_kg
    p(f"    {nm_}: elbow axis robot-x {ex:+.2f}; raw elbow moment {M_el:.2f} N.m -> "
      f"{M_el/(2*GEAR_EFF):.2f} N.m motor demand after 2:1 at {GEAR_EFF} eff [A] vs stall "
      f"{CORE_HEX_STALL} N.m [S]")
    p(f"      wrist static {M_wr:.2f} N.m (head CoM {head_cog_s:+.2f} in from the pitch axis;"
      + (" cargo pair ~over the axis" if mc > 0.0 else " no cargo") + ")")
    p("      - dynamic loads dominate at the wrist; servo spec unknown, no claim made.")
    check(M_el/(2*GEAR_EFF) <= CORE_HEX_STALL,
          f"elbow motor demand <= Core HEX stall at {nm_} [C]")

def com_x(elbow_x, wrist_x, cargo=0.0, cargo_x=0.0):
    m = [("chassis", CHASSIS_MASS, 0.0),
         ("upper arm", UARM_MASS, 0.5*PIVOT[0]+0.5*elbow_x),
         ("elbow cluster", ELBOW_CLUSTER, elbow_x),
         ("forearm", FOREARM_MASS, 0.5*(elbow_x+wrist_x)),
         ("head shell", HEAD_MASS, wrist_x+head_cog_s)]
    if cargo > 0.0:
        m.append(("cargo pair", cargo, cargo_x))
    tm = sum(mm for _, mm, _ in m)
    return sum(mm*x for _, mm, x in m)/tm, tm

p(f"  supports: axles at robot-x [{AXLE_REAR}, +{AXLE_FRONT}] [A]; front axle moved from v1's")
p("  +4.0 because the PLACE CoM lands ~+4.5 - the old axle line put the CoM AHEAD of it.")
for nm_, sol, wx, mc, cx_ in (("STOW (no cargo)", st, STOW_WRIST[0], 0.0, 0.0),
                              ("SCOOP (no cargo)", sc, SCOOP_WRIST[0], 0.0, 0.0),
                              ("PLACE (worst cargo)", pl, wr_r, CARGO_CASES[-1], lev_cargo)):
    com, tm = com_x(sol["elbow"][0], wx, mc, cx_)
    fwd, back = AXLE_FRONT - com, com - AXLE_REAR
    p(f"    {nm_}: total {tm:.2f} kg [A masses], CoM robot-x {com:+.2f}; front margin "
      f"{fwd:+.2f}, rear margin {back:+.2f} [C]")
    check(min(fwd, back) >= 0.5, f"static stability margin >= 0.5 in at {nm_} [C]")
p("  front wheel (r 1.77 [S]) on axle +6.0 overhangs the chassis face by ~1.3 in [A]; inside")
p("  the declared envelope (scoop length governs). Bench: rock the loaded robot at PLACE.")

# ================================================================= SECTION 8
p(""); p("="*78); p("SECTION 8 — prints, drive sanity, unproven list"); p("="*78)
prints = [("head floor plate", HEAD_X1-HEAD_X0, HEAD_W), ("sliding panel (x2)", AP_S1-AP_S0, PANEL_T),
          ("blade", 1.2, HEAD_W-1.0), ("blade pusher rail", BLADE_STROKE_ENVELOPE, 1.2),
          ("mouth wedge", WEDGE_RUN+0.4, HEAD_W-0.6),
          ("deck rack pocket ring", 3.2, 3.2), ("arm link half", 6.0, 2.0)]
for nm, a, b in prints:
    ok = a <= BED_IN and b <= BED_IN
    p(f"    {nm:<24} {a:.2f} x {b:.2f} in vs bed {BED_IN:.2f}: {'ok' if ok else 'TOO BIG'}")
    check(ok, f"{nm} fits print bed [C]")
p("")
rim = 125.0*2*math.pi*(WHEEL_D_MM/25.4)/2/60
p(f"  drive sanity (no claims): Core HEX 125 rpm no-load [S] on 90 mm wheels [S] => rim "
  f"{rim:.1f} in/s no-load [C]; 2:1 step-up with the in-BOM 30T/60T pair [S] would double it if")
p("  steps ever need help. Driver speed is set by hand; nothing here is a claimed speed.")
p("")
p("  UNPROVEN, worst first (cheap tests):")
p("   1. shoulder hold at PLACE: worst static moment ~5.8 N.m [C] vs Core HEX stall 3.2 N.m")
p("      [S]; gas-spring sizing is an guess [A] - hang weights at PLACE on the bench, watch")
p("      for drift; if it sags, add 2:1 reduction (second 30T/60T pair, extra purchase).")
p("   2. N-on-N stack at ~116-127 in/s impact [C] is NOT depicted in Fig 10-5 - printed-ring")
p("      drop rig, ten drops of two NECTARs; also tests the gaps #3 middle-hole assumption.")
p("   3. reverse capture of TWO balls at ~5 in/s on a ~19-deg wedge (friction, bounce,")
p("      rollback on pause, second ball shoving the first) - bench: push the robot over two")
p("      taped balls ten times.")
p("   4. park accuracy onto the bore: corridor slack is 0.07 in at the backstop face [C] and")
p("      3.82-MAX_NEC behind the ball - drop rig with printed ring + deliberate aim error.")
p("   5. departure/forward-run clearance to abandoned D (AABB margins ~0.5-1.6 in [C]) -")
p("      tape the route, roll it out with D in place; any touch re-herds the ball => control")
p("      [S match-98]. Corner sweep under yaw is not sampled here.")
p("   6. AUTO drop: D lands ~0.5 in clear of the chassis front at ~37 in/s [C] - bounce could")
p("      put it under the robot (control ambiguity [match-98]); test with a taped landing")
p("      band, adjust DROP_WRIST_X if needed.")
p("   7. panel-seam leakage / creep of carried N2 over its ~0.1 in aperture-edge overhang [C]")
p("      - bench; and CAD must verify head-vs-deck clearance in STOW/drop poses (wall crown")
p("      z 3.8 [C]) against the real deck underside.")
p("")
p("="*78)
p(f"SUMMARY: {len(FAILS)} FAIL(s)" + (": " + "; ".join(FAILS) if FAILS else ""))
st_l = math.ceil(max(CH_L, STOW_L)*10)/10
st_h = math.ceil(STOW_H*10)/10
wheel_front = max(CH_FRONT, AXLE_FRONT + WHEEL_D_MM/50.8)   # [C] wheel/axle overhang ahead
mx_l = math.ceil(max(CH_FRONT - tip_x, wr_r + HEAD_X1 + wheel_front)*10)/10
mx_h = math.ceil((PLACE_WRIST_Z + FLOOR_Z + WALL_H + 0.2)*10)/10
p("Declared envelopes for concept.json (rounded UP to 0.1 from these bboxes):")
p(f"  start_in = [{STOW_W:.1f}, {st_l:.1f}, {st_h:.1f}]")
p(f"  max_in   = [{CH_W+2*OVER_WHEEL:.1f}, {mx_l:.1f}, {mx_h:.1f}]")
Path(ROOT/"teams/rookie-qwen4-haiku/biobuzz/designs/flower-claim/analysis/geometry_output.txt").write_text(
    "\n".join(OUT)+"\n")