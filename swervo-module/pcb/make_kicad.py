#!/usr/bin/env python3
"""Generate the hub hat's KiCad project (schematic and board) from INTERFACE_BOARD.md's tables.

Run with the system Python that has KiCad's pcbnew module (written against KiCad 10), with
kicad-cli on the PATH:

    python3 make_kicad.py

It writes hubhat.kicad_sch, hubhat.kicad_pcb, hubhat.kicad_pro, the project's symbol and footprint
libraries and their tables. The schematic and symbol library are written in KiCad 6's format (the
symbols are lifted from KiCad's libraries) and then brought up to date with kicad-cli. It's a
starting point: once you edit the project in KiCad, don't run it again, or it overwrites your
changes.

Board coordinates: the PCB is the Swervo hub hat feature's rectangle (SwervoModule.fs, HUB_HAT),
hub x -48..48 by hub z -32..53. On the board, X = hub z + 32 (0..85, the motor end on the right)
and Y = hub x + 48 (0..96, the RJ45 edge, under the basket's rim, at the top).
"""
import os
import re
import uuid as uuidlib

HERE = os.path.dirname(os.path.abspath(__file__))
KICAD = "/usr/share/kicad"
NAME = "hubhat"
TITLE = "Swervo hub hat"
REV = "A"
DATE = "2026-12-11"

# --------------------------------------------------------------------------------------------
# Footprints
# --------------------------------------------------------------------------------------------
FP_RJ45 = "Connector_RJ:RJ45_Amphenol_54602-x08_Horizontal"
FP_W26_4 = "Connector_Wire:SolderWire-0.15sqmm_1x04_P4mm_D0.5mm_OD1.5mm"     # 26 AWG plug leads, pigtails
FP_W22_3 = "Connector_Wire:SolderWire-0.5sqmm_1x03_P4.6mm_D0.9mm_OD2.1mm"    # 22 AWG servo plug leads
FP_W20_2 = "Connector_Wire:SolderWire-0.5sqmm_1x02_P4.6mm_D0.9mm_OD2.1mm"    # 20 AWG servo-power pigtails
FP_W18_2 = "Connector_Wire:SolderWire-1sqmm_1x02_P5.4mm_D1.4mm_OD2.7mm"      # 18 AWG motor plug leads
FP_W16_2 = "Connector_Wire:SolderWire-1.5sqmm_1x02_P6mm_D1.7mm_OD3mm"        # 16 AWG motor pigtails
FP_TB2 = "TerminalBlock_Phoenix:TerminalBlock_Phoenix_MKDS-1,5-2-5.08_1x02_P5.08mm_Horizontal"
FP_HDR3 = "Connector_PinHeader_2.54mm:PinHeader_1x03_P2.54mm_Vertical"
FP_HDR4 = "Connector_PinHeader_2.54mm:PinHeader_1x04_P2.54mm_Vertical"
FP_HDR2x5 = "Connector_PinHeader_2.54mm:PinHeader_2x05_P2.54mm_Vertical"
FP_DIP28 = "Package_DIP:DIP-28_W15.24mm_Socket"
FP_SJ = "Jumper:SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm"
FP_BUCK = "hubhat:Buck_Module_4Pad"
FP_ZIP = "hubhat:ZipTie_Slots_3mm_P8mm"
FP_ZIP_WIDE = "hubhat:ZipTie_Slots_3mm_P10.5mm"

SYM_CONN = {2: "Connector_Generic:Conn_01x02", 3: "Connector_Generic:Conn_01x03", 4: "Connector_Generic:Conn_01x04"}
SYM_RJ45 = "Connector:8P8C"
SYM_2x5 = "Connector_Generic:Conn_02x05_Odd_Even"
SYM_SJ = "Jumper:SolderJumper_2_Open"
SYM_TEENSY = "hubhat:Teensy3.2"

MODS = {1: "FL", 2: "FR", 3: "BL", 4: "BR"}

# --------------------------------------------------------------------------------------------
# Components: ref -> (symbol, value, footprint, {pin: net}, board (X, Y, rotation), schematic group)
# Nets are INTERFACE_BOARD.md's; "~" marks a pin that's deliberately unconnected.
# --------------------------------------------------------------------------------------------
parts = {}


def part(ref, sym, value, fp, pins, place, group):
    parts[ref] = dict(sym=sym, value=value, fp=fp, pins=pins, place=place, group=group)


JACK_X = [8, 24, 40, 56, 72]                       # HUB_HAT.jackZs + 32
MOTOR_Y = [x + 48 for x in (-15.98, -1.98, 12.02, 26.02)]   # CH_PORTS.motorXs: motor plugs 0-3
ENC_Y = [x + 48 for x in (-9.45, 4.55, 18.55, 32.55)]       # CH_PORTS.encXs: encoder plugs 0-3
SERVO_X = [z + 32 for z in (39.46, 29.3, 19.14)]           # CH_PORTS.servoZs: servo plugs 0-2
SERVO_Y = 43 + 48                                          # CH_PORTS.servoX

for n in range(1, 5):
    m = MODS[n]
    as3 = "AS_3V3_01" if n <= 2 else "AS_3V3_23"
    part(f"J{n}", SYM_RJ45, f"RJ45 {m}", FP_RJ45,
         {1: f"ENC_3V3_{n}", 2: "GND", 3: f"ENC_A_{n}", 4: "GND", 5: f"AS_OUT_{n - 1}", 6: f"ENC_B_{n}",
          7: as3, 8: f"SRV_PWM_{n}"}, ("jack", JACK_X[n - 1]), "jacks")
