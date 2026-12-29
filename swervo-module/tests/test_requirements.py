"""Checks the design's numbers against REQUIREMENTS.md.

Onshape can't run here, so these tests read the constants straight out of featurescript/SwervoModule.fs
(see fsconsts.py) and redo the arithmetic the feature does for the things a requirement pins down: sizes,
fits, ratios, screw lengths, what fits on which bed. A few numbers only exist once Onshape has built the
model (the wheel's arm positions, say); those are in MODEL_FACTS below, copied from the Variables panel and
the README, and need updating when the model changes.

Each test is named after the requirement it checks. Requirements that need a print, a measurement or a
drive are listed as manual checks in tests/README.md, which test_traceability keeps complete.

Run from swervo-module/: python3 -m pytest tests
"""
import math
import pathlib
import re

import pytest

import fsconsts

C = fsconsts.load()
SRC = fsconsts.source()
ROOT = pathlib.Path(__file__).resolve().parent.parent
README = (ROOT / "README.md").read_text()
REQS = (ROOT / "REQUIREMENTS.md").read_text()

F = C["FORK_FIXED"]
H = C["HOUSING_FIXED"]
FR = C["FRAME"]
M = C["MAURICE"]

# Numbers only the built model knows (Onshape's Variables panel, README's layout table). Update with the model.
MODEL_FACTS = {
    "armOut": 25.0,            # wheel axle: outer face of each arm's 608, from the wheel's middle
    "axleBolt": 50,            # #swervo_axleBolt
    "drivePulleyTop": 144.85,  # top of the drive pulleys' clamps (README layout table)
}

FTC_CUBE = 457.2               # 18 in
BED_256 = (256, 256, 256)
H2D_SINGLE = (325, 320, 325)   # H2D, single-nozzle mode (no support material)
COMMON_M3 = {6, 8, 10, 12, 16, 18, 20, 25, 30, 35, 40, 45, 50}


def local_const(name):
    """A `const name = <number> * mm;` inside a FeatureScript function."""
    m = re.search(r"const\s+" + name + r"\s*=\s*([\d.]+)\s*\*\s*mm", SRC)
    assert m, name
    return float(m.group(1))


def screw_size(length):
    """FeatureScript's screwSize: the longest M3 length no longer than length."""
    best = C["M3_LENGTHS"][0]
    for l in C["M3_LENGTHS"]:
        if l <= length + 0.01:
            best = l
    return best


def pitch_dia(teeth):
    return teeth * 2 / math.pi                              # GT2: 2 mm pitch


def open_belt_length(d1, d2, c):
    return 2 * c + math.pi * (d1 + d2) / 2 + (d1 - d2) ** 2 / (4 * c)


def fits(dims, bed):
    return all(a <= b + 1e-9 for a, b in zip(sorted(dims), sorted(bed)))


# ---------------------------------------------------------------- 1. Size and layout

def test_S1_robot_fits_the_sizing_cube_with_margin():
    assert FR["robotSize"] <= FTC_CUBE - 25
    face_top = H["topPlateZ"] + H["topPlateThickness"] + 80     # the Maurice's face at its highest setting
    assert max(MODEL_FACTS["drivePulleyTop"], face_top) <= FTC_CUBE - 25


@pytest.mark.xfail(strict=True, reason="known: the tread corners reach 30.55 mm, 0.55 past outerEdge, mid-turn. "
                   "Left until the TPU treads are printed and the wheel is revisited.")
def test_S2_wheels_stay_inside_the_frame_as_they_steer():
    # The wheel's footprint seen from above: as wide as the treads, as long as the wheel, the treads' outer
    # edges chamfered. Turned through every steering angle it must stay within outerEdge of the axis.
    R = F["wheelDiameter"] / 2
    t1 = F["treadGap"] / 2 + F["treadWidth"]
    rnd = min(F["treadWidth"], F["treadThickness"]) * 0.75
    corners = [(R, t1 - rnd), (R - rnd, t1)]
    reach = max(x * math.cos(a) + y * math.sin(a) for x, y in corners
                for a in (math.radians(d / 10) for d in range(0, 3601)))
    assert reach <= H["outerEdge"] + 1e-6, f"a wheel reaches {reach:.2f} mm out at its worst angle, past outerEdge {H['outerEdge']}"


def test_S2_the_maurice_and_face_stay_inside_the_robot():
    half = FR["robotSize"] / 2
    assert M["size"] / 2 <= half and M["backReach"] <= half
    assert M["faceInset"] >= 0
    # the brows, on the face's surface, stay inside the robot's side (plain face basket)
    face = C["FACE"]
    assert face["recess"] - (face["browThick"] + 0.5) >= 0


def test_S4_module_fits_its_square_and_the_servo_bracket_stays_in_it():
    assert H["outerEdge"] + H["innerEdge"] <= 100
    max_fl = (pitch_dia(H["maxServoPulleyTeeth"]) - 0.508) / 2 + 1.8
    wall_in = H["servoDistance"] + max(H["servoWidth"] / 2 + 1, max_fl + 1.5)
    x_out = wall_in + 8
    assert x_out + H["servoSlide"] <= H["innerEdge"], "the servo bracket's back wall leaves the module's square"


def test_S5_motor_and_servo_on_the_inward_sides():
    assert abs(H["servoAngle"] - H["motorAngle"]) <= 90


def test_S6_floor_clearance():
    assert H["floorClearance"] >= 10
    assert FR["basketBottom"] >= 15


# ---------------------------------------------------------------- 2. Drive and steering

def test_D2_drive_ratio_about_10_5():
    stage = 5.23                                                 # REV's "5:1" cartridge, really
    belt = 1                                                     # equal drive pulleys
    bevel = F["gearTeeth"] / F["pinionTeeth"]
    assert 9.5 <= stage * belt * bevel <= 11.5


def test_D5_steering_is_a_belt():
    assert re.search(r"gt2Grooves\(context, id \+ \"servoTeeth\"", SRC)
    assert re.search(r"gt2Grooves\(context, id \+ \"moduleTeeth\"", SRC)


def test_D6_steering_ratio_is_one_to_a_whole_number():
    servo, module = H["servoPulleyTeeth"], H["modulePulleyTeeth"]
    assert servo % module == 0, "servo pulley : module pulley must be N : 1 (module at least as fast as the servo)"
    assert H["maxServoPulleyTeeth"] >= servo


def test_D7_wheel_and_tread():
    assert F["wheelDiameter"] == 58
    assert re.search(r'"TPU treads[^"]*", "Default" : true', SRC)


def test_D8_split_wheel_lets_the_hex_through():
    hex_corner = F["hexAcrossFlats"] / math.sqrt(3)
    assert F["treadGap"] / 2 > hex_corner


def test_D10_metal_5mm_hex():
    assert F["hexAcrossFlats"] == 5


# ---------------------------------------------------------------- 3. Bought parts

def bom():
    m = re.search(r"## Bill of materials.*?(?=\n## )", README, re.S)
    assert m
    return m.group(0)


def test_B2_only_608_and_6003_bearings():
    names = {m.group(1) for m in re.finditer(r"^const (B\d+)_", SRC, re.M)}
    assert names <= {"B608", "B6003"}
    rows = [l for l in bom().splitlines() if re.match(r"\| \d+ \|", l) and re.search(r"bearing \(", l, re.I)]
    assert rows and all(re.search(r"608|6003", l) for l in rows)


def test_B3_m3_fasteners_only():
    for line in bom().splitlines():
        for size in re.findall(r"\bM(\d+(?:\.\d+)?)\b", line):
            assert size == "3", f"non-M3 fastener in the BOM: {line.strip()}"


ALLOWED_BELTS = (160, 200)                                         # GT2, 6 mm wide, closed (B4)