part("J5", SYM_RJ45, "RJ45 FACE", FP_RJ45,
     {1: "FACE_5V_L", 2: "GND", 3: "FACE_5V_R", 4: "GND", 5: "FACE_5V_B", 6: "GND", 7: "EYE_PWM", 8: "BROW_PWM"},
     ("jack", JACK_X[4]), "jacks")

for n in range(1, 5):
    m = MODS[n]
    # carrier plugs' leads (hub mode)
    part(f"E{n}", SYM_CONN[4], f"Encoder plug {n - 1} leads ({m})", FP_W26_4,
         {1: f"ENC_B_{n}", 2: f"ENC_A_{n}", 3: f"ENC_3V3_{n}", 4: "GND"}, (67.0, ENC_Y[n - 1], 0), "carrier")
    part(f"K{n}", SYM_CONN[2], f"Motor plug {n - 1} leads ({m})", FP_W18_2,
         {1: f"MOT_{n}+", 2: f"MOT_{n}-"}, (73.0, MOTOR_Y[n - 1], 0), "carrier")
    # pigtails and the Servo Hub header (both modes)
    x0 = 3 + (n - 1) * 11.5
    part(f"S{n}", SYM_CONN[3], f"Servo Hub ch {n - 1} ({m})", FP_HDR3,
         {1: "SGND", 2: f"SRV_6V_{n}", 3: f"SRV_PWM_{n}"}, (x0 + 1.5, 75.0, 90), "edge")
    part(f"P{n}", SYM_CONN[2], f"Servo power pigtail ({m})", FP_W20_2,
         {1: f"SRV_6V_{n}", 2: "SGND"}, (x0 + 1.5, 80.5, 0), "edge")
    part(f"M{n}", SYM_CONN[2], f"Motor pigtail ({m})", FP_W16_2,
         {1: f"MOT_{n}+", 2: f"MOT_{n}-"}, (x0 + 1.0, 86.5, 0), "edge")
    # Teensy mode: motor driver outputs
    part(f"D{n}", SYM_CONN[2], f"Motor driver out ({m})", FP_TB2,
         {1: f"MOT_{n}+", 2: f"MOT_{n}-"}, (60.0, MOTOR_Y[n - 1] - 2.0, 90), "teensy")

part("A1", SYM_CONN[4], "Analog pigtail, port 0-1", FP_W26_4,
     {1: "GND", 2: "AS_3V3_01", 3: "AS_OUT_1", 4: "AS_OUT_0"}, (6.0, 30.0, 270), "carrier")
part("A2", SYM_CONN[4], "Analog pigtail, port 2-3", FP_W26_4,
     {1: "GND", 2: "AS_3V3_23", 3: "AS_OUT_3", 4: "AS_OUT_2"}, (6.0, 48.0, 270), "carrier")
part("F1", SYM_CONN[3], "Servo plug 0 leads (left eye)", FP_W22_3,
     {1: "GND", 2: "FACE_5V_L", 3: "EYE_PWM"}, (SERVO_X[0], SERVO_Y - 6.6, 270), "carrier")
part("F2", SYM_CONN[3], "Servo plug 1 leads (right eye)", FP_W22_3,
     {1: "GND", 2: "FACE_5V_R", 3: "~"}, (SERVO_X[1], SERVO_Y - 6.6, 270), "carrier")
part("F3", SYM_CONN[3], "Servo plug 2 leads (eyebrows)", FP_W22_3,
     {1: "GND", 2: "FACE_5V_B", 3: "BROW_PWM"}, (SERVO_X[2], SERVO_Y - 6.6, 270), "carrier")

# Solder jumpers: open on the hub, closed in Teensy mode
jumpers = [(f"JP{n}E", f"ENC_3V3_{n}", "+3V3_T", (51.5, MOTOR_Y[n - 1] - 4.0, 90)) for n in range(1, 5)]
jumpers += [("JP1A", "AS_3V3_01", "+3V3_T", (10.0, 33.0, 90)), ("JP2A", "AS_3V3_23", "+3V3_T", (10.0, 51.0, 90))]
jumpers += [(f"JP{n}V", f"SRV_6V_{n}", "VSERVO", (3 + (n - 1) * 11.5 + 9.8, 75.0, 90)) for n in range(1, 5)]
jumpers += [("JP5L", "FACE_5V_L", "VSERVO", (69.8, 77.5, 0)), ("JP5R", "FACE_5V_R", "VSERVO", (65.5, 77.0, 0)),
            ("JP5B", "FACE_5V_B", "VSERVO", (SERVO_X[2], 77.0, 0)), ("JPG", "SGND", "GND", (50.0, 62.0, 90))]
for ref, a, b, pl in jumpers:
    part(ref, SYM_SJ, "Teensy mode: close", FP_SJ, {1: a, 2: b}, pl, "jumpers")

# Teensy mode, the middle of the board
T = {1: "GND", 2: "ENC_A_1", 3: "ENC_B_1", 4: "ENC_A_2", 5: "ENC_B_2", 6: "ENC_A_3", 7: "MOT_PWM_1",
     8: "MOT_PWM_2", 9: "ENC_B_3", 10: "ENC_A_4", 11: "MOT_PWM_3", 12: "MOT_PWM_4", 13: "ENC_B_4",
     14: "MOT_DIR_1", 15: "~", 16: "MOT_DIR_2", 17: "MOT_DIR_3", 18: "MOT_DIR_4", 19: "~",
     20: "I2C_SDA", 21: "I2C_SCL", 22: "AS_OUT_0", 23: "AS_OUT_1", 24: "AS_OUT_2", 25: "AS_OUT_3",
     26: "+3V3_T", 27: "GND", 28: "+5V"}