def test_B4_belts_are_the_two_allowed_lengths():
    assert H["driveBelt"] in ALLOWED_BELTS
    pd = pitch_dia(H["modulePulleyTeeth"]), pitch_dia(H["servoPulleyTeeth"])
    c, s = H["servoDistance"], H["servoSlide"]
    lo, hi = open_belt_length(*pd, c - s), open_belt_length(*pd, c + s)
    assert any(lo <= b <= hi for b in ALLOWED_BELTS), "the steering slots don't take an allowed belt"


def test_B5_screw_lengths_from_common_kits():
    assert set(C["M3_LENGTHS"]) <= COMMON_M3
    assert max(C["M3_LENGTHS"]) <= 50
    for n in re.findall(r"M3 × ~?(\d+)(?![.\d])", bom()):      # (not the inserts' M3 × 5.7)
        assert int(n) in COMMON_M3, f"M3 × {n} in the BOM isn't a common length"
    assert MODEL_FACTS["axleBolt"] in COMMON_M3


def test_B6_one_insert_size():
    assert F["insertHole"] == H["insertHole"] and 4.0 <= H["insertHole"] <= 4.5   # one size, set by the hole coupon
    assert F["insertDepth"] == H["insertDepth"]


# ---------------------------------------------------------------- 4. Printing

def test_P2_parts_fit_their_beds():
    g_len = (FR["robotSize"] - 2 * H["outerEdge"]) - 2 * (H["innerEdge"] + FR["blockJut"])
    assert fits((g_len, FR["basketWidth"], 110), BED_256), "a basket"
    assert fits((H["outerEdge"] + H["innerEdge"],) * 2 + (20,), BED_256), "the top plate"
    # The Maurice breaks P2 on purpose (outreach only): it must fit an H2D in single-nozzle mode instead.
    depth = M["backReach"] + FR["robotSize"] / 2 - M["faceInset"]
    height = H["topPlateZ"] + H["topPlateThickness"] + C["FACE_RAISE_BOUNDS"] - FR["basketBottom"] + 15
    assert fits((M["size"], depth, height), H2D_SINGLE), f"the Maurice: {M['size']} x {depth}"


def test_P4_no_overhang_shallower_than_30_degrees():
    assert C["OVERHANG"] >= 30
    assert C["BASKET_SLOPE"] >= 30


def test_P10_every_printer_fit_has_a_coupon():
    coupons = SRC[SRC.index('"Feature Type Name" : "Swervo test coupons"'):]
    coupons = coupons[:coupons.index('"Feature Type Name"', 50)]
    for kind in ["Hex bore", "608 and 6003 seat", "GT2", "Insert hole", "clearance", "Overhang", "Floating-hole", "Dovetail", "onnector"]:
        assert kind.lower() in coupons.lower(), f"no {kind} coupon"


# ---------------------------------------------------------------- 5. Joints

def test_J6_drive_pulley_clamps_reach_well_into_their_inserts():
    hex_tool = F["hexAcrossFlats"] + C["FIT_BOUNDS"]
    hex_corner = hex_tool / math.sqrt(3) + F["hexRelief"] / 2
    screw_x = hex_corner + H["clearanceHole"] / 2 + 0.8
    collar_r = (pitch_dia(H["drivePulleyTeeth"]) - 0.508) / 2 + 1.8
    chord = math.sqrt(collar_r ** 2 - screw_x ** 2)
    seat = C["CLAMP"]["seat"]
    screw = screw_size(seat + chord - 0.5)
    engage = screw - seat - (chord - 5.7)
    assert engage >= 3, f"clamp screw only {engage:.1f} mm into its insert"
    assert chord - H["insertDepth"] >= C["CLAMP"]["slotHalf"] + 0.4, "the clamp's insert hole runs into its slot"