part("U1", SYM_TEENSY, "Teensy 3.2 (socketed)", FP_DIP28, T, (17.0, 24.0, 0), "teensy")
part("H1", SYM_2x5, "Motor drivers (PWM, DIR)", FP_HDR2x5,
     {1: "MOT_PWM_1", 2: "MOT_DIR_1", 3: "MOT_PWM_2", 4: "MOT_DIR_2", 5: "MOT_PWM_3", 6: "MOT_DIR_3",
      7: "MOT_PWM_4", 8: "MOT_DIR_4", 9: "GND", 10: "GND"}, (38.0, 25.0, 0), "teensy")
part("H2", SYM_CONN[4], "I2C to PCA9685", FP_HDR4,
     {1: "GND", 2: "+3V3_T", 3: "I2C_SDA", 4: "I2C_SCL"}, (46.0, 25.0, 0), "teensy")
part("S5", SYM_CONN[3], "PCA9685 ch 4 (eyes)", FP_HDR3, {1: "SGND", 2: "VSERVO", 3: "EYE_PWM"}, (38.0, 40.0, 0), "teensy")
part("S6", SYM_CONN[3], "PCA9685 ch 5 (eyebrows)", FP_HDR3, {1: "SGND", 2: "VSERVO", 3: "BROW_PWM"}, (42.0, 40.0, 0), "teensy")
part("B1", SYM_CONN[2], "VSERVO in (6 V UBEC)", FP_TB2, {1: "VSERVO", 2: "SGND"}, (40.5, 53.0, 0), "teensy")
part("B2", SYM_CONN[2], "Battery in", FP_TB2, {1: "VBAT", 2: "GND"}, (40.5, 64.5, 0), "teensy")
part("U2", SYM_CONN[4], "5 V buck module (IN+, IN-, OUT+, OUT-)", FP_BUCK,
     {1: "VBAT", 2: "GND", 3: "+5V", 4: "GND"}, (17.0, 61.0, 0), "teensy")

# Board-only parts (no symbol): zip-tie slot pairs next to each group of soldered leads
zipties = [(f"ZT{n}", (3 + (n - 1) * 11.5 + 4.0, 92.5, 0)) for n in range(1, 5)]
zipties += [("ZT5", (2.5, 36.0, 90)), ("ZT6", (2.5, 54.0, 90)), ("ZT7", (59.0, 80.5, 0))]
zipties = [(r, pl, FP_ZIP) for r, pl in zipties]
# the motor and encoder plugs' leads go over the motor-end edge: one tie per module across both groups
zipties += [(f"ZT{7 + n}", (82.5, (MOTOR_Y[n - 1] + ENC_Y[n - 1]) / 2, 90), FP_ZIP_WIDE) for n in range(1, 5)]

# --------------------------------------------------------------------------------------------
# S-expression helpers (just enough to lift symbols out of KiCad's libraries)
# --------------------------------------------------------------------------------------------
TOKEN = re.compile(r'"(?:[^"\\]|\\.)*"|\(|\)|[^\s()"]+')


def parse(text):
    stack = [[]]
    for t in TOKEN.findall(text):
        if t == "(":
            stack.append([])
        elif t == ")":
            done = stack.pop()
            stack[-1].append(done)
        else:
            stack[-1].append(t)
    return stack[0]


def dump(e, ind=0):
    if not isinstance(e, list):
        return e
    if all(not isinstance(x, list) for x in e):
        return "(" + " ".join(e) + ")"
    out = "(" + " ".join(x for x in e if not isinstance(x, list))
    for x in e:
        if isinstance(x, list):
            out += "\n" + "  " * (ind + 1) + dump(x, ind + 1)
    return out + ")"


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def uq(s):
    return s[1:-1] if s.startswith('"') else s


_NS = uuidlib.UUID("6f1d2b1e-5a3c-4c7e-9b8a-2d4e6f8a0c11")
_count = [0]


def uid(key=None):
    """Stable ids, so a rerun keeps the schematic's links to the board: named ones for the root
    sheet and the symbols, a running count for wires, labels and the like."""
    if key is None:
        _count[0] += 1
        key = f"item {_count[0]}"
    return str(uuidlib.uuid5(_NS, key))


_libcache = {}


def lib_symbol(lib_id):
    lib, name = lib_id.split(":")
    if lib == "hubhat":
        return teensy_symbol()
    if lib not in _libcache:
        with open(f"{KICAD}/symbols/{lib}.kicad_sym") as f:
            _libcache[lib] = parse(f.read())[0]
    for e in _libcache[lib]:
        if isinstance(e, list) and e[0] == "symbol" and uq(e[1]) == name:
            e = [x for x in e]
            e[1] = q(lib_id)
            return e
    raise KeyError(lib_id)


def teensy_symbol():
    left = [(1, "GND"), (2, "0"), (3, "1"), (4, "2"), (5, "3"), (6, "4"), (7, "5"), (8, "6"), (9, "7"),
            (10, "8"), (11, "9"), (12, "10"), (13, "11"), (14, "12")]
    right = [(28, "VIN"), (27, "AGND"), (26, "3.3V"), (25, "23/A9"), (24, "22/A8"), (23, "21/A7"),
             (22, "20/A6"), (21, "19/SCL"), (20, "18/SDA"), (19, "17"), (18, "16"), (17, "15"),
             (16, "14"), (15, "13/LED")]
    pins = ""
    for i, (num, nm) in enumerate(left):
        pins += f'\n      (pin passive line (at -12.7 {16.51 - 2.54 * i:.2f} 0) (length 2.54) (name "{nm}" (effects (font (size 1.27 1.27)))) (number "{num}" (effects (font (size 1.27 1.27)))))'
    for i, (num, nm) in enumerate(right):
        pins += f'\n      (pin passive line (at 12.7 {16.51 - 2.54 * i:.2f} 180) (length 2.54) (name "{nm}" (effects (font (size 1.27 1.27)))) (number "{num}" (effects (font (size 1.27 1.27)))))'
    text = f'''(symbol "hubhat:Teensy3.2" (pin_names (offset 1.016)) (in_bom yes) (on_board yes)
    (property "Reference" "U" (id 0) (at -10.16 20.32 0) (effects (font (size 1.27 1.27)) (justify left)))
    (property "Value" "Teensy3.2" (id 1) (at -10.16 -20.32 0) (effects (font (size 1.27 1.27)) (justify left)))
    (property "Footprint" "{FP_DIP28}" (id 2) (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
    (property "Datasheet" "https://www.pjrc.com/teensy/pinout.html" (id 3) (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
    (property "ki_description" "Teensy 3.2, outer 28 pins (DIP-28, 0.6 in)" (id 4) (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
    (symbol "Teensy3.2_0_1"
      (rectangle (start -10.16 19.05) (end 10.16 -19.05) (stroke (width 0.254) (type default) (color 0 0 0 0)) (fill (type background))))
    (symbol "Teensy3.2_1_1"{pins}))'''
    return parse(text)[0]


PIN_NAMES = {}


def sym_pins(symexpr):
    """{number: (x, y, angle)} in symbol coordinates (y up)."""
    out = {}

    def walk(e):
        for x in e:
            if isinstance(x, list):
                if x[0] == "pin":
                    at = next(y for y in x if isinstance(y, list) and y[0] == "at")
                    num = next(y for y in x if isinstance(y, list) and y[0] == "number")
                    nm = next(y for y in x if isinstance(y, list) and y[0] == "name")
                    out[uq(num[1])] = (float(at[1]), float(at[2]), float(at[3]))
                    PIN_NAMES[(uq(symexpr[1]), uq(num[1]))] = uq(nm[1])
                else:
                    walk(x)
    walk(symexpr)
    return out


def sym_props(symexpr):
    out = {}
    for x in symexpr:
        if isinstance(x, list) and x[0] == "property":
            at = next(y for y in x if isinstance(y, list) and y[0] == "at")
            eff = next((y for y in x if isinstance(y, list) and y[0] == "effects"), None)
            out[uq(x[1])] = (float(at[1]), float(at[2]), float(at[3]), eff)
    return out


# --------------------------------------------------------------------------------------------
# Schematic
# --------------------------------------------------------------------------------------------
G = 2.54


def snap(v):
    return round(v / 1.27) * 1.27


# Where each symbol sits on the A3 sheet, and each group's heading
SCH_POS = {}
for i in range(5):
    SCH_POS[f"J{i + 1}"] = (30 + i * 55, 45)
for i, r in enumerate(["A1", "A2", "E1", "E2", "E3", "E4"]):
    SCH_POS[r] = (35 + i * 40, 85)
for i, r in enumerate(["K1", "K2", "K3", "K4", "F1", "F2", "F3"]):
    SCH_POS[r] = (35 + i * 40, 110)
for n in range(1, 5):
    SCH_POS[f"S{n}"] = (35 + (n - 1) * 45, 150)
    SCH_POS[f"P{n}"] = (35 + (n - 1) * 45, 165)
    SCH_POS[f"M{n}"] = (35 + (n - 1) * 45, 180)