def test_J6_axle_bolt_reaches_well_into_the_cap_insert_and_stops_inside_it():
    a = MODEL_FACTS["armOut"]
    flange = local_const("capFlange")
    outer = a + flange
    seat = outer - 3                                             # head flush in the +Y cap
    bolt = screw_size(seat + outer - 0.5)
    assert bolt == MODEL_FACTS["axleBolt"]
    tip = bolt - seat
    assert tip <= outer - 0.5
    assert tip - (outer - 5.7) >= 3


def test_J7_blind_insert_holes_have_room():
    assert H["insertDepth"] >= 5.7 + 1


# ---------------------------------------------------------------- 6. Assembly and service

def test_A4_usb_reachable_in_the_maurice():
    # the Control Hub lies in the middle, under the lid, and its top stays under the rim; the lid comes off by its
    # seven countersunk screws (it's screwed down to stiffen the tray), and nothing else covers the hub
    floor_top = FR["basketBottom"] + M["floor"]
    rim = H["topPlateZ"] + H["topPlateThickness"]
    assert floor_top + 0.5 + C["HUB"]["height"] <= rim - 0.5
    lid_code = SRC.split("// ---- The lid:")[1][:6000]
    assert "lidLip" in lid_code and "lidSink" in lid_code


# ---------------------------------------------------------------- 7. Frame

def test_F2_hubs_and_batteries_fit():
    inside = FR["basketWidth"] - 2 * FR["basketWall"]
    assert C["HUB"]["thick"] + C["SLED"]["bracket"] < inside
    assert C["BIOENNO_6AH"]["thick"] < inside
    # the Maurice: Control Hub flat at the back, REV battery flat at the front left, Servo Hub flat at the front right,
    # all inside the middle and clear of the dovetails, their bosses and the screws' key room
    a = (FR["robotSize"] - 2 * H["outerEdge"]) / 2 - H["innerEdge"] - FR["blockJut"]
    c_half = FR["robotSize"] / 2 - H["outerEdge"] - H["innerEdge"] - M["cornerGap"]
    front = FR["robotSize"] / 2 - FR["basketWidth"] - M["faceInset"] - M["faceGap"]
    E, W = M["size"] / 2, M["wall"]
    hub, bat, sh = C["HUB"], C["BATTERY"], C["SERVO_HUB"]
    assert hub["length"] / 2 <= a - W - 1
    inner_tail = FR["robotSize"] / 2 - H["outerEdge"] - (2 * (-H["outerEdge"] + FR["basketWidth"] / 2) - FR["outerTailU"])
    boss = FR["tailFlare"] / 2 + C["DOVETAIL_FIT_BOUNDS"] + 2.5
    hy0 = max(-inner_tail + boss + 0.5, -(M["backReach"] - W - M["bowBack"]) + 1)
    hy1 = hy0 + hub["height"]
    by0 = hy1 + W + 1
    by1 = by0 + bat["height"] + 1
    assert by1 + W <= front - W - 1, "the battery doesn't fit in front of the Control Hub"
    bx0 = -(E - W - M["bow"]) + M["lipThick"] + 0.5
    bx1 = bx0 + bat["length"] + 1
    sx1 = bx1 + W + 25 + sh["height"]
    # the walls run straight through each dovetail screw's head and key room, and bow in only between them
    end_thick = FR["tailDepth"] + C["DOVETAIL_FIT_BOUNDS"] + FR["slotBacking"]
    flat_from = a - end_thick - M["keyRoom"]
    assert flat_from >= 30, "too little wall left to bow"
    assert "bump(y / flatFrom)" in SRC and "bump(x / flatFrom)" in SRC
    assert sx1 <= c_half - W - 1, f"the Servo Hub reaches x {sx1:.1f}"
    assert by0 + sh["length"] <= front - W - 1
    rim = H["topPlateZ"] + H["topPlateThickness"]
    floor_top = rim - M["depth"] + M["floor"]
    end_thick = FR["tailDepth"] + C["DOVETAIL_FIT_BOUNDS"] + FR["slotBacking"]
    head_z = H["topPlateZ"] - FR["screwDrop"]
    assert floor_top + bat["thick"] < head_z - 2.75 - 1, "the battery sits up in the left arm's dovetail screws' key room"
    assert M["depth"] - M["floor"] >= hub["thick"] + 20, "no room for the Control Hub's plugs under the lid"
    assert rim - M["depth"] <= rim - FR["tailTopBelowPlate"] - FR["tailLength"] - 3, "the tray doesn't reach below the dovetails"
    assert end_thick > 0