for i, r in enumerate(["JP1E", "JP2E", "JP3E", "JP4E", "JP1A", "JP2A", "JP1V", "JP2V", "JP3V", "JP4V",
                       "JP5L", "JP5R", "JP5B", "JPG"]):
    SCH_POS[r] = (35 + (i % 5) * 45, 215 + (i // 5) * 12.7)
SCH_POS.update({"U1": (250, 185), "H1": (262, 228),
                "D1": (320, 150), "D2": (320, 165), "D3": (320, 180), "D4": (320, 195),
                "S5": (320, 212), "S6": (320, 227),
                "B1": (375, 150), "B2": (375, 165), "U2": (375, 182), "H2": (375, 205)})
GROUPS = {
    "jacks": (15, 25, "Patch cables (T568B, straight through): J1-J4 modules FL, FR, BL, BR; J5 the face"),
    "carrier": (15, 70, "Carrier plugs' leads (hub mode) and the analog pigtails"),
    "edge": (15, 135, "Bottom edge: Servo Hub headers and the modules' Powerpole pigtails (both modes)"),
    "jumpers": (15, 200, "Solder jumpers: open on the hub, closed in Teensy mode"),
    "teensy": (215, 135, "Teensy mode (leave unfitted on the hub)"),
}


def build_schematic():
    root = uid("root sheet")
    libs = {}
    items = []
    instances = []
    texts = []
    order = {}
    for ref in sorted(parts, key=lambda r: (parts[r]["group"], re.sub(r"\d+", lambda m: m.group().zfill(3), r))):
        order.setdefault(parts[ref]["group"], []).append(ref)
    for g, (gx, gy, title) in GROUPS.items():
        texts.append(f'  (text {q(title)} (at {gx:.2f} {gy:.2f} 0)\n    (effects (font (size 2.54 2.54) bold) (justify left bottom))\n    (uuid {uid()})\n  )')
    for g in GROUPS:
        for ref in order.get(g, []):
            p = parts[ref]
            if p["sym"] not in libs:
                libs[p["sym"]] = lib_symbol(p["sym"])
            se = libs[p["sym"]]
            sx, sy = SCH_POS[ref]
            sx, sy = snap(sx), snap(sy)
            su = uid("symbol " + ref)
            p["uuid"] = su
            p["pin_names"] = {n: PIN_NAMES.get((p["sym"], n), "") for n in sym_pins(se)}
            pins = sym_pins(se)
            props = sym_props(se)
            fields = []
            for fid, (key, val) in enumerate([("Reference", ref), ("Value", p["value"]), ("Footprint", p["fp"]), ("Datasheet", "~")]):
                px, py, pa, eff = props.get(key, (0, 0, 0, None))
                effs = dump(eff) if eff else "(effects (font (size 1.27 1.27)))"
                if key in ("Footprint", "Datasheet") and "hide" not in effs:
                    effs = effs[:-1] + " hide)"
                fields.append(f'    (property {q(key)} {q(val)} (id {fid}) (at {sx + px:.2f} {sy - py:.2f} {pa:g})\n      {effs}\n    )')
            pinlines = "\n".join(f'    (pin {q(n)} (uuid {uid()}))' for n in pins)
            in_bom = "no" if p["fp"].split(":")[0] in ("Connector_Wire", "Jumper") else "yes"
            items.append(f'  (symbol (lib_id {q(p["sym"])}) (at {sx:.2f} {sy:.2f} 0) (unit 1)\n    (in_bom {in_bom}) (on_board yes)\n    (uuid {su})\n'
                         + "\n".join(fields) + "\n" + pinlines + "\n  )")
            instances.append(f'    (path "/{su}"\n      (reference {q(ref)}) (unit 1) (value {q(p["value"])}) (footprint {q(p["fp"])})\n    )')
            for num, (px, py, pa) in pins.items():
                net = p["pins"].get(int(num))
                ex, ey = sx + px, sy - py
                import math
                dx, dy = -math.cos(math.radians(pa)), math.sin(math.radians(pa))
                if net is None or net == "~":
                    items.append(f'  (no_connect (at {ex:.2f} {ey:.2f}) (uuid {uid()}))')
                    continue
                lx, ly = ex + dx * G, ey + dy * G
                items.append(f'  (wire (pts (xy {ex:.2f} {ey:.2f}) (xy {lx:.2f} {ly:.2f}))\n    (stroke (width 0) (type default) (color 0 0 0 0))\n    (uuid {uid()})\n  )')
                ang = {(-1, 0): 180, (1, 0): 0, (0, -1): 90, (0, 1): 270}[(round(dx), round(dy))]
                just = "left" if ang in (0, 90) else "right"
                items.append(f'  (label {q(net)} (at {lx:.2f} {ly:.2f} {ang})\n    (effects (font (size 1.27 1.27)) (justify {just} bottom))\n    (uuid {uid()})\n  )')
    notes = [
        "Net names are INTERFACE_BOARD.md's. Module n (1-4: FL, FR, BL, BR) uses Control Hub motor and encoder port n-1 and Servo Hub channel n-1.",
        "Refs not named in INTERFACE_BOARD.md: E1-E4 encoder plugs 0-3, K1-K4 motor plugs 0-3, F1-F3 servo plugs 0-2 (the carrier plugs' leads);",
        "A1, A2 the analog pigtails (ports 0-1, 2-3); H1 motor-driver header, H2 I2C header, B1 VSERVO in, B2 battery in, U2 the 5 V buck module.",
        "Servo plug 1's signal lead (F2.3) is deliberately unconnected: both eyes follow servo port 0.",
        "Current: SRV_6V_n and SGND up to ~2.5 A each (2 mm traces); MOT_n+/- up to ~8.5 A at a stall (4 mm both layers, or 2 oz). SGND joins GND only at JPG.",
    ]
    import textwrap
    lines = [ln for t in notes for ln in textwrap.wrap(t, 80, subsequent_indent="  ")]
    for i, t in enumerate(lines):
        texts.append(f'  (text {q(t)} (at 300 {72 + i * 4.5:.2f} 0)\n    (effects (font (size 1.524 1.524)) (justify left bottom))\n    (uuid {uid()})\n  )')
    libtxt = "\n".join("    " + dump(e, 2) for e in libs.values())
    sch = f'''(kicad_sch (version 20211123) (generator eeschema)

  (uuid {root})

  (paper "A3")

  (title_block
    (title {q(TITLE)})
    (date {q(DATE)})
    (rev {q(REV)})
    (comment 1 "See swervo-module/INTERFACE_BOARD.md")
    (comment 2 "Generated by make_kicad.py")
  )

  (lib_symbols
{libtxt}
  )

{chr(10).join(texts)}

{chr(10).join(items)}

  (sheet_instances
    (path "/" (page "1"))
  )

  (symbol_instances
{chr(10).join(instances)}
  )
)
'''
    with open(os.path.join(HERE, f"{NAME}.kicad_sch"), "w") as f:
        f.write(sch)
    with open(os.path.join(HERE, f"{NAME}.kicad_sym"), "w") as f:
        f.write("(kicad_symbol_lib (version 20211014) (generator make_kicad.py)\n  "
                + dump(teensy_symbol(), 1).replace('"hubhat:Teensy3.2"', '"Teensy3.2"', 1) + "\n)\n")
    return root


# --------------------------------------------------------------------------------------------
# Project footprints
# --------------------------------------------------------------------------------------------
def write_footprints():
    d = os.path.join(HERE, f"{NAME}.pretty")
    os.makedirs(d, exist_ok=True)
    def zip_fp(pitch):
        name = f"ZipTie_Slots_3mm_P{pitch:g}mm"
        h = pitch / 2
        return name, f'''(footprint "{name}" (version 20211014) (generator make_kicad.py) (layer "F.Cu")
  (descr "Pair of 3 x 1.5 mm slots, {pitch:g} mm apart: a zip tie through them holds a group of soldered leads to the board (strain relief)")
  (tags "zip tie cable tie strain relief slot")
  (attr board_only exclude_from_pos_files exclude_from_bom)
  (fp_text reference "REF**" (at 0 -3) (layer "F.SilkS") hide (effects (font (size 1 1) (thickness 0.15))))
  (fp_text value "{name}" (at 0 3) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))
  (fp_line (start {-h + 1.4:g} 0) (end {h - 1.4:g} 0) (layer "F.SilkS") (width 0.12))
  (fp_rect (start {-h - 1.0:g} -1.75) (end {h + 1.0:g} 1.75) (layer "F.CrtYd") (width 0.05) (fill none))
  (pad "" np_thru_hole oval (at {-h:g} 0) (size 1.5 3) (drill oval 1.5 3) (layers *.Cu *.Mask))
  (pad "" np_thru_hole oval (at {h:g} 0) (size 1.5 3) (drill oval 1.5 3) (layers *.Cu *.Mask))
)
'''

    buck_fp = f'''(footprint "Buck_Module_4Pad" (version 20211014) (generator make_kicad.py) (layer "F.Cu")
  (descr "Small buck module (Mini-360 size, 17 x 11 mm) on its corner pads, soldered on with wire legs: 1 IN+, 2 IN-, 3 OUT+, 4 OUT-")
  (tags "buck DC-DC module")
  (attr through_hole)
  (fp_text reference "REF**" (at 8.5 -2.2) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))
  (fp_text value "Buck_Module_4Pad" (at 8.5 10.2) (layer "F.Fab") (effects (font (size 1 1) (thickness 0.15))))
  (fp_rect (start -1 -1) (end 16 9) (layer "F.SilkS") (width 0.12) (fill none))
  (fp_rect (start -1.25 -1.25) (end 16.25 9.25) (layer "F.CrtYd") (width 0.05) (fill none))
  (fp_text user "IN" (at 1 4 90) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))
  (fp_text user "5V OUT" (at 14 4 90) (layer "F.SilkS") (effects (font (size 1 1) (thickness 0.15))))
  (pad "1" thru_hole rect (at 0 0) (size 1.8 1.8) (drill 1) (layers *.Cu *.Mask))
  (pad "2" thru_hole circle (at 0 8) (size 1.8 1.8) (drill 1) (layers *.Cu *.Mask))
  (pad "3" thru_hole circle (at 15 0) (size 1.8 1.8) (drill 1) (layers *.Cu *.Mask))
  (pad "4" thru_hole circle (at 15 8) (size 1.8 1.8) (drill 1) (layers *.Cu *.Mask))
)
'''
    for pitch in (8, 10.5):
        name, text = zip_fp(pitch)
        with open(os.path.join(d, f"{name}.kicad_mod"), "w") as f:
            f.write(text)
    with open(os.path.join(d, "Buck_Module_4Pad.kicad_mod"), "w") as f:
        f.write(buck_fp)


# --------------------------------------------------------------------------------------------
# Board
# --------------------------------------------------------------------------------------------
W, H = 85.0, 96.0          # hub z by hub x
OX, OY = 100.0, 50.0       # where the board's top-left corner sits on the page


def build_board():
    import pcbnew
    mm = pcbnew.FromMM

    def pt(x, y):
        return pcbnew.VECTOR2I(mm(OX + x), mm(OY + y))

    board = pcbnew.BOARD()
    tb = board.GetTitleBlock()
    tb.SetTitle(TITLE)
    tb.SetRevision(REV)
    tb.SetDate(DATE)
    tb.SetComment(0, "See swervo-module/INTERFACE_BOARD.md")
    tb.SetComment(1, "Generated by make_kicad.py: connectors roughly placed, not routed")
    board.SetCopperLayerCount(2)

    nets = {}

    def net(name, path=True):
        if name not in nets:
            ni = pcbnew.NETINFO_ITEM(board, ("/" if path else "") + name)
            board.Add(ni)
            nets[name] = ni
        return nets[name]

    def load(fpid):
        lib, name = fpid.split(":")
        path = os.path.join(HERE, f"{lib}.pretty") if lib == "hubhat" else f"{KICAD}/footprints/{lib}.pretty"
        fp = pcbnew.FootprintLoad(path, name)
        fp.SetFPID(pcbnew.LIB_ID(lib, name))
        return fp

    for ref, p in parts.items():
        fp = load(p["fp"])
        fp.SetReference(ref)
        fp.SetValue(p["value"])
        fp.SetPath(pcbnew.KIID_PATH("/" + p["uuid"]))
        board.Add(fp)
        for pad in fp.Pads():
            num = pad.GetNumber()
            if not num.isdigit():
                continue
            if p["pins"].get(int(num), "~") != "~":
                pad.SetNet(net(p["pins"][int(num)]))
            else:   # a no-connect pin: the net name KiCad gives it from the schematic
                pn = p["pin_names"].get(num, "") or f"Pin_{num}"
                pad.SetNet(net(f"unconnected-({ref}-{pn}-Pad{num})".replace("/", "{slash}"), path=False))
        if p["place"][0] == "jack":
            # 180 deg: the jack's mouth over the top edge, flush with it; centred on HUB_HAT.jackZs
            fp.SetOrientationDegrees(180)
            fp.SetPosition(pt(0, 0))
            fp.BuildCourtyardCaches()
            bb = fp.GetCourtyard(pcbnew.F_CrtYd).BBox()   # the courtyard is 0.25 mm outside the body here
            cx = (bb.GetLeft() + bb.GetRight()) / 2
            fp.Move(pcbnew.VECTOR2I(int(mm(OX + p["place"][1]) - cx), int(mm(OY - 0.25) - bb.GetTop())))
        else:
            x, y, r = p["place"]
            fp.SetOrientationDegrees(r)
            fp.SetPosition(pt(x, y))
    for ref, (x, y, r), zfp in zipties:
        fp = load(zfp)
        fp.SetReference(ref)
        fp.SetValue("Zip-tie slots")
        fp.SetOrientationDegrees(r)
        fp.SetPosition(pt(x, y))
        board.Add(fp)

    # outline
    for (x0, y0, x1, y1) in [(0, 0, W, 0), (W, 0, W, H), (W, H, 0, H), (0, H, 0, 0)]:
        s = pcbnew.PCB_SHAPE(board)
        s.SetShape(pcbnew.SHAPE_T_SEGMENT)
        s.SetStart(pt(x0, y0))
        s.SetEnd(pt(x1, y1))
        s.SetLayer(pcbnew.Edge_Cuts)
        s.SetWidth(mm(0.1))
        board.Add(s)

    def text(s, x, y, layer=pcbnew.F_SilkS, size=1.2, angle=0, mirror=False):
        t = pcbnew.PCB_TEXT(board)
        t.SetText(s)
        t.SetPosition(pt(x, y))
        t.SetLayer(layer)
        t.SetTextSize(pcbnew.VECTOR2I(mm(size), mm(size)))
        t.SetTextThickness(mm(size * 0.15))
        if angle:
            t.SetTextAngleDegrees(angle)
        if mirror:
            t.SetMirrored(True)
        board.Add(t)

    # jack labels (module per jack), and the mode of each jumper group
    for i, lbl in enumerate(["FL", "FR", "BL", "BR", "FACE"]):
        text(lbl, JACK_X[i], 20.4, size=1.5)
    for n in range(1, 5):
        text(MODS[n], 3 + (n - 1) * 11.5 + 4.0, 72.0, size=1.0)
        text("TEENSY", 49.4, MOTOR_Y[n - 1] - 4.0, size=0.8, angle=90)
    text("JP: CLOSE FOR TEENSY, OPEN ON HUB", 30.0, 94.8, size=0.8)
    text(f"{TITLE} rev {REV}", W / 2, 46.0, layer=pcbnew.B_SilkS, size=1.5, mirror=True)

    # the carrier's tab bolt (hub's corner bolt, M3 x 16 into a 7 mm standoff) is off the board, 11 mm past
    # the motor-end edge; marked on Dwgs.User so the PCB stays a plain rectangle
    bx, by = 64 + 32, 44 + 48
    c = pcbnew.PCB_SHAPE(board)
    c.SetShape(pcbnew.SHAPE_T_CIRCLE)
    c.SetStart(pt(bx, by))
    c.SetEnd(pt(bx + 1.7, by))
    c.SetLayer(pcbnew.Dwgs_User)
    c.SetWidth(mm(0.1))
    board.Add(c)
    text("carrier tab bolt (M3, off board)", bx - 2, by + 3.5, layer=pcbnew.Dwgs_User, size=1.0)
    text("RJ45 edge: under the basket's rim", W / 2, -6, layer=pcbnew.Dwgs_User, size=1.2)
    text("toward the inner wall", W / 2, H + 4, layer=pcbnew.Dwgs_User, size=1.2)
    text("motor / encoder end", W + 4, H / 2, layer=pcbnew.Dwgs_User, size=1.2, angle=90)

    # GND pour on the bottom layer
    z = pcbnew.ZONE(board)
    z.SetLayer(pcbnew.B_Cu)
    z.SetNet(net("GND"))
    z.SetIsFilled(False)
    o = z.Outline()
    o.NewOutline()
    for (x, y) in [(0.5, 0.5), (W - 0.5, 0.5), (W - 0.5, H - 0.5), (0.5, H - 0.5)]:
        o.Append(mm(OX + x), mm(OY + y))
    z.SetLocalClearance(mm(0.3))
    z.SetMinThickness(mm(0.25))
    z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
    board.Add(z)
    pcbnew.ZONE_FILLER(board).Fill(board.Zones())

    path = os.path.join(HERE, f"{NAME}.kicad_pcb")
    board.Save(path)
    return board, nets


class Box:
    def __init__(self, l, t, r, b):
        self.l, self.t, self.r, self.b = l, t, r, b

    def GetLeft(self):
        return self.l

    def GetTop(self):
        return self.t

    def GetRight(self):
        return self.r

    def GetBottom(self):
        return self.b


def overlaps(board):
    """Pairs of footprints whose courtyards' bounding boxes overlap (a rough placement check)."""
    import pcbnew
    fps = list(board.GetFootprints())
    boxes = []
    for fp in fps:
        fp.BuildCourtyardCaches()
        cy = fp.GetCourtyard(pcbnew.F_CrtYd)
        bb = None
        if cy.OutlineCount():
            ol = cy.COutline(0)
            xs = [ol.CPoint(k).x for k in range(ol.PointCount())]
            ys = [ol.CPoint(k).y for k in range(ol.PointCount())]
            bb = Box(min(xs), min(ys), max(xs), max(ys))
        boxes.append((fp.GetReference(), bb))
    out = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i][1], boxes[j][1]
            if a is None or b is None:
                continue
            ox = min(a.GetRight(), b.GetRight()) - max(a.GetLeft(), b.GetLeft())
            oy = min(a.GetBottom(), b.GetBottom()) - max(a.GetTop(), b.GetTop())
            if ox > 0 and oy > 0:
                out.append((boxes[i][0], boxes[j][0], pcbnew.ToMM(ox), pcbnew.ToMM(oy)))
    inside = []
    for ref, bb in boxes:
        if bb is None:
            continue
        l, t, r, b = (pcbnew.ToMM(v) for v in (bb.GetLeft(), bb.GetTop(), bb.GetRight(), bb.GetBottom()))
        if l < OX - 0.01 or t < OY - 0.01 or r > OX + W + 0.01 or b > OY + H + 0.01:
            inside.append((ref, round(l - OX, 2), round(t - OY, 2), round(r - OX, 2), round(b - OY, 2)))
    return out, inside


# --------------------------------------------------------------------------------------------
# Project file and library tables
# --------------------------------------------------------------------------------------------
def write_project(nets):
    import json
    def cls(name, width, clearance, desc):
        return {"name": name, "description": desc, "clearance": clearance, "track_width": width,
                "via_diameter": 1.2 if width >= 2 else 0.8, "via_drill": 0.6 if width >= 2 else 0.4,
                "microvia_diameter": 0.3, "microvia_drill": 0.1, "diff_pair_gap": 0.25, "diff_pair_via_gap": 0.25,
                "diff_pair_width": 0.2, "line_style": 0, "wire_width": 6, "bus_width": 12, "priority": 2147483647,
                "pcb_color": "rgba(0, 0, 0, 0.000)", "schematic_color": "rgba(0, 0, 0, 0.000)"}

    pro = {
        "board": {"design_settings": {"defaults": {"board_outline_line_width": 0.1, "copper_line_width": 0.2},
                                      "rules": {"min_clearance": 0.2, "min_track_width": 0.2, "min_via_diameter": 0.6,
                                                "min_through_hole_diameter": 0.3, "min_hole_clearance": 0.25,
                                                "min_copper_edge_clearance": 0.3},
                                      "track_widths": [0.0, 0.3, 0.5, 1.0, 2.0, 4.0],
                                      "via_dimensions": [{"diameter": 0.0, "drill": 0.0}, {"diameter": 1.2, "drill": 0.6}]}},
        "boards": [],
        "libraries": {"pinned_footprint_libs": [], "pinned_symbol_libs": []},
        "meta": {"filename": f"{NAME}.kicad_pro", "version": 1},
        "net_settings": {"classes": [
            cls("Default", 0.3, 0.2, "signals"),
            cls("Motor", 4.0, 0.3, "MOT_n+/-: ~8.5 A at a stall; 4 mm on both layers with vias, or 2 oz"),
            cls("ServoPower", 2.0, 0.25, "servo 6 V / 5 V and SGND: ~2.5 A per servo at a stall"),
            cls("Power", 1.0, 0.25, "Teensy mode battery and 5 V"),
        ], "meta": {"version": 4}, "net_colors": None, "netclass_assignments": None,
            "netclass_patterns": [{"netclass": "Motor", "pattern": "/MOT_[1-4][+-]"},
                                  {"netclass": "ServoPower", "pattern": "/SRV_6V_*"},
                                  {"netclass": "ServoPower", "pattern": "/FACE_5V_*"},
                                  {"netclass": "ServoPower", "pattern": "/SGND"},
                                  {"netclass": "ServoPower", "pattern": "/VSERVO"},
                                  {"netclass": "Power", "pattern": "/VBAT"},
                                  {"netclass": "Power", "pattern": "/+5V"}]},
        "pcbnew": {"last_paths": {}, "page_layout_descr_file": ""},
        "schematic": {"drawing": {"default_line_thickness": 6.0, "default_text_size": 50.0, "label_size_ratio": 0.375,
                                  "pin_symbol_size": 25.0, "text_offset_ratio": 0.15},
                      "legacy_lib_dir": "", "legacy_lib_list": [], "meta": {"version": 1},
                      "page_layout_descr_file": "", "plot_directory": "", "spice_adjust_passive_values": False,
                      "spice_external_command": "spice \"%I\"", "subpart_first_id": 65, "subpart_id_separator": 0},
        "sheets": [[ROOT_UUID, ""]],
        "text_variables": {},
    }
    path = os.path.join(HERE, f"{NAME}.kicad_pro")
    if not os.path.exists(path):   # once KiCad has it (Board Setup, net classes...), it's KiCad's
        with open(path, "w") as f:
            json.dump(pro, f, indent=2)
            f.write("\n")
    with open(os.path.join(HERE, "sym-lib-table"), "w") as f:
        f.write('(sym_lib_table\n  (lib (name "hubhat")(type "KiCad")(uri "${KIPRJMOD}/hubhat.kicad_sym")(options "")(descr "Hub hat parts"))\n)\n')
    with open(os.path.join(HERE, "fp-lib-table"), "w") as f:
        f.write('(fp_lib_table\n  (lib (name "hubhat")(type "KiCad")(uri "${KIPRJMOD}/hubhat.pretty")(options "")(descr "Hub hat footprints"))\n)\n')


if __name__ == "__main__":
    write_footprints()
    ROOT_UUID = build_schematic()
    board, nets = build_board()
    write_project(nets)
    import subprocess
    for kind, f in (("sch", f"{NAME}.kicad_sch"), ("sym", f"{NAME}.kicad_sym")):
        subprocess.run(["kicad-cli", kind, "upgrade", "--force", os.path.join(HERE, f)], check=True)
    ov, out = overlaps(board)
    print(f"{len(parts)} symbols, {len([n for n in nets if not n.startswith('unconnected')])} nets, {len(list(board.GetFootprints()))} footprints")
    for o in ov:
        print("courtyards overlap: %s %s (%.2f x %.2f mm)" % o)
    for o in out:
        print("off the board: %s (%s, %s)-(%s, %s)" % o)