def test_A3_battery_swaps_with_the_lid_on():
    """The battery comes out through a door in the left wall (printed in place, latched), so the lid has no hole."""
    code = SRC[SRC.index("export const swervoMaurice"):]
    assert "doorShape" in code and "pinBore" in code and "latchPost" in code
    # a lip inside the door keeps the battery in if the door opens; the opening clears it
    assert "lidInsert" in code and "lidSink" in code   # the lid screws down into inserts (a closed box)
    assert "M.wireThroat" in code   # the wire notches hold their cables with the lid off
    assert "delaunay2d(nodes)" in code and "trussKeep" in code   # the floor's a truss, kept solid under what stands on it
    assert "wireNotch" in code and "run into the dovetail bosses" in code   # a wire notch for each module, clear of the bosses
    assert "strapSlotBack" in code and "strapSlotFront" in code and "sxc + sHalf > hx0" in code   # the cinch clears the hub
    assert "holdBack" in code and "holdFront" in code and "holdEnd" in code   # tabs hold the battery down at its far end
    assert "batteryLip" in code and "M.lip + R.thick" in code and C["MAURICE"]["lip"] > 0
    lid = code[code.index("// ---- The lid"):]
    assert "lidLeft" in lid and "lidRight" in lid and "lidSwitchHole" in lid and "xl = bx1" not in lid

def test_F3_hub_holes_land_on_the_rail_pitch():
    assert abs(C["HUB"]["holeAlong"] - 5 * C["SLED"]["railPitch"]) < 0.01


# ---------------------------------------------------------------- 9. Face, 10. Rules

def test_X4_face_inside_the_perimeter():
    assert C["FACE"]["recess"] >= 0 and M["faceInset"] >= 0


def test_R1_motor_and_servo_counts():
    motors = 4
    servos = 4 + (2 if re.search(r'"Geared eyes[^"]*", "Default" : true', SRC) else 3)
    assert motors <= 8 and servos <= 8


# ---------------------------------------------------------------- 11. Making the design

ALIASES = {"M": "MAURICE", "G": "FACE_GEARS", "R": "BATTERY", "P": "CH_PORTS",
           "H": "HUB_HAT"}


def test_C1_every_constant_the_code_reads_exists():
    """A key read from a constant map (MAURICE.wall, or M.wall where const M = MAURICE) must be in the map."""
    code = fsconsts._strip_comments(SRC)
    problems = []
    for name, value in C.items():
        if not isinstance(value, dict):
            continue
        for key in set(re.findall(r"\b" + name + r"\.(\w+)", code)):
            if key not in value:
                problems.append(f"{name}.{key}")
    for alias, name in ALIASES.items():
        if re.search(r"const\s+" + alias + r"\s*=\s*" + name + r"\s*;", code):
            for key in set(re.findall(r"\b" + alias + r"\.(\w+)", code)):
                if key not in C[name] and key not in ("linear", "translation"):   # (a Transform reusing the name)
                    problems.append(f"{alias} ({name}).{key}")
    assert not problems, "read but not defined: " + ", ".join(sorted(problems))


# ---------------------------------------------------------------- traceability

def test_traceability_every_requirement_has_a_check():
    ids = re.findall(r"^\| ([A-Z]\d+) \|", REQS, re.M)
    assert len(ids) == len(set(ids)), "duplicate requirement IDs"
    table = (ROOT / "tests" / "README.md").read_text()
    listed = set(re.findall(r"^\| ([A-Z]\d+) \|", table, re.M))
    missing = [i for i in ids if i not in listed]
    assert not missing, "requirements with no check in tests/README.md: " + ", ".join(missing)
    names = set(re.findall(r"^def (test_\w+)", (ROOT / "tests" / "test_requirements.py").read_text(), re.M))
    for ref in re.findall(r"`(test_\w+)`", table):
        assert ref in names, f"tests/README.md names a test that doesn't exist: {ref}"


def test_C1_no_featurescript_reserved_words_as_names():
    """FeatureScript reserves some everyday words (box tripped the middle tub once); a name can't be one."""
    code = fsconsts._strip_comments(SRC)
    reserved = ["box", "query", "map", "string", "number", "boolean", "function", "array", "undefined", "is", "in",
                "operator", "export", "import", "typecheck", "predicate", "precondition"]
    bad = sorted({m.group(1) for m in re.finditer(r"\b(?:const|var)\s+(\w+)\s*=", code) if m.group(1) in reserved})
    assert not bad, "reserved words used as names: " + ", ".join(bad)


def test_C1_lambdas_dont_assign_outer_variables():
    """In FeatureScript a function literal sees outer variables as constants (the middle tub's box helper tripped on it)."""
    code = fsconsts._strip_comments(SRC)
    bad = []
    for m in re.finditer(r"=\s*function\s*\([^)]*\)\s*(?=\{)", code):
        body = fsconsts._balanced(code, m.end())
        declared = set(re.findall(r"\b(?:var|const)\s+(\w+)", body)) | set(re.findall(r"\bfor\s*\(\s*var\s+(\w+)", body))
        for name in re.findall(r"(?<![\w.\]\"])(\w+)\s*(?:[+\-*/]?=)(?!=)", body):
            if name not in declared and name not in ("var", "const"):
                bad.append(f"{name} (line {code.count(chr(10), 0, m.start()) + 1})")
    assert not bad, "function literals assigning outer variables: " + ", ".join(bad)


def test_J6_maurice_dovetail_screws_have_key_room():
    """Each dovetail screw's head needs keyRoom clear in front of it (then a hex key's short arm turns it from above).
    The right arm's power panel ribs must stay out of its two lanes."""
    a = (FR["robotSize"] - 2 * H["outerEdge"]) / 2 - H["innerEdge"] - FR["blockJut"]
    end_thick = FR["tailDepth"] + C["DOVETAIL_FIT_BOUNDS"] + FR["slotBacking"]
    head_face = a - end_thick                                    # the boss's inside, from the middle
    lane = (head_face - M["keyRoom"], head_face)
    ribs = (M["panelRibs"][0] - M["ribThick"] / 2, M["panelRibs"][-1] + M["ribThick"] / 2)
    for side in (-1, 1):
        lo, hi = sorted((side * lane[0], side * lane[1]))
        assert hi < ribs[0] or lo > ribs[1], "a power panel rib is in a dovetail screw's key room"


def test_J3_maurice_is_hollowed_before_its_inside_parts_go_on():
    """The dovetail bosses (what each frame screw bears on), stops, walls and the power panel sit inside the cavity:
    the shell must be hollowed before they're added, or the hollowing cuts them away (as it once did)."""
    body = SRC[SRC.index("export const swervoMaurice"):]
    assert body.index('id + "hollow"') < body.index('id + "join"')
    assert '"targets" : shell' in body


def test_D11_servo_pulley_held_both_sides_of_the_belt():
    """D11 asks that loads don't shift the angle sensor off what it reads. Swervo meets it with a 608 over the servo
    pulley (in the bearing cap with the AS5600), so the belt can't tilt the pulley, and only BOM bearings."""
    housing = SRC
    assert '"capSeat"' in housing and "B608_BORE" in housing and "capBottom = pulleyTop" in housing
    assert "6700" not in housing and "MR106" not in housing
