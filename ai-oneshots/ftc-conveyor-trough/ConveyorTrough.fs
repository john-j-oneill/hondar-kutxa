FeatureScript 2491;
import(path : "onshape/std/common.fs", version : "2491.0");

// =============================================================================
//  FTC Ball Conveyor Trough
//
//  A semicircular trough that guides pickleballs along a REV GT2 3mm-pitch
//  belt, made as printable parts:
//
//    Trough half A, Trough half B
//        Split down the middle (Y = 0). Each half is one side wall, one skirt
//        and half of the floor; print each lying on its outer face. The halves
//        meet in the middle, and the belt rides in a shallow groove on top of
//        the joined floor.
//    Tie 1..n
//        Blocks under the floor, inside the belt loop, that hold the halves
//        together: an M3 screw through each skirt into a heat-set insert in
//        each end of a tie. Put the ties in and loop the belt around them
//        (and the pulleys) before closing up the second half.
//    Bearing sleeve 1..n, Motor spacer
//        608 bearings (8 x 22 x 7) press into bosses on the inside of the
//        skirts (outer faces stay flat for printing) at every shaft end
//        except the motor's; a thin lip on the outside stops them. Each
//        printed sleeve turns a bearing's 8 mm bore into a 5 mm hex and
//        carries on as the spacer to the pulley, bearing on the inner race
//        only. The motor side gets a plain hex spacer. Print standing on the
//        wide end. Assembly: press the bearings into each half, then shaft,
//        sleeves and pulley go in as the halves close.
//
//    Flywheel plate A, Flywheel plate B (hookshot)
//        Two of the team's printed flywheels (PETG hub, TPU face), each bolted
//        to the output disc of an HD Hex motor with a bare UltraPlanetary (no
//        cartridges), with the ball squeezed between them. The lower wheel sits right over the exit
//        pulley; the upper one is ahead of it and higher. The trough slopes up
//        15 deg and the line between the axles is 25 deg to the ground, so the
//        ball leaves heading back over the intake, 65 deg up. Each plate
//        carries half of a ramp (the trough's cross-section) that curves up
//        around the lower wheel, squeezed against it, and hands the ball to
//        the upper one. On one plate each gearbox sits in a hex pocket from
//        the outside, its face against a 3 mm web inside a cup that reaches in
//        to center the wheel on the ball (6x M3 from inside, through the web,
//        before the wheel goes on). On the other plate a boss reaches in with
//        a 608 for the hub's 8 mm pin. No shafts.
//        The plates sit on top of the halves' side walls and lap down over
//        their outsides: 22 mm down behind the exit axle (above the exit end
//        motor), to the bottom over a tab past it. Per side, 2 M3 x 16 through
//        the tab (heads inside) and 2 M3 x 16 flat heads countersunk flush into
//        the trough's curve, all with nylock nuts on the plate (do it before
//        closing up the halves). Under the lower flywheel, a row of M3 holes
//        16 mm apart runs level with the ground as mounted, for REV C-channel
//        or 15 mm extrusion. Print lying on the outer face, with supports
//        under the ramp. Under the ramp, each plate's half of it has a rib
//        along the centre seam, its far face sloped 35 deg so it prints;
//        4 M3 x 25 through both ribs (nylocks, in counterbores) hold the
//        plates together. Just under the upper wheel, a post (half on each
//        plate, meeting at the seam) takes one more M3 x 45. Every one of
//        these bolts' heads and nylocks is down a 10 mm hole (through the
//        plate or exit tab where they're in the way) that fits a 5.5 mm
//        nut driver. Over the upper wheel, a glue-on brace (added after the
//        first plates were printed) slides down over both plates' top edges
//        and is held with CA: a slot for each plate's edge with a lip on
//        either face, joined by a bridge clear of the wheel. It prints on its
//        flat top face with no supports.
//    Cage (glue on)
//        Over the conveyor, from just inside the intake mouth to the flywheel
//        plates, so an eager intake can't throw balls out: 4 mm hoops (up the
//        walls, in at 45 deg, across a flat roof that clears a ball like the
//        walls do; wider over the flare) and three rails along the roof. Each
//        hoop's feet sit on the wall tops with a lip down the outside to glue
//        with CA. Prints upside down on its roof, no supports, on a bed of
//        its own.
//    Intake flare (part of the halves)
//        Over the last 3 in at the end away from the exit, the curve gives way
//        to a flat floor (level with the bottom of the curve, belt groove
//        still in it) and straight walls flaring from 80 mm to 6 in apart
//        inside. The corners between floor and walls are filled, from the
//        trough's full curve where the flare starts down to a 25 mm round at
//        the mouth, so balls coming in wide get funnelled into the curve. Below the floor nothing changes. With the flare the halves
//        no longer lie flat on their outer faces: print them standing on the
//        intake mouth, 244 mm tall. The cavity, bore and walls then all run
//        straight up and only the undersides of the round holes want support
//        (standing on the skirt instead needs a cavity full of it). Use a brim.
//
//  Print layout: tick "Lay out for printing" (best in a Part Studio of its own) and the
//  printed parts are turned the way the notes above say and set out on outlines of the
//  300 x 320 area both of the H2D's nozzles reach (PLA and support material): two beds, a
//  flywheel plate and a trough half on each, the ties, sleeves and spacer down the side of
//  the first. No COTS parts.
//
//  The dialog only offers what a team would actually change: belt, pulleys,
//  motor, and where the motor goes. Everything else is a constant below.
//
//  Coordinates before placement:
//    X = direction of travel (pulley shafts at X = +/- centerDistance / 2)
//    Y = across the trough (halves split at Y = 0)
//    Z = up (Z = 0 is the lowest point of the trough's curve)
//
//  Center distance for two equal pulleys is exact:
//      C = pitch * (beltTeeth - pulleyTeeth) / 2
// =============================================================================

// ---------------- Fixed design constants ----------------
const GT2_PITCH = 3 * millimeter;
const BELT_THICKNESS = 2.4 * millimeter;      // GT2 3mm, teeth included
const BELT_BACK_OFFSET = 0.9 * millimeter;    // pitch line to back of belt

const BALL_DIAMETER = 74 * millimeter;        // pickleball, with a little margin
const BALL_CLEARANCE = 3 * millimeter;        // per side, ball to trough wall
const WALL = 4 * millimeter;                  // wall, skirt and floor thickness
// Belt height: 3/4 of the belt's thickness stands above the trough's lowest
// point, so the ball sits on the belt (and anything stuck to it) rather than
// the floor. The rest sits in a shallow groove that keeps the belt tracking.
const BELT_ABOVE_FRACTION = 0.75;

const BELT_WIDTH = 9 * millimeter;            // REV pulleys have 10.1 mm of teeth
const GROOVE_CLEARANCE = 1 * millimeter;      // per side
const GROOVE_END_CHAMFER = 2 * millimeter;    // 45 deg lead-in where the groove meets each pulley pocket
const PULLEY_WIDTH = 13.2 * millimeter;       // REV drawing: pulley with insert, flanges included
const PULLEY_CLEARANCE = 1.5 * millimeter;

// 608 bearings and printed hex sleeves. Fits are a bit looser than swervo-module's
// PETG coupons found snug: the sleeves and spacers hold everything in place, so
// nothing here needs to be tight.
const B608_OD = 22 * millimeter;              // 608: 8 x 22 x 7 mm
const B608_ID = 8 * millimeter;
const B608_W = 7 * millimeter;
const B608_INNER_RACE = 12 * millimeter;      // inner race O.D.: the lip and flange stay inside/outside it
const SEAT_OVERSIZE = 0.25 * millimeter;      // light push fit in the boss (swervo snug: 0.15)
const SEAT_LIP = 1 * millimeter;              // lip on the outer face so the bearing can't be pushed out
const BOSS_WALL = 3 * millimeter;             // boss wall around the seat
const MOTOR_HOLE_NECK = 2.8 * millimeter;      // joins a screw hole to the motor hub's hole where they barely meet
const TEAR_TIP_ABOVE = 1.5 * millimeter;      // teardrop holes: point cut flat this far past the circle
const PRINT_OVERHANG = 35 * degree;           // steepest overhang drawn in, from horizontal (printer does 30)
const SLEEVE_OD = 7.9 * millimeter;           // slides into the 8 mm bore
const SLEEVE_HEX = 5.275 * millimeter;        // 5 mm hex + 0.275: slip fit, no torque to carry (0.15 was too tight in PLA, 0.4 too loose)
const SPACER_DIA = 11 * millimeter;           // sleeve's spacer part: smaller than the inner race O.D.
const SPACER_GAP = 0.25 * millimeter;         // end play: spacer stops this short of the pulley
const HD_HEX_DISC_PROUD = 6 * millimeter;     // HD Hex output disc stands this far off its face (swervo-module)

const M3_CLEARANCE = 3.4 * millimeter;
const INSERT_HOLE = 4.0 * millimeter;         // M3 x 5.7 heat-set insert (OD 4.6)
const INSERT_DEPTH = 7.0 * millimeter;

const MOUNT_HOLES_PER_END = 2;                // M3 holes through both skirts near each end
const MOUNT_HOLE_SPACING = 16 * millimeter;
const MOUNT_HOLE_INSET = 20 * millimeter;     // first hole, from shaft toward middle
const MOUNT_HOLE_HEIGHT = 6 * millimeter;     // above skirt bottom

const TIE_LENGTH = 20 * millimeter;           // along travel
const TIE_MAX_HEIGHT = 12 * millimeter;
const TIE_MIN_HEIGHT = 8 * millimeter;        // room for an insert with wall around it
const TIE_MAX_SPACING = 100 * millimeter;     // ties at least this often along the trough
const TIE_SIDE_GAP = 0.2 * millimeter;        // tie is this much short of each skirt
const TIE_BELT_GAP = 2 * millimeter;          // tie to the returning belt
const TIE_SCREW_SPACING = 10 * millimeter;    // two screws per side per tie

// ---------------- Motors ----------------
export enum MotorType
{
    annotation { "Name" : "Core Hex" }
    CORE_HEX,
    annotation { "Name" : "HD Hex (UltraPlanetary)" }
    HD_HEX,
    annotation { "Name" : "Servo" }
    SERVO,
    annotation { "Name" : "None (bearings both ends)" }
    NONE
}

// Face-mounted motors: M3 screws on a bolt circle around the output.
//   Core Hex: REV drawing. 6x M3 tapped on 16 mm circle, 5 mm hex bore,
//             ~12 mm output hub. Body 95.72 x 36.47 x 34.50.
//   HD Hex:   as in swervo-module. 6x M3 on 32 mm circle (on the flats of
//             the 38 mm hex gearbox), 22 mm output disc standing 6 mm proud.
const FACE_MOTORS = {
        MotorType.CORE_HEX : { "hubDia" : 13 * millimeter, "boltCircle" : 16 * millimeter,
                               "holeCount" : 6, "holeAngle" : 0 * degree },
        MotorType.HD_HEX : { "hubDia" : 24 * millimeter, "boltCircle" : 32 * millimeter,
                             "holeCount" : 6, "holeAngle" : 30 * degree }
    };

// Servo (as in swervo-module): body drops through a cutout in the skirt and
// its tabs screw to the outside; the body points toward the middle.
const SERVO_LENGTH = 40.7 * millimeter;
const SERVO_WIDTH = 19.7 * millimeter;
const SERVO_SHAFT_FROM_END = 10.2 * millimeter;
const SERVO_TAB_SPACING = 49.5 * millimeter;
const SERVO_TAB_ACROSS = 10 * millimeter;
const SERVO_CUTOUT_CLEARANCE = 0.3 * millimeter;  // per side
const SERVO_HORN_ABOVE_TABS = 19.1 * millimeter;  // horn top to the tabs' underside

// Exit end: hookshot. The lower flywheel's axle is right over the exit
// pulley's, a ball less the squeeze above the belt. A ramp with the trough's
// cross-section starts there and curves up around the lower wheel, which
// drives the ball along it; the upper wheel's axle is a ball less the squeeze
// from the lower one's, along a line FLYWHEEL_LINE_TO_GROUND above the
// ground once the trough is tilted up TROUGH_SLOPE. The ramp stops
// RAMP_STOP_BEFORE_NIP short of that line, to clear the upper wheel.
// The team's flywheel (from its STEP): TPU face 111.76 at the edges, concave to
// 106.68 in the middle where it holds the ball, 46.71 wide. PETG hub: a 21.5 x 4
// boss bolts to the gearbox output disc (3x M3 on its 16 mm circle); the other
// side has a 12 x 2.96 shoulder and an 8 x 4.01 pin that runs in a 608.
const FLYWHEEL_DIA = 106.68 * millimeter;     // at the middle of the face, where the ball touches
const FLYWHEEL_OD = 111.76 * millimeter;      // at the face's edges (looks only)
const FLYWHEEL_WIDTH = 46.71 * millimeter;
const FLY_BOSS_DIA = 21.5 * millimeter;
const FLY_BOSS_LEN = 4 * millimeter;
const FLY_SHOULDER_LEN = 2.96 * millimeter;   // 12 mm, bears on the 608's inner race
const FLY_PIN_DIA = 8 * millimeter;
const FLY_PIN_LEN = 4.01 * millimeter;
// HD Hex with a bare UltraPlanetary (REV drawing; swervo-module for the gearbox)
const GEARBOX_AF = 38 * millimeter;           // hexagon, bolts on its flats
const GEARBOX_CLEARANCE = 0.3 * millimeter;   // per side, in the pocket
const GEARBOX_LENGTH = 26.25 * millimeter;    // mounting face to the motor can (looks only)
const OUTPUT_DISC_HOLE = 24 * millimeter;     // clears the 22 mm turning output disc
const MOTOR_WEB = 3 * millimeter;             // plate left in front of the gearbox face
const CUP_WALL = 3 * millimeter;              // around the gearbox pocket, where it reaches into the channel
const FLYWHEEL_SQUEEZE = 3 * millimeter;      // ball squeezed this much against the ramp, and between the wheels
const TROUGH_SLOPE = 15 * degree;             // trough rises this much toward the exit, as mounted
const FLYWHEEL_LINE_TO_GROUND = 25 * degree;  // line from lower axle to upper axle, to the ground
const RAMP_STOP_BEFORE_NIP = 15 * degree;
const FLY_PLATE_T = 4 * millimeter;           // plate thickness outside the halves' side walls (same as them)
const FLY_PLATE_AROUND = 32 * millimeter;     // plate reaches at least this far around each flywheel axle
const FLY_PLATE_RAMP_COVER = 108 * millimeter; // plate covers out to this radius from the lower axle, under the ramp
const PLATE_WAIST = 8 * millimeter;           // top edge dips this much between the axles
// Soft edges: the plates' and halves' edges are rounded, and where parts of a plate meet
// (cups, ramp, rib, post) the corner is blended. Faces that go on the print bed stay sharp.
const SOFT_EDGE = 1.8 * millimeter;           // on 4 mm walls and plates
const BLEND = 4 * millimeter;                 // where parts of a plate meet
const FLARE_LIP_ROUND = 20 * millimeter;      // flare wall's top corner at the mouth (chamfered)
const FLARE_GUSSET_SLOPE = 35 * degree;       // underside of the flare's gusset, from the print bed
const TIE_HEAD_HOLE = 7 * millimeter;         // through the flare's gusset to a tie screw (M3 head 5.5)
// Trough to ramp: the ramp starts at the belt's top (so the ball has something under it as
// the belt drops away round the pulley), 1.8 mm above the trough's curve beside the belt.
// The trough stays low right to the end: the flywheel starts squeezing the ball about 23 mm
// before the axle, and the floor must stay clear of the squashed ball so the belt keeps
// driving it until the flywheel has it. The ramp's start gets a shallow lead-in instead,
// past the axle, where the flywheel is already squeezing the ball.
const RAMP_LEAD_IN = 8 * millimeter;          // along the ramp, past the exit axle
// Plate mounting: a row of M3 holes below the lower flywheel, on a line that's level with
// the ground once the trough is tilted up TROUGH_SLOPE, in plate that's there anyway. 16 mm
// apart, they line up with REV's C-channel (REV-41-1752: its hole pattern repeats every
// 16 mm) and take M3 T-nuts in 15 mm extrusion. The row stops before the ramp's side wall.
const PLATE_MOUNT_PITCH = 16 * millimeter;
const PLATE_MOUNT_BELOW_AXLE = 48 * millimeter; // the line, this far under the lower axle (clear of the gearbox)
const PLATE_MOUNT_EDGE = 8 * millimeter;      // first hole, from the plate's back edge
// Seam rib: under the ramp, along the seam between the two plates' halves of it, each
// half has a rib SEAM_RIB_HALF out from the seam and SEAM_RIB_DEPTH deep; through bolts
// across both ribs hold the plates together. It runs between these angles around the
// lower axle (from straight down), clear of the exit pulley and the upper wheel.
const SEAM_RIB_HALF = 20 * millimeter;        // where it meets the ramp
const SEAM_RIB_DEPTH = 16 * millimeter;        // deep enough for a nut driver's hole round each bolt
// The plates print outer face down, so the rib's far face would be a ceiling: it slopes
// instead, from the ramp in toward the seam, at this much from the print bed (Bambu's
// support threshold is 30). The bolts' heads and nylocks sit in counterbores cut down
// into the slope to flat seats SEAM_BOLT_SEAT from the seam: M3 x 25 with a nylock.
const SEAM_RIB_SLOPE = 35 * degree;
const SEAM_BOLT_SEAT = 9 * millimeter;
const SEAM_RIB_START = 15 * degree;
const SEAM_RIB_STOP_BEFORE_RAMP_END = 8 * degree;
const SEAM_BOLTS = 4;
const SEAM_BOLT_INSET = 6 * degree;           // first and last bolts, from the rib's ends
// Post under the upper wheel: each plate has half of it, reaching in to the seam, with
// one more M3 x 45 through both halves (same grip as the rib). The head goes in from
// plate A's side and the nylock from plate B's, each down a hole from outside the plate.
const FLY_POST_DIA = 18 * millimeter;
const FLY_POST_ANGLE = -120 * degree;         // this way round from the upper axle
const FLY_POST_RIM_GAP = 3 * millimeter;      // clear of the upper wheel's rim
// Every hole the kids reach a seam or post bolt through (counterbores in the rib, and
// through the plate or exit tab beyond) fits a 5.5 mm nut driver over the nylock or head:
// a small one's socket is about 8.5 mm round. Its 15.8 mm socket depth takes the bolt's
// end with lots to spare.
const NUT_DRIVER_HOLE = 10 * millimeter;
// Brace over the upper wheel, glued on with CA (added after the plates were printed): a bridge
// over the wheel's top, and at each end a slot that slides down over that plate's edge, with a
// lip on either face
const BRACE_FROM_GROUND = 90 * degree;        // straight up from the upper axle, as mounted
const BRACE_HALF_ANGLE = 25 * degree;         // it spans this far either way round the axle
const BRACE_WHEEL_GAP = 4 * millimeter;       // clear of the upper wheel's rim
const BRACE_T = 8 * millimeter;               // bridge thickness over the wheel (at its middle)
const BRACE_LIP = 3 * millimeter;             // lips on the plates' faces
const BRACE_IN = 25 * millimeter;             // lips reach in this close to the axle (the gearbox's corners are at 22.3)
const BRACE_FIT = 0.15 * millimeter;          // per side, slot to plate: a thin gap for the CA
// Cage over the conveyor, glued on with CA so an eager intake can't throw balls out: hoops
// standing on both wall tops, joined by three rails along a flat roof. Each hoop's roof
// clears a ball by the same gap the walls do; over the flare it widens with the walls.
// It prints upside down on the roof.
const CAGE_BAR = 4 * millimeter;              // hoops and rails, both ways
const CAGE_RAIL_WIDTH = 6 * millimeter;
const CAGE_SPACING = 55 * millimeter;         // most between hoops
const CAGE_PAD = 16 * millimeter;             // each foot, along the trough
const CAGE_LIP = 15 * millimeter;             // foot's lip down the wall's outside
const CAGE_LIP_T = 2 * millimeter;
const CAGE_FIT = 0.15 * millimeter;           // foot to wall: a thin gap for the CA
const CAGE_END_GAP = 3 * millimeter;          // clear of the flywheel plates
// Print layout: the H2D's area both nozzles reach (PLA from one, support from the other),
// the spacing of the outlines, and room round the edge
const PRINT_BED_X = 300 * millimeter;
const PRINT_BED_Y = 320 * millimeter;
const PRINT_BED_GAP = 50 * millimeter;
const PRINT_BED_MARGIN = 10 * millimeter;
const PRINT_PART_GAP = 8 * millimeter;
const SMALL_PRINTER = 256 * millimeter;        // the team's other printers: every part should fit one
const EXIT_TAB = 60 * millimeter;             // halves' side walls run this far past the exit axle, for the plates
const EXIT_TAB_TOP = 20 * millimeter;         // ...this high (the ramp's underside at the walls is above 23 mm)
const LAP_START = 24 * millimeter;            // plates lap down over the tab from here (clear of the exit end motor)
const LAP_SCREW_XS = [32 * millimeter, 52 * millimeter];  // tab screws, from the exit axle...
const LAP_SCREW_ABOVE_BOTTOM = 8 * millimeter; // ...this far above the skirt bottom (heads inside, nuts outside)
// Behind the exit axle the plates also lap down over the side walls (staying above the
// exit end motor), with two flat-head screws countersunk flush into the trough's curve
// (nuts outside): the ball rolls right over them.
const LAP_REAR_DEPTH = 22 * millimeter;       // plates hang this far below the side wall's top
const LAP_REAR_XS = [-26 * millimeter, -10 * millimeter];  // from the exit axle
const LAP_REAR_BELOW_TOP = 15 * millimeter;   // screws this far below the side wall's top
const M3_FLAT_HEAD = 6.6 * millimeter;        // flat-head clearance (head 6 mm, 90 deg)

// Intake flare
const FLARE_MOUTH_WIDTH = 6 * inch;           // inside, at the intake end
const FLARE_LENGTH = 3 * inch;                // flare runs this far in from the intake end
const FLARE_MOUTH_ROUND = 25 * millimeter;    // floor-to-wall corner fill at the mouth; it grows to the
                                              // trough's own curve where the flare starts

// COTS models (rough, for looks only)
const HEX_ACROSS_FLATS = 5 * millimeter;
const PULLEY_TOOTH_WIDTH = 10.1 * millimeter;     // REV drawing
const SHAFT_STICKOUT = 5 * millimeter;            // past the skirt at free ends
const CORE_HEX_SHAFT_INTO_MOTOR = 20 * millimeter; // Core Hex bore goes right through
const CORE_HEX_LENGTH = 95.72 * millimeter;       // REV drawing: body length...
const CORE_HEX_OUTPUT_FROM_END = 16.48 * millimeter; // ...and the output's distance from one end

// ---------------- Belts & pulleys ----------------
export enum BeltSize
{
    annotation { "Name" : "55 tooth (165 mm)" }
    T55,
    annotation { "Name" : "85 tooth (255 mm)" }
    T85,
    annotation { "Name" : "105 tooth (315 mm)" }
    T105,
    annotation { "Name" : "120 tooth (360 mm)" }
    T120,
    annotation { "Name" : "145 tooth (435 mm)" }
    T145,
    annotation { "Name" : "210 tooth (630 mm)" }
    T210,
    annotation { "Name" : "270 tooth (810 mm)" }
    T270
}

export enum PulleySize
{
    annotation { "Name" : "12 tooth" }
    P12,
    annotation { "Name" : "24 tooth" }
    P24,
    annotation { "Name" : "30 tooth" }
    P30,
    annotation { "Name" : "36 tooth" }
    P36,
    annotation { "Name" : "48 tooth" }
    P48,
    annotation { "Name" : "60 tooth" }
    P60
}

const BELT_TEETH = {
        BeltSize.T55 : 55, BeltSize.T85 : 85, BeltSize.T105 : 105, BeltSize.T120 : 120,
        BeltSize.T145 : 145, BeltSize.T210 : 210, BeltSize.T270 : 270
    };

// Flange O.D. from REV's GT2 3mm pulley drawing (REV-41-1669..1678). The
// 12 tooth pulley (REV-41-1668) isn't on it: about pitch dia + 4 mm, like
// the rest. Pitch diameter is worked out from the teeth (REV's table says
// 55.4 for 60T, but 60 x 3 / pi = 57.3, and the 61.3 flange agrees).
const PULLEYS = {
        PulleySize.P12 : { "teeth" : 12, "flangeOD" : 15.5 * millimeter },
        PulleySize.P24 : { "teeth" : 24, "flangeOD" : 26.9 * millimeter },
        PulleySize.P30 : { "teeth" : 30, "flangeOD" : 32.6 * millimeter },
        PulleySize.P36 : { "teeth" : 36, "flangeOD" : 38.4 * millimeter },
        PulleySize.P48 : { "teeth" : 48, "flangeOD" : 49.8 * millimeter },
        PulleySize.P60 : { "teeth" : 60, "flangeOD" : 61.3 * millimeter }
    };

annotation { "Feature Type Name" : "FTC Ball Conveyor Trough",
             "Feature Type Description" : "Two-piece semicircular pickleball trough for a REV GT2 3mm belt, with tie blocks" }
export const ftcConveyorTrough = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Belt", "Default" : BeltSize.T210 }
        definition.belt is BeltSize;

        annotation { "Name" : "Pulleys (both ends)", "Default" : PulleySize.P36 }
        definition.pulley is PulleySize;

        annotation { "Name" : "Motor", "Default" : MotorType.CORE_HEX }
        definition.motor is MotorType;

        if (definition.motor != MotorType.NONE)
        {
            annotation { "Name" : "Motor on other end" }
            definition.motorOtherEnd is boolean;

            annotation { "Name" : "Motor on other side" }
            definition.motorOtherSide is boolean;
        }

        annotation { "Name" : "Balls leave at the end without the motor" }
        definition.exitAwayFromMotor is boolean;

        annotation { "Name" : "Hookshot at the exit end (two flywheels on HD Hex motors)", "Default" : true }
        definition.ramp is boolean;

        annotation { "Name" : "Flare the intake end to 6 in", "Default" : true }
        definition.flare is boolean;

        annotation { "Name" : "Lay out for printing (printed parts only, in print orientation, on H2D beds)" }
        definition.printLayout is boolean;

        if (!definition.printLayout)
        {
            annotation { "Name" : "Add COTS components (pulleys, bearings, hex shafts; visual only)", "Default" : true }
            definition.cots is boolean;

            annotation { "Name" : "Placement mate connector (optional)",
                         "Filter" : BodyType.MATE_CONNECTOR, "MaxNumberOfPicks" : 1 }
            definition.placement is Query;
        }
    }
    {
        const g = computeGeometry(definition);
        // Each part gets its own id: Onshape needs ids under one parent to be made
        // back to back, and each part's cutting tools are made in between.
        var partQueries = [];
        var softFails = new box([]);   // rounds that Onshape couldn't make (they're skipped)

        // ------------------------------------------------------------------
        // Trough halves: same cutting tools, one block per side
        // ------------------------------------------------------------------
        for (var half in [{ "name" : "A", "side" : 1 }, { "name" : "B", "side" : -1 }])
        {
            // The half starts as bodyId's block and gains bossesId's bosses; whichever
            // id the merged body keeps, this query finds it.
            const bodyId = id + ("half" ~ half.name);
            const bossesId = id + ("bosses" ~ half.name);
            const halfQ = qUnion([qCreatedBy(bodyId, EntityType.BODY), qCreatedBy(bossesId, EntityType.BODY)]);
            partQueries = append(partQueries, halfQ);
            cornerBox(context, bodyId + "block", vector(g.xMin, 0 * meter, g.zBot), vector(g.xMax, half.side * g.halfW, g.zTop));
            if (definition.ramp)
            {
                // Clear out between the side walls from the exit pulley's axle to the end; the
                // flywheel plates' ramp takes over there
                cornerBox(context, bodyId + "exitOpen",
                    vector(g.exitSign * g.halfC, -g.R, g.zBot - g.e), vector(g.exitSign * (g.xEndOut + g.e), g.R, g.zTop + g.e));
                // Past the axle the side walls (the exit tab) stop below the ramp, and the plates
                // fill in above them: no ceiling inside the plates there when they print
                cornerBox(context, bodyId + "tabTop",
                    vector(g.exitSign * g.halfC, -g.halfW - g.e, EXIT_TAB_TOP), vector(g.exitSign * (g.xEndOut + g.e), g.halfW + g.e, g.zTop + g.e));
                opBoolean(context, bodyId + "exitCut", {
                            "tools" : qUnion([qCreatedBy(bodyId + "exitOpen", EntityType.BODY), qCreatedBy(bodyId + "tabTop", EntityType.BODY)]),
                            "targets" : qCreatedBy(bodyId + "block", EntityType.BODY),
                            "operationType" : BooleanOperationType.SUBTRACTION
                        });
            }
            if (definition.flare)
            {
                // Intake flare: clear everything above the floor line inside the flaring wall,
                // then add the flaring wall and the floor out to it
                const xs = g.intakeSign;
                const sd = half.side;
                const xJ = xs * (g.xEndIn - FLARE_LENGTH); // where the flare starts
                const xE = xs * g.xEndIn;                  // intake end
                const rM = FLARE_MOUTH_WIDTH / 2;
                const slope = (rM - g.R) / FLARE_LENGTH;
                const xEo = xs * (g.xEndIn + g.e);         // a little past the end, for clean cuts
                const rMo = rM + slope * g.e;
                prismZ(context, bodyId + "flareOpen", [
                            [xJ, 0 * meter], [xJ, sd * g.R], [xEo, sd * rMo], [xEo, 0 * meter]
                        ], 0 * meter, g.zTop + g.e);
                opBoolean(context, bodyId + "flareCut", {
                            "tools" : qCreatedBy(bodyId + "flareOpen", EntityType.BODY),
                            "targets" : qCreatedBy(bodyId + "block", EntityType.BODY),
                            "operationType" : BooleanOperationType.SUBTRACTION
                        });
                prismZ(context, bodyId + "flareWall", [
                            [xJ, sd * g.R], [xE, sd * rM], [xE, sd * (rM + WALL)], [xJ, sd * (g.R + WALL)]
                        ], -WALL, g.zTop);
                prismZ(context, bodyId + "flareFloor", [
                            [xJ, sd * (g.R - g.e)], [xE, sd * (g.R - g.e)], [xE, sd * (rM + g.e)], [xJ, sd * (g.R + g.e)]
                        ], -WALL, 0 * meter);
                // Gusset under the flare's overhang outside the skirt, its underside rising at
                // FLARE_GUSSET_SLOPE so the half prints standing on the skirt without supports there
                const gTop = -WALL;
                const yOut = rM + WALL;
                const gSketch = bodyId + "gussetSketch";
                const gs = newSketchOnPlane(context, gSketch, {
                            "sketchPlane" : plane(vector(min(xJ, xE), 0 * meter, 0 * meter), vector(1, 0, 0), vector(0, 1, 0)) });
                skPolyline(gs, "tri", { "points" : [
                                vector(sd * (g.halfW - g.e), gTop),
                                vector(sd * yOut, gTop),
                                vector(sd * (g.halfW - g.e), gTop - (yOut - g.halfW + g.e) * tan(FLARE_GUSSET_SLOPE)),
                                vector(sd * (g.halfW - g.e), gTop)] });
                skSolve(gs);
                opExtrude(context, bodyId + "gussetBar", {
                            "entities" : qSketchRegion(gSketch),
                            "direction" : vector(1, 0, 0),
                            "endBound" : BoundingType.BLIND,
                            "endDepth" : FLARE_LENGTH
                        });
                opDeleteBodies(context, bodyId + "deleteGussetSketch", { "entities" : qCreatedBy(gSketch, EntityType.BODY) });
                // ...trimmed to the flare wall's outside
                prismZ(context, bodyId + "gussetTrim", [
                            [xJ - xs * g.e, sd * (g.halfW - 2 * g.e)], [xJ - xs * g.e, sd * (g.R + WALL)],
                            [xE, sd * yOut], [xE, sd * (g.halfW - 2 * g.e)]
                        ], g.zBot, gTop + g.e);
                opBoolean(context, bodyId + "gusset", {
                            "tools" : qUnion([qCreatedBy(bodyId + "gussetTrim", EntityType.BODY),
                                        qCreatedBy(bodyId + "gussetBar", EntityType.BODY)]),
                            "operationType" : BooleanOperationType.INTERSECTION
                        });
                // Corner fill: lofted from the trough's quarter curve to a small round at the mouth
                const fillStart = bodyId + "fillStart";
                const fillEnd = bodyId + "fillEnd";
                flareFillProfile(context, fillStart, xJ, sd, g.R, g.R);
                flareFillProfile(context, fillEnd, xE, sd, rM, FLARE_MOUTH_ROUND);
                opLoft(context, bodyId + "fill", {
                            "profileSubqueries" : [qSketchRegion(fillStart), qSketchRegion(fillEnd)],
                            "bodyType" : ToolBodyType.SOLID
                        });
                opDeleteBodies(context, bodyId + "deleteFillSketches", {
                            "entities" : qUnion([qCreatedBy(fillStart, EntityType.BODY), qCreatedBy(fillEnd, EntityType.BODY)])
                        });
                opBoolean(context, bodyId + "flareJoin", {
                            "tools" : qCreatedBy(bodyId, EntityType.BODY),
                            "operationType" : BooleanOperationType.UNION
                        });
            }
            const toolId = id + ("tools" ~ half.name);
            makeTroughTools(context, toolId, g, definition);
            opBoolean(context, id + ("cut" ~ half.name), {
                        "tools" : qCreatedBy(toolId, EntityType.BODY),
                        "targets" : qCreatedBy(bodyId, EntityType.BODY),
                        "operationType" : BooleanOperationType.SUBTRACTION
                    });

            // Bearing bosses on this half's skirt: added after the main cuts (the cavity
            // under the floor would take them away), then the seats cut into them
            for (var bi = 0; bi < size(g.bearings); bi += 1)
            {
                const b = g.bearings[bi];
                if (b.side == half.side)
                {
                    // Standing on the intake mouth, the boss's underside comes to a point so
                    // it prints without support
                    tearY(context, bossesId + ("boss" ~ toString(bi)), b.x, b.z,
                        b.side * b.bossIn, b.side * (g.R + g.e), g.bossR, definition.flare ? g.intakeSign : 0, 2 * g.bossR);
                    // ...and on top, so the seat's own teardrop point fits inside it
                    if (definition.flare)
                    {
                        tearY(context, bossesId + ("bossTop" ~ toString(bi)), b.x, b.z,
                            b.side * b.bossIn, b.side * (g.R + g.e), g.bossR, g.exitSign, 2 * g.bossR);
                    }
                }
            }
            opBoolean(context, id + ("bossJoin" ~ half.name), {
                        "tools" : halfQ,
                        "operationType" : BooleanOperationType.UNION
                    });
            const seatToolId = id + ("seatTools" ~ half.name);
            makeSeatTools(context, seatToolId, g, definition);
            opBoolean(context, id + ("seatCut" ~ half.name), {
                        "tools" : qCreatedBy(seatToolId, EntityType.BODY),
                        "targets" : halfQ,
                        "operationType" : BooleanOperationType.SUBTRACTION
                    });
            // Soft edges, once all the cuts are made. The flare's top corner at the mouth
            // sweeps round, and the flare blends into the side wall and floor
            const softId = id + ("soft" ~ half.name);
            if (definition.flare)
            {
                const xMouth = g.intakeSign * g.xEndIn;
                // (a bevel at PRINT_OVERHANG, not a round: the mouth is the print bed, and a
                // round there would start out flat over thin air; cut with a wedge across the wall)
                const xs = g.intakeSign;
                const lip = FLARE_LIP_ROUND;
                prismY(context, softId + "flareLipTool", [
                            [xMouth + xs * g.e, g.zTop - lip - g.e], [xMouth + xs * g.e, g.zTop + g.e],
                            [xMouth - xs * (lip * tan(PRINT_OVERHANG) + g.e), g.zTop + g.e]
                        ], 0 * meter, half.side * (FLARE_MOUTH_WIDTH / 2 + WALL + 1 * millimeter));
                opBoolean(context, softId + "flareLip", {
                            "tools" : qCreatedBy(softId + "flareLipTool", EntityType.BODY),
                            "targets" : halfQ,
                            "operationType" : BooleanOperationType.SUBTRACTION
                        });
                softFillet(context, softId + "flareBlend", qCreatedBy(bodyId + "flareJoin", EntityType.EDGE),
                    BLEND, "half " ~ half.name ~ " flare blends", softFails);
            }
            if (definition.ramp)
            {
                // The ball rolls over the exit pulley's pocket onto the ramp: round over the
                // pocket's edges
                const pocketHalf = PULLEY_WIDTH / 2 + PULLEY_CLEARANCE;
                softFillet(context, softId + "pocket",
                    qUnion([qCoincidesWithPlane(qOwnedByBody(halfQ, EntityType.EDGE),
                                plane(vector(g.exitSign * (g.halfC - g.pulleyRoom), 0 * meter, 0 * meter), vector(1, 0, 0))),
                            qCoincidesWithPlane(qOwnedByBody(halfQ, EntityType.EDGE),
                                plane(vector(0 * meter, half.side * pocketHalf, 0 * meter), vector(0, 1, 0)))]),
                    SOFT_EDGE, "half " ~ half.name ~ " pulley pocket", softFails);
            }
            if (definition.flare)
            {
                // The V over the intake pulley's pocket: round its edges like the pocket's
                const pH = PULLEY_WIDTH / 2 + PULLEY_CLEARANCE;
                const xs = g.intakeSign;
                const x0 = xs * (g.halfC - g.pulleyRoom);
                const vD = pH * tan(PRINT_OVERHANG);
                softFillet(context, softId + "pocketV",
                    qUnion([qCoincidesWithPlane(qOwnedByBody(halfQ, EntityType.EDGE),
                                plane(vector(x0, pH, 0 * meter), normalize(vector(pH / meter, -xs * vD / meter, 0)))),
                            qCoincidesWithPlane(qOwnedByBody(halfQ, EntityType.EDGE),
                                plane(vector(x0, -pH, 0 * meter), normalize(vector(pH / meter, xs * vD / meter, 0))))]),
                    SOFT_EDGE, "half " ~ half.name ~ " intake pocket V", softFails);
            }
            // Round over the rim (both edges of the walls' tops) and the outer corners at the
            // ends; the skirt's bottom stays sharp
            softFillet(context, softId + "rim",
                qCoincidesWithPlane(qOwnedByBody(halfQ, EntityType.EDGE),
                    plane(vector(0 * meter, 0 * meter, g.zTop), vector(0, 0, 1))),
                SOFT_EDGE, "half " ~ half.name ~ " rim", softFails);
            // (not at the intake mouth: with the flare that's the print bed)
            var cornerEdges = qParallelEdges(qCoincidesWithPlane(qOwnedByBody(halfQ, EntityType.EDGE),
                    plane(vector(0 * meter, half.side * g.halfW, 0 * meter), vector(0, 1, 0))), vector(0, 0, 1));
            if (definition.flare)
            {
                cornerEdges = qSubtraction(cornerEdges, qCoincidesWithPlane(qOwnedByBody(halfQ, EntityType.EDGE),
                            plane(vector(g.intakeSign * g.xEndIn, 0 * meter, 0 * meter), vector(1, 0, 0))));
            }
            softFillet(context, softId + "corners", cornerEdges,
                SOFT_EDGE, "half " ~ half.name ~ " corners", softFails);
            setProperty(context, { "entities" : halfQ,
                        "propertyType" : PropertyType.NAME, "value" : "Trough half " ~ half.name });
        }

        // ------------------------------------------------------------------
        // Hookshot: flywheel plates, each with half of the ramp
        // ------------------------------------------------------------------
        if (definition.ramp)
        {
            for (var half in [{ "name" : "A", "side" : 1 }, { "name" : "B", "side" : -1 }])
            {
                const plateId = id + ("plate" ~ half.name);
                partQueries = append(partQueries, qCreatedBy(plateId, EntityType.BODY));
                const outline = flyPlateOutline(g);
                prismYRounded(context, plateId + "web", outline.points, outline.radii, half.side * g.R, half.side * g.plateOut);
                // Round over the web's edges on the inside (the top, as printed)
                softFillet(context, plateId + "webSoft",
                    qCoincidesWithPlane(qCreatedBy(plateId + "web", EntityType.EDGE),
                        plane(vector(0 * meter, half.side * g.R, 0 * meter), vector(0, 1, 0))),
                    SOFT_EDGE, "plate " ~ half.name ~ " edges", softFails);
                makeRamp(context, plateId + "ramp", g, half.side);
                makeSeamRib(context, plateId + "seamRib", g, half.side);
                throughY(context, plateId + "post", g.flyPost.x, g.flyPost.z, 0 * meter, half.side * (g.R + g.e), FLY_POST_DIA / 2);
                for (var a in g.flyAxles)
                {
                    if (half.side == g.flyMotorSide)
                    {
                        // Cup around the gearbox, its web the gearbox face's distance in
                        throughY(context, plateId + ("cup" ~ a.name), a.x, a.z,
                            half.side * g.flyWebIn, half.side * (g.R + g.e), g.flyCupR);
                    }
                    else
                    {
                        // Boss with the 608 for the hub's pin
                        throughY(context, plateId + ("boss" ~ a.name), a.x, a.z,
                            half.side * g.flyBearingIn, half.side * (g.R + g.e), g.bossR);
                    }
                }
                opBoolean(context, plateId + "join", {
                            "tools" : qCreatedBy(plateId, EntityType.BODY),
                            "operationType" : BooleanOperationType.UNION
                        });
                // Blend everywhere the cups or bosses, ramp, rib and post meet the web and each other
                softFillet(context, plateId + "blend", qCreatedBy(plateId + "join", EntityType.EDGE),
                    BLEND, "plate " ~ half.name ~ " blends", softFails);
                const plateToolId = id + ("plateTools" ~ half.name);
                makePlateTools(context, plateToolId, g, half.side);
                opBoolean(context, id + ("plateCut" ~ half.name), {
                            "tools" : qCreatedBy(plateToolId, EntityType.BODY),
                            "targets" : qCreatedBy(plateId, EntityType.BODY),
                            "operationType" : BooleanOperationType.SUBTRACTION
                        });
                // Ramp's end, where the ball leaves it for the upper wheel: rounded over
                const w = g.rampWrap;
                const softPlate = id + ("plateSoft" ~ half.name);
                // The pulley's slot in the ramp's start, where the ball rolls over it
                const pocketHalf = PULLEY_WIDTH / 2 + PULLEY_CLEARANCE;
                const plateEdges = qOwnedByBody(qCreatedBy(plateId, EntityType.BODY), EntityType.EDGE);
                softFillet(context, softPlate + "slot",
                    qUnion([qCoincidesWithPlane(plateEdges,
                                plane(vector(g.exitSign * (g.halfC + g.pulleyRoom), 0 * meter, 0 * meter), vector(1, 0, 0))),
                            qCoincidesWithPlane(plateEdges,
                                plane(vector(0 * meter, half.side * pocketHalf, 0 * meter), vector(0, 1, 0)))]),
                    SOFT_EDGE, "plate " ~ half.name ~ " pulley slot", softFails);
                softFillet(context, softPlate + "rampEnd",
                    qCoincidesWithPlane(qOwnedByBody(qCreatedBy(plateId, EntityType.BODY), EntityType.EDGE),
                        plane(vector(g.exitSign * g.halfC, 0 * meter, g.flyZ), vector(g.exitSign * cos(w), 0, sin(w)))),
                    SOFT_EDGE, "plate " ~ half.name ~ " ramp end", softFails);
                setProperty(context, { "entities" : qCreatedBy(plateId, EntityType.BODY),
                            "propertyType" : PropertyType.NAME, "value" : "Flywheel plate " ~ half.name });
            }
        }

        if (definition.ramp)
        {
            makeTopBrace(context, id + "topBrace", id + "topBraceTools", g);
            partQueries = append(partQueries, qCreatedBy(id + "topBrace", EntityType.BODY));
        }
        makeCage(context, id + "cage", id, g, definition);
        partQueries = append(partQueries, qCreatedBy(id + "cage", EntityType.BODY));

        // ------------------------------------------------------------------
        // Tie blocks, inside the belt loop under the floor
        // ------------------------------------------------------------------
        for (var i = 0; i < size(g.tieXs); i += 1)
        {
            const tieId = id + ("tie" ~ toString(i));
            partQueries = append(partQueries, qCreatedBy(tieId, EntityType.BODY));
            const xc = g.tieXs[i];
            fCuboid(context, tieId, {
                        "corner1" : vector(xc - TIE_LENGTH / 2, -g.R + TIE_SIDE_GAP, g.tieZBot),
                        "corner2" : vector(xc + TIE_LENGTH / 2, g.R - TIE_SIDE_GAP, g.floorBot)
                    });
            const holeId = id + ("tieHoles" ~ toString(i));
            for (var s in [-1, 1])
            {
                for (var k in [-1, 1])
                {
                    const hx = xc + k * TIE_SCREW_SPACING / 2;
                    fCylinder(context, holeId + ("h" ~ (s > 0 ? "P" : "N") ~ (k > 0 ? "P" : "N")), {
                                "bottomCenter" : vector(hx, s * (g.R + g.e), g.tieZMid),
                                "topCenter" : vector(hx, s * (g.R - TIE_SIDE_GAP - INSERT_DEPTH), g.tieZMid),
                                "radius" : INSERT_HOLE / 2
                            });
                }
            }
            opBoolean(context, id + ("tieCut" ~ toString(i)), {
                        "tools" : qCreatedBy(holeId, EntityType.BODY),
                        "targets" : qCreatedBy(tieId, EntityType.BODY),
                        "operationType" : BooleanOperationType.SUBTRACTION
                    });
            setProperty(context, { "entities" : qCreatedBy(tieId, EntityType.BODY),
                        "propertyType" : PropertyType.NAME, "value" : "Tie " ~ toString(i + 1) });
        }

        // ------------------------------------------------------------------
        // Printed hex sleeves: through each 608, then spacer to the pulley
        // ------------------------------------------------------------------
        const pulleyFace = g.pulleyFace;
        for (var bi = 0; bi < size(g.bearings); bi += 1)
        {
            const b = g.bearings[bi];
            const sleeveId = id + ("sleeve" ~ toString(bi));
            partQueries = append(partQueries, qCreatedBy(sleeveId, EntityType.BODY));
            throughY(context, sleeveId + "tube", b.x, b.z, b.side * b.seatOut, b.side * b.bossIn, SLEEVE_OD / 2);
            throughY(context, sleeveId + "spacer", b.x, b.z, b.side * b.bossIn, b.side * b.spacerEnd, SPACER_DIA / 2);
            opBoolean(context, sleeveId + "join", {
                        "tools" : qUnion([qCreatedBy(sleeveId + "tube", EntityType.BODY), qCreatedBy(sleeveId + "spacer", EntityType.BODY)]),
                        "operationType" : BooleanOperationType.UNION
                    });
            hexShaftY(context, sleeveId + "hex", b.x, b.z,
                b.side * (b.seatOut + g.e), b.side * (b.spacerEnd - g.e), SLEEVE_HEX);
            opBoolean(context, sleeveId + "bore", {
                        "tools" : qCreatedBy(sleeveId + "hex", EntityType.BODY),
                        "targets" : qSubtraction(qCreatedBy(sleeveId, EntityType.BODY), qCreatedBy(sleeveId + "hex", EntityType.BODY)),
                        "operationType" : BooleanOperationType.SUBTRACTION
                    });
            setProperty(context, { "entities" : qCreatedBy(sleeveId, EntityType.BODY),
                        "propertyType" : PropertyType.NAME, "value" : "Bearing sleeve " ~ toString(bi + 1) });
        }

        // Motor end: plain hex spacer from the skirt (or HD Hex output disc) to the pulley
        var motorSpacers = [];
        if (definition.motor == MotorType.CORE_HEX || definition.motor == MotorType.HD_HEX)
        {
            var start = g.R;
            if (definition.motor == MotorType.HD_HEX)
            {
                start = g.halfW - HD_HEX_DISC_PROUD;
            }
            motorSpacers = append(motorSpacers, { "name" : "Motor spacer", "x" : g.driveSign * g.halfC, "z" : g.zAxis,
                        "side" : g.motorSide, "start" : start, "end" : pulleyFace });
        }
        for (var si = 0; si < size(motorSpacers); si += 1)
        {
            const ms = motorSpacers[si];
            const spacerId = id + ("motorSpacer" ~ toString(si));
            partQueries = append(partQueries, qCreatedBy(spacerId, EntityType.BODY));
            throughY(context, spacerId + "body", ms.x, ms.z, ms.side * ms.start, ms.side * ms.end, SPACER_DIA / 2);
            hexShaftY(context, spacerId + "hex", ms.x, ms.z, ms.side * (ms.start + g.e), ms.side * (ms.end - g.e), SLEEVE_HEX);
            opBoolean(context, spacerId + "bore", {
                        "tools" : qCreatedBy(spacerId + "hex", EntityType.BODY),
                        "targets" : qCreatedBy(spacerId + "body", EntityType.BODY),
                        "operationType" : BooleanOperationType.SUBTRACTION
                    });
            setProperty(context, { "entities" : qCreatedBy(spacerId, EntityType.BODY),
                        "propertyType" : PropertyType.NAME, "value" : ms.name });
        }

        // ------------------------------------------------------------------
        // COTS components: rough pulleys and 5 mm hex shafts, for looks
        // ------------------------------------------------------------------
        var cotsNote = "";
        var layoutNote = "";
        // Every printed part should fit a 256 mm printer (Bambu X1 / P1 / A1) as well as the H2D
        var bigParts = [];
        for (var pq in partQueries)
        {
            for (var part in evaluateQuery(context, pq))
            {
                const bb = evBox3d(context, { "topology" : part, "tight" : true });
                const d = bb.maxCorner - bb.minCorner;
                if (max(max(d[0], d[1]), d[2]) > SMALL_PRINTER - 6 * millimeter)
                {
                    var nm = "a part";
                    try silent
                    {
                        nm = getProperty(context, { "entity" : part, "propertyType" : PropertyType.NAME });
                    }
                    bigParts = append(bigParts, nm);
                }
            }
        }
        if (size(bigParts) > 0)
        {
            reportFeatureWarning(context, id, "Too big for a 256 mm printer (H2D only): " ~ toString(bigParts) ~ ". A shorter belt helps.");
        }
        if (definition.cots == true && definition.printLayout != true)
        {
            const cotsId = id + "cots";
            partQueries = append(partQueries, qCreatedBy(cotsId, EntityType.BODY));
            const xDrive = g.driveSign * g.halfC;
            const xIdler = -g.driveSign * g.halfC;
            const side = g.motorSide;
            const teeth = PULLEYS[definition.pulley].teeth;

            for (var p in [{ "name" : "Idler", "x" : xIdler }, { "name" : "Drive", "x" : xDrive }])
            {
                const pid = cotsId + ("pulley" ~ p.name);
                roughPulley(context, pid, p.x, g.zAxis, g.pitchDia, g.flangeOD);
                setProperty(context, { "entities" : qCreatedBy(pid, EntityType.BODY),
                            "propertyType" : PropertyType.NAME,
                            "value" : "COTS: " ~ toString(teeth) ~ "T GT2 3mm pulley (" ~ p.name ~ ")" });
            }

            for (var bi = 0; bi < size(g.bearings); bi += 1)
            {
                const b = g.bearings[bi];
                const bid = cotsId + ("bearing" ~ toString(bi));
                throughY(context, bid + "ring", b.x, b.z, b.side * b.bossIn, b.side * b.seatOut, B608_OD / 2);
                throughY(context, bid + "bore", b.x, b.z, b.side * (b.bossIn - g.e), b.side * (b.seatOut + g.e), B608_ID / 2);
                opBoolean(context, bid + "cut", {
                            "tools" : qCreatedBy(bid + "bore", EntityType.BODY),
                            "targets" : qCreatedBy(bid + "ring", EntityType.BODY),
                            "operationType" : BooleanOperationType.SUBTRACTION
                        });
                setProperty(context, { "entities" : qCreatedBy(bid, EntityType.BODY),
                            "propertyType" : PropertyType.NAME, "value" : "COTS: 608 bearing" });
            }

            if (definition.ramp)
            {
                const ms = g.flyMotorSide;
                for (var a in g.flyAxles)
                {
                    // Rough flywheel: face (at its edge diameter), boss, shoulder and pin
                    const fid = cotsId + ("flywheel" ~ a.name);
                    const hw = FLYWHEEL_WIDTH / 2;
                    throughY(context, fid + "face", a.x, a.z, -hw, hw, FLYWHEEL_OD / 2);
                    throughY(context, fid + "boss", a.x, a.z, ms * hw, ms * (hw + FLY_BOSS_LEN), FLY_BOSS_DIA / 2);
                    throughY(context, fid + "shoulder", a.x, a.z, -ms * hw, -ms * (hw + FLY_SHOULDER_LEN), B608_INNER_RACE / 2);
                    throughY(context, fid + "pin", a.x, a.z, -ms * (hw + FLY_SHOULDER_LEN), -ms * (hw + FLY_SHOULDER_LEN + FLY_PIN_LEN), FLY_PIN_DIA / 2);
                    opBoolean(context, fid + "union", {
                                "tools" : qCreatedBy(fid, EntityType.BODY),
                                "operationType" : BooleanOperationType.UNION
                            });
                    setProperty(context, { "entities" : qCreatedBy(fid, EntityType.BODY),
                                "propertyType" : PropertyType.NAME, "value" : "Team flywheel (" ~ a.name ~ ", rough)" });
                    // Gearbox (bare UltraPlanetary) with its output disc
                    const gid = cotsId + ("gearbox" ~ a.name);
                    hexShaftY(context, gid + "hex", a.x, a.z, ms * g.flyFace, ms * (g.flyFace + GEARBOX_LENGTH), GEARBOX_AF);
                    throughY(context, gid + "disc", a.x, a.z, ms * (g.flyFace - HD_HEX_DISC_PROUD), ms * g.flyFace, 11 * millimeter);
                    opBoolean(context, gid + "union", {
                                "tools" : qCreatedBy(gid, EntityType.BODY),
                                "operationType" : BooleanOperationType.UNION
                            });
                    setProperty(context, { "entities" : qCreatedBy(gid, EntityType.BODY),
                                "propertyType" : PropertyType.NAME, "value" : "COTS: UltraPlanetary, no cartridges (" ~ a.name ~ "; motor can not shown)" });
                    const bid = cotsId + ("flyBearing" ~ a.name);
                    throughY(context, bid + "ring", a.x, a.z, -ms * g.flyBearingIn, -ms * g.flyBearingOut, B608_OD / 2);
                    throughY(context, bid + "bore", a.x, a.z, -ms * (g.flyBearingIn - g.e), -ms * (g.flyBearingOut + g.e), B608_ID / 2);
                    opBoolean(context, bid + "cut", {
                                "tools" : qCreatedBy(bid + "bore", EntityType.BODY),
                                "targets" : qCreatedBy(bid + "ring", EntityType.BODY),
                                "operationType" : BooleanOperationType.SUBTRACTION
                            });
                    setProperty(context, { "entities" : qCreatedBy(bid, EntityType.BODY),
                                "propertyType" : PropertyType.NAME, "value" : "COTS: 608 bearing" });
                }
            }

            // Idler shaft: through both bearings, a little past each boss
            const idlerEnd = g.halfW + SHAFT_STICKOUT;
            // Drive shaft: far end like the idler, motor end depends on the motor
            var motorEnd = idlerEnd;
            if (definition.motor == MotorType.CORE_HEX)
            {
                motorEnd = g.halfW + CORE_HEX_SHAFT_INTO_MOTOR;
            }
            else if (definition.motor == MotorType.HD_HEX)
            {
                motorEnd = g.halfW;   // into the gearbox's hex socket, which sits in the skirt
            }
            else if (definition.motor == MotorType.SERVO)
            {
                motorEnd = g.halfW - SERVO_HORN_ABOVE_TABS;   // meets the servo horn
            }

            const shafts = [{ "name" : "Idler", "x" : xIdler, "y0" : -idlerEnd, "y1" : idlerEnd },
                            { "name" : "Drive", "x" : xDrive, "y0" : -side * idlerEnd, "y1" : side * motorEnd }];
            for (var sh in shafts)
            {
                const sid = cotsId + ("shaft" ~ sh.name);
                hexShaftY(context, sid, sh.x, g.zAxis, sh.y0, sh.y1, HEX_ACROSS_FLATS);
                const len = roundToPrecision(abs(sh.y1 - sh.y0) / millimeter, 0);
                setProperty(context, { "entities" : qCreatedBy(sid, EntityType.BODY),
                            "propertyType" : PropertyType.NAME,
                            "value" : "COTS: 5mm hex shaft " ~ toString(len) ~ " mm (" ~ sh.name ~ ")" });
                cotsNote = cotsNote ~ ", " ~ sh.name ~ " shaft ~" ~ toString(len) ~ " mm";
            }
        }

        // ------------------------------------------------------------------
        // Optional placement on a mate connector
        // ------------------------------------------------------------------
        if (definition.printLayout == true)
        {
            const beds = layOutForPrinting(context, id, id + "layout", g, definition);
            layoutNote = ". Print layout: " ~ toString(beds) ~ " beds";
        }
        else if (definition.placement != undefined && size(evaluateQuery(context, definition.placement)) > 0)
        {
            const cs = evMateConnector(context, { "mateConnector" : definition.placement });
            opTransform(context, id + "place", {
                        "bodies" : qUnion(partQueries),
                        "transform" : toWorld(cs)
                    });
        }

        setVariable(context, "conveyorSkippedRounds", softFails[]);
        setVariable(context, "conveyorCenterDistance", g.centerDist);
        setVariable(context, "conveyorPulleyPitchDiameter", g.pitchDia);
        setVariable(context, "conveyorShaftHeight", g.zAxis);
        var flyNote = "";
        if (definition.ramp)
        {
            setVariable(context, "conveyorFlywheelAxleSpacing", g.flyGap);
            flyNote = ", flywheel axles " ~ toString(roundToPrecision(g.flyGap / millimeter, 1)) ~ " mm apart, 4 M3x16 screws, 4 M3x16 flat heads and 8 nylocks for the flywheel plates, " ~
                toString(size(g.seamBolts)) ~ " M3x25 screws and nylocks through the seam rib, 1 M3x45 and nylock through the post, " ~
                toString(size(g.plateMounts)) ~ " mount holes per plate (16 mm apart, level as mounted), " ~
                "2 more 608 bearings (plate A) and 12 M3 screws holding the gearboxes from inside, through the 3 mm web " ~
                "(length to suit the gearbox's thread depth); the brace over the upper wheel slides down over both plates' top edges " ~
                "and is glued there with CA";
        }
        flyNote = flyNote ~ "; the cage over the conveyor sits on both wall tops and is glued down the walls' outsides with CA";

        reportFeatureInfo(context, id,
            "Shaft center distance " ~ toString(roundToPrecision(g.centerDist / millimeter, 2)) ~ " mm, " ~
            "overall length " ~ toString(roundToPrecision((g.xMax - g.xMin) / millimeter, 1)) ~ " mm, " ~
            toString(size(g.tieXs)) ~ " ties (" ~ toString(4 * size(g.tieXs)) ~ " M3x10 screws, " ~
            toString(4 * size(g.tieXs)) ~ " heat-set inserts), " ~ toString(size(g.bearings)) ~ " 608 bearings in the trough" ~
            ((definition.motor == MotorType.CORE_HEX || definition.motor == MotorType.HD_HEX) ? ", 6 M3 screws for the motor through the 4 mm skirt" : "") ~
            flyNote ~ cotsNote ~
            (definition.ramp ? ". Assembly order: gearboxes into plate B (screws from inside), wheels onto them; bearings into " ~
                "the halves and plate A; bolt each plate to its half (lap screws, heads inside); ties, belt, " ~
                "shafts, sleeves and pulleys into half B, close with half A (wheel pins into plate A); " ~
                "tie screws, seam and post bolts last" : "") ~
            (size(softFails[]) > 0 ? ". Skipped rounds (sharp instead): " ~ toString(softFails[]) : "") ~ layoutNote);
    });

/** Print layout: each printed part turned to print the way the notes above say, set down on
 *  z = 0 and arranged on outlines of the printer's bed, in a row along X. With the hookshot
 *  that's two beds, each a plate and a half interlocking (bed 1 the mirror of bed 2), and
 *  the ties, sleeves and spacer in a column down the right of bed 1. Without it, one bed.
 *  Returns the number of beds. */
function layOutForPrinting(context is Context, id is Id, layoutId is Id, g is map, definition is map) returns number
{
    const m = PRINT_BED_MARGIN;
    const gap = PRINT_PART_GAP;
    const pitch = PRINT_BED_X + PRINT_BED_GAP;
    // down: which side goes on the bed: +1 / -1 for +Y / -Y (lying on that face), 0 as built.
    // stand: first turned this much about Y (a trough half standing on its intake mouth).
    // turn: then turned this much about Z. x, y: the part's corner on its bed; y "front" for
    // against the high-Y edge. Parts in the column stack down the right-hand edge.
    var items = [];
    // With the flare the halves stand on the intake mouth: the cavity under the floor, the
    // bore and the walls all run straight up, so nothing in them needs support
    const halvesDown = definition.flare ? [0, 0] : [1, -1];
    const halvesStand = definition.flare ? g.intakeSign * 90 * degree : undefined;
    const halfA = qUnion([qCreatedBy(id + "halfA", EntityType.BODY), qCreatedBy(id + "bossesA", EntityType.BODY)]);
    const halfB = qUnion([qCreatedBy(id + "halfB", EntityType.BODY), qCreatedBy(id + "bossesB", EntityType.BODY)]);
    var smallBed = 0;
    var beds = 1;
    if (definition.ramp)
    {
        // The A parts print as mirror images of the B parts, so bed 1 mirrors bed 2: a plate
        // and a half interlocking, plate at the back on bed 2 and at the front on bed 1
        items = append(items, { "q" : qCreatedBy(id + "plateA", EntityType.BODY), "down" : 1, "bed" : 0, "x" : m, "y" : "front" });
        items = append(items, { "q" : halfA, "down" : halvesDown[0], "stand" : halvesStand, "bed" : 0, "x" : m, "y" : m });
        items = append(items, { "q" : qCreatedBy(id + "plateB", EntityType.BODY), "down" : -1, "bed" : 1, "x" : m, "y" : m });
        items = append(items, { "q" : halfB, "down" : halvesDown[1], "stand" : halvesStand, "bed" : 1, "x" : m, "y" : "front" });
        // The glue-on brace: on its flat face, front right of bed 2, long way along X
        const bd = vector(g.exitSign * cos(BRACE_FROM_GROUND - TROUGH_SLOPE), 0, sin(BRACE_FROM_GROUND - TROUGH_SLOPE));
        items = append(items, { "q" : qCreatedBy(id + "topBrace", EntityType.BODY), "down" : 0,
                    "stand" : 180 * degree - atan2(bd[0], bd[2]), "turn" : 90 * degree, "bed" : 1, "x" : "right", "y" : "front" });
        beds = 2;
    }
    else
    {
        items = append(items, { "q" : halfA, "down" : halvesDown[0], "stand" : halvesStand, "bed" : 0, "x" : m, "y" : m });
        items = append(items, { "q" : halfB, "down" : halvesDown[1], "stand" : halvesStand, "bed" : 0, "x" : m, "y" : m + 2 * FLARE_MOUTH_WIDTH / 2 + 2 * gap });
    }
    // The glue-on cage, upside down on its roof, on a bed of its own
    items = append(items, { "q" : qCreatedBy(id + "cage", EntityType.BODY), "down" : 0, "stand" : 180 * degree,
                "bed" : beds, "x" : m, "y" : m });
    beds += 1;
    // A column down the right of bed 1: the ties as built, then the sleeves and spacer
    // standing on the wide (spacer) end, which faces the trough's middle
    for (var i = 0; i < size(g.tieXs); i += 1)
    {
        items = append(items, { "q" : qCreatedBy(id + ("tie" ~ toString(i)), EntityType.BODY), "down" : 0,
                    "bed" : smallBed, "col" : true });
    }
    for (var bi = 0; bi < size(g.bearings); bi += 1)
    {
        items = append(items, { "q" : qCreatedBy(id + ("sleeve" ~ toString(bi)), EntityType.BODY),
                    "down" : -g.bearings[bi].side, "bed" : smallBed, "col" : true });
    }
    if (definition.motor == MotorType.CORE_HEX || definition.motor == MotorType.HD_HEX)
    {
        items = append(items, { "q" : qCreatedBy(id + "motorSpacer0", EntityType.BODY), "down" : -g.motorSide,
                    "bed" : smallBed, "col" : true });
    }
    const xAxis = line(vector(0, 0, 0) * meter, vector(1, 0, 0));
    const zAxis = line(vector(0, 0, 0) * meter, vector(0, 0, 1));
    var colY = m;
    for (var j = 0; j < size(items); j += 1)
    {
        const it = items[j];
        if (size(evaluateQuery(context, it.q)) == 0)
        {
            continue;
        }
        if (it.stand != undefined)
        {
            opTransform(context, layoutId + ("stand" ~ toString(j)), {
                        "bodies" : it.q,
                        "transform" : rotationAround(line(vector(0, 0, 0) * meter, vector(0, 1, 0)), it.stand)
                    });
        }
        if (it.down != 0)
        {
            opTransform(context, layoutId + ("turn" ~ toString(j)), {
                        "bodies" : it.q,
                        "transform" : rotationAround(xAxis, it.down > 0 ? -90 * degree : 90 * degree)
                    });
        }
        if (it.turn != undefined)
        {
            opTransform(context, layoutId + ("spin" ~ toString(j)), {
                        "bodies" : it.q,
                        "transform" : rotationAround(zAxis, it.turn)
                    });
        }
        const bb = evBox3d(context, { "topology" : it.q, "tight" : true });
        const w = bb.maxCorner[0] - bb.minCorner[0];
        const h = bb.maxCorner[1] - bb.minCorner[1];
        var x = it.x;
        var y = it.y;
        if (it.col == true)
        {
            x = PRINT_BED_X - m - w;
            y = colY;
            colY += h + gap;
        }
        if (x == "right")
        {
            x = PRINT_BED_X - m - w;
        }
        if (y == "front")
        {
            y = PRINT_BED_Y - m - h;
        }
        opTransform(context, layoutId + ("move" ~ toString(j)), {
                    "bodies" : it.q,
                    "transform" : transform(vector(it.bed * pitch + x, y, 0 * meter) - bb.minCorner)
                });
    }
    // Bed outlines
    const sketch = newSketchOnPlane(context, layoutId + "beds", {
                "sketchPlane" : plane(vector(0, 0, 0) * meter, vector(0, 0, 1), vector(1, 0, 0)) });
    for (var b = 0; b < beds; b += 1)
    {
        skRectangle(sketch, "bed" ~ toString(b), { "firstCorner" : vector(b * pitch, 0 * meter),
                    "secondCorner" : vector(b * pitch + PRINT_BED_X, PRINT_BED_Y) });
    }
    skSolve(sketch);
    return beds;
}

/** All the sizes and positions, worked out once from the dialog. */
function computeGeometry(definition is map) returns map
{
    const beltTeeth = BELT_TEETH[definition.belt];
    const pulley = PULLEYS[definition.pulley];
    const pulleyTeeth = pulley.teeth;

    const pitchDia = pulleyTeeth * GT2_PITCH / PI;
    const flangeR = pulley.flangeOD / 2;
    const centerDist = GT2_PITCH * (beltTeeth - pulleyTeeth) / 2;

    if (centerDist < 2 * flangeR + 10 * millimeter)
    {
        throw regenError("This belt is too short for this pulley size. Pick a longer belt or a smaller pulley.",
            ["belt", "pulley"]);
    }

    const halfC = centerDist / 2;
    const R = BALL_DIAMETER / 2 + BALL_CLEARANCE;
    const t = WALL;
    const bossR = B608_OD / 2 + BOSS_WALL;

    // Belt rides in a groove on the floor; floor is WALL thick under the curve's low point.
    const grooveZ = -(1 - BELT_ABOVE_FRACTION) * BELT_THICKNESS;
    const floorBot = -t;
    const beltBackZ = grooveZ + BELT_THICKNESS;
    const zAxis = beltBackZ - (pitchDia / 2 + BELT_BACK_OFFSET);
    const pulleyRoom = flangeR + PULLEY_CLEARANCE;
    const zBot = min(zAxis - max(pulleyRoom, bossR + 1 * millimeter), floorBot - 5 * millimeter);
    const endExt = max(pulleyRoom, bossR + 1 * millimeter);
    const xEndIn = halfC + endExt;                                   // intake end
    const xEndOut = halfC + (definition.ramp ? EXIT_TAB : endExt);   // exit end: a tab for the flywheel plates

    // Ties: under the floor, above the returning belt's teeth
    const returnTopZ = zAxis - pitchDia / 2 + 1 * millimeter;
    const tieHeight = min(TIE_MAX_HEIGHT, floorBot - returnTopZ - TIE_BELT_GAP);
    if (tieHeight < TIE_MIN_HEIGHT)
    {
        throw regenError("These pulleys are too small to fit tie blocks inside the belt. Pick bigger pulleys.", ["pulley"]);
    }
    const tieZBot = floorBot - tieHeight;

    const hasMotor = definition.motor != MotorType.NONE;
    const driveSign = (hasMotor && definition.motorOtherEnd) ? -1 : 1;
    const exitSign = definition.exitAwayFromMotor ? -driveSign : driveSign;
    const motorSide = (hasMotor && definition.motorOtherSide) ? -1 : 1;

    // Keep ties clear of the pulleys, and of the motor body at the drive end (it lies along
    // the side wall, pointing in toward the middle, over the tie screws)
    const pulleyInset = pulleyRoom + 5 * millimeter + TIE_LENGTH / 2;
    var driveInset = pulleyInset;
    if (definition.motor == MotorType.SERVO)
    {
        // past the far tab screw (tab ends ~4 mm beyond it), plus room for a screw head
        driveInset = max(driveInset, SERVO_LENGTH / 2 - SERVO_SHAFT_FROM_END + SERVO_TAB_SPACING / 2
                    + 8 * millimeter + TIE_LENGTH / 2);
    }
    if (definition.motor == MotorType.CORE_HEX)
    {
        // past the body's far end, plus room for a screw head
        driveInset = max(driveInset, CORE_HEX_LENGTH - CORE_HEX_OUTPUT_FROM_END + 8 * millimeter + TIE_LENGTH / 2);
    }
    const xLo = -halfC + (driveSign > 0 ? pulleyInset : driveInset);
    const xHi = halfC - (driveSign > 0 ? driveInset : pulleyInset);
    var tieXs = [];
    if (xHi <= xLo)
    {
        // Room for only one tie, between the idler pulley and the motor body: it has to
        // stay clear of both pulleys' pockets
        const xTie = (xLo + xHi) / 2;
        if (abs(xTie) + TIE_LENGTH / 2 > halfC - pulleyRoom)
        {
            throw regenError("This belt is too short to fit a tie between the pulleys and past the motor. Pick a longer belt.", ["belt"]);
        }
        tieXs = [xTie];
    }
    else
    {
        const n = max(2, ceil((xHi - xLo) / TIE_MAX_SPACING) + 1);
        for (var i = 0; i < n; i += 1)
        {
            tieXs = append(tieXs, xLo + (xHi - xLo) * i / (n - 1));
        }
    }

    // 608 bearings: every shaft end but the motor's. Each sits from just inside the
    // skirt's outer face (behind a thin lip) in to the boss face, inside the trough.
    const xDrive = driveSign * halfC;
    const xIdler = -driveSign * halfC;
    // Each bearing: outer face of the wall it sits in, lip, then the bearing; bossIn is its inner face.
    const pulleyFace = PULLEY_WIDTH / 2 + SPACER_GAP;
    const halfW = R + t;
    var bearings = [troughBearing(xIdler, zAxis, 1, pulleyFace, halfW),
                    troughBearing(xIdler, zAxis, -1, pulleyFace, halfW),
                    troughBearing(xDrive, zAxis, -motorSide, pulleyFace, halfW)];
    if (!hasMotor)
    {
        bearings = append(bearings, troughBearing(xDrive, zAxis, motorSide, pulleyFace, halfW));
    }

    // Hookshot. The ramp's surface (at the middle) is concentric with the lower flywheel,
    // a ball less the squeeze away from it, and starts at belt height right over the exit
    // pulley. The upper flywheel is the same distance plus a wheel radius further on, along
    // a line tilted (to the trough) the ground angle less the trough's slope.
    const rampR = FLYWHEEL_DIA / 2 + BALL_DIAMETER - FLYWHEEL_SQUEEZE;
    const flyZ = beltBackZ + rampR;
    const flyLineAngle = FLYWHEEL_LINE_TO_GROUND - TROUGH_SLOPE;
    const flyGap = FLYWHEEL_DIA + BALL_DIAMETER - FLYWHEEL_SQUEEZE;
    const xLow = exitSign * halfC;
    const flyAxles = [{ "name" : "lower", "x" : xLow, "z" : flyZ },
                      { "name" : "upper", "x" : xLow + exitSign * flyGap * cos(flyLineAngle), "z" : flyZ + flyGap * sin(flyLineAngle) }];
    const flyMotorSide = -motorSide;          // flywheel motors away from the conveyor's motor
    const plateOut = halfW + FLY_PLATE_T;
    // Wheel centered on the ball: gearbox face, output disc, hub boss, then the wheel;
    // on the other side, its shoulder against the 608 and the pin in it
    const flyFace = FLYWHEEL_WIDTH / 2 + FLY_BOSS_LEN + HD_HEX_DISC_PROUD;
    const flyBearingIn = FLYWHEEL_WIDTH / 2 + FLY_SHOULDER_LEN + SPACER_GAP;
    var lapScrews = [];
    var seamBolts = [];
    var flyPost = {};
    var plateMounts = [];
    if (definition.ramp)
    {
        // Seam rib through bolts: radially in the middle of the rib, spread along it
        const rBolt = rampR + WALL + SEAM_RIB_DEPTH / 2;
        const a0 = SEAM_RIB_START + SEAM_BOLT_INSET;
        const a1 = 90 * degree + flyLineAngle - RAMP_STOP_BEFORE_NIP - SEAM_RIB_STOP_BEFORE_RAMP_END - SEAM_BOLT_INSET;
        for (var k = 0; k < SEAM_BOLTS; k += 1)
        {
            const a = a0 + (a1 - a0) * k / (SEAM_BOLTS - 1);
            seamBolts = append(seamBolts, { "x" : xLow + exitSign * rBolt * sin(a), "z" : flyZ - rBolt * cos(a) });
        }
        const rPost = FLYWHEEL_OD / 2 + FLY_POST_RIM_GAP + FLY_POST_DIA / 2;
        const uPost = flyGap * cos(flyLineAngle) + rPost * cos(FLY_POST_ANGLE);
        const vPost = flyGap * sin(flyLineAngle) + rPost * sin(FLY_POST_ANGLE);
        flyPost = { "u" : uPost, "v" : vPost, "x" : xLow + exitSign * uPost, "z" : flyZ + vPost };
        // Mount holes: level line under the lower axle, from the plate's back edge until the
        // ramp's side wall (inside rampR - R from the axle) would get in the way
        const tilt = TROUGH_SLOPE;
        var u = -FLY_PLATE_AROUND / cos(22.5 * degree) + PLATE_MOUNT_EDGE;
        while (true)
        {
            const v = -PLATE_MOUNT_BELOW_AXLE - u * tan(tilt);
            if (sqrt(u ^ 2 + v ^ 2) > rampR - R - 3 * millimeter)
            {
                break;
            }
            plateMounts = append(plateMounts, { "x" : xLow + exitSign * u, "z" : flyZ + v });
            u += PLATE_MOUNT_PITCH * cos(tilt);
        }
        // Plate to half: M3 and a nut through the exit tab and the plate's lap...
        for (var lx in LAP_SCREW_XS)
        {
            lapScrews = append(lapScrews, { "x" : exitSign * (halfC + lx), "z" : zBot + LAP_SCREW_ABOVE_BOTTOM, "flush" : false });
        }
        // ...and flat heads through the side wall, behind the exit axle
        for (var lx in LAP_REAR_XS)
        {
            lapScrews = append(lapScrews, { "x" : exitSign * (halfC + lx), "z" : R - LAP_REAR_BELOW_TOP, "flush" : true });
        }
    }

    return {
            "bossR" : bossR, "bearings" : bearings,
            "pitchDia" : pitchDia, "flangeOD" : pulley.flangeOD, "centerDist" : centerDist, "halfC" : halfC,
            "R" : R, "t" : t, "halfW" : halfW, "zTop" : R, "zBot" : zBot,
            "xMin" : exitSign > 0 ? -xEndIn : -xEndOut, "xMax" : exitSign > 0 ? xEndOut : xEndIn,
            "xEndIn" : xEndIn, "xEndOut" : xEndOut,
            "exitSign" : exitSign, "pulleyFace" : pulleyFace,
            "rampZ0" : beltBackZ, "rampR" : rampR, "flyZ" : flyZ,
            "rampWrap" : 90 * degree + flyLineAngle - RAMP_STOP_BEFORE_NIP,
            "flyLineAngle" : flyLineAngle, "flyGap" : flyGap, "flyAxles" : flyAxles,
            "flyMotorSide" : flyMotorSide, "plateOut" : plateOut,
            "flyFace" : flyFace, "flyWebIn" : flyFace - MOTOR_WEB,
            "flyCupR" : (GEARBOX_AF / 2 + GEARBOX_CLEARANCE) / cos(30 * degree) + CUP_WALL,
            "flyBearingIn" : flyBearingIn, "flyBearingOut" : flyBearingIn + B608_W,
            "lapScrews" : lapScrews, "seamBolts" : seamBolts, "flyPost" : flyPost, "plateMounts" : plateMounts,
            "intakeSign" : -exitSign,
            "grooveZ" : grooveZ, "floorBot" : floorBot, "zAxis" : zAxis,
            "pulleyRoom" : pulleyRoom,
            "driveSign" : driveSign, "motorSide" : motorSide,
            "tieXs" : tieXs, "tieZBot" : tieZBot, "tieZMid" : (tieZBot + floorBot) / 2,
            "e" : 1 * millimeter
        };
}

/** Every cut in a trough half. Made once per half: the boolean uses them up. */
function makeTroughTools(context is Context, tid is Id, g is map, definition is map)
{
    const e = g.e;
    const R = g.R;
    const halfC = g.halfC;

    // Ball trough
    // (it stops where the intake flare starts, so it leaves the flare's corner fill alone)
    var boreLo = g.xMin - e;
    var boreHi = g.xMax + e;
    if (definition.flare)
    {
        if (g.intakeSign > 0)
        {
            boreHi = g.xEndIn - FLARE_LENGTH;
        }
        else
        {
            boreLo = -(g.xEndIn - FLARE_LENGTH);
        }
    }
    fCylinder(context, tid + "bore", {
                "bottomCenter" : vector(boreLo, 0 * meter, R),
                "topCenter" : vector(boreHi, 0 * meter, R),
                "radius" : R
            });

    // Cavity under the floor for pulleys, ties and the belt return
    fCuboid(context, tid + "cavity", {
                "corner1" : vector(g.xMin - e, -R, g.zBot - e),
                "corner2" : vector(g.xMax + e, R, g.floorBot)
            });

    // Belt groove along the top of the floor
    const grooveHalf = BELT_WIDTH / 2 + GROOVE_CLEARANCE;
    fCuboid(context, tid + "groove", {
                "corner1" : vector(-halfC, -grooveHalf, g.grooveZ),
                "corner2" : vector(halfC, grooveHalf, R)
            });

    // Pulley pockets, open out the ends so balls leave over the pulley
    const pocketHalf = PULLEY_WIDTH / 2 + PULLEY_CLEARANCE;
    fCuboid(context, tid + "pocketPos", {
                "corner1" : vector(halfC - g.pulleyRoom, -pocketHalf, g.zBot - e),
                "corner2" : vector(g.xMax + e, pocketHalf, R)
            });
    fCuboid(context, tid + "pocketNeg", {
                "corner1" : vector(g.xMin - e, -pocketHalf, g.zBot - e),
                "corner2" : vector(-halfC + g.pulleyRoom, pocketHalf, R)
            });

    // Chamfer the floor edge at each end of the groove so the belt teeth ease on and off
    const c = GROOVE_END_CHAMFER;
    // Standing on the intake mouth, the floor over the intake end's pulley pocket would start
    // as a flat ceiling: end it in a V instead, growing in from each side of the pocket at
    // PRINT_OVERHANG
    // (the V starts right at the pocket's sides, so its slopes carry straight on from them,
    // and its edges are rounded like the pocket's so the rounds run on up without a step)
    const pocketHalfV = PULLEY_WIDTH / 2 + PULLEY_CLEARANCE;
    const vDepth = definition.flare ? pocketHalfV * tan(PRINT_OVERHANG) : 0 * meter;
    if (definition.flare)
    {
        const xs = g.intakeSign;
        const x0 = xs * (halfC - g.pulleyRoom);   // the intake pocket's wall
        prismZ(context, tid + "pocketV", [
                    [x0 + xs * 5 * millimeter, pocketHalfV], [x0, pocketHalfV], [x0 - xs * vDepth, 0 * meter], [x0, -pocketHalfV], [x0 + xs * 5 * millimeter, -pocketHalfV]
                ], g.zBot - e, R);
    }
    for (var s in [-1, 1])
    {
        // (the V's rounded edges already ease the belt on at the intake end; a straight
        // chamfer across its point would only leave a slot and a sliver)
        if (definition.flare && s == g.intakeSign)
            continue;
        const xe = s * (halfC - g.pulleyRoom);   // pocket wall (at the groove)
        prismY(context, tid + ("grooveChamfer" ~ (s > 0 ? "P" : "N")), [
                    [xe - s * (c + e), g.grooveZ + e],
                    [xe + s * e, g.grooveZ + e],
                    [xe + s * e, g.grooveZ - c - e]
                ], -grooveHalf, grooveHalf);
    }

    // Shafts
    const xDrive = g.driveSign * halfC;
    const xIdler = -g.driveSign * halfC;
    const side = g.motorSide;

    const yIn = side * (R - e);
    const yOut = side * (g.halfW + e);
    // Standing on the intake mouth (with the flare), holes across the skirts print as
    // teardrops pointing to the exit end
    const up = definition.flare ? g.exitSign : 0;
    const tipMax = TEAR_TIP_ABOVE;
    if (definition.motor == MotorType.SERVO)
    {
        // Body runs from the shaft toward the middle of the trough
        const xc = xDrive - g.driveSign * (SERVO_LENGTH / 2 - SERVO_SHAFT_FROM_END);
        const hl = SERVO_LENGTH / 2 + SERVO_CUTOUT_CLEARANCE;
        const hw = SERVO_WIDTH / 2 + SERVO_CUTOUT_CLEARANCE;
        cornerBox(context, tid + "servoCutout", vector(xc - hl, yIn, g.zAxis - hw), vector(xc + hl, yOut, g.zAxis + hw));
        for (var sx in [-1, 1])
        {
            for (var sz in [-1, 1])
            {
                throughY(context, tid + ("servoHole" ~ (sx > 0 ? "P" : "N") ~ (sz > 0 ? "P" : "N")),
                    xc + sx * SERVO_TAB_SPACING / 2, g.zAxis + sz * SERVO_TAB_ACROSS / 2, yIn, yOut, M3_CLEARANCE / 2);
            }
        }
    }
    else if (definition.motor != MotorType.NONE)
    {
        const m = FACE_MOTORS[definition.motor];
        tearY(context, tid + "driveNear", xDrive, g.zAxis, 0 * meter, yOut, m.hubDia / 2, up, m.hubDia / 2 + tipMax);
        for (var i = 0; i < m.holeCount; i += 1)
        {
            const a = m.holeAngle + i * (360 * degree) / m.holeCount;
            tearY(context, tid + ("motorHole" ~ toString(i)),
                xDrive + m.boltCircle / 2 * cos(a), g.zAxis + m.boltCircle / 2 * sin(a), yIn, yOut, M3_CLEARANCE / 2, up, M3_CLEARANCE / 2 + tipMax);
            // Where a screw hole only just breaks into the hub's hole (the Core Hex: 0.2 mm),
            // the two leave needle-thin slivers between them, thinner than a printed line,
            // that a slicer reads as loose islands to support. A neck narrower than the
            // screw hole joins them instead.
            if (m.boltCircle / 2 - M3_CLEARANCE / 2 < m.hubDia / 2 + 1 * millimeter)
            {
                // (flared 6 deg for the holes above the hub and tapered 6 deg for those below,
                // so the side that faces down is never right at 30 deg)
                const w0 = MOTOR_HOLE_NECK / 2;
                const r0 = m.hubDia / 2 - 0.5 * millimeter;
                const r1 = m.boltCircle / 2 - 0.3 * millimeter;
                const flare = (up * cos(a) >= 0) ? 1 : -1;
                const w1 = w0 + flare * (r1 - r0) * tan(6 * degree);
                const ca = cos(a);
                const sa = sin(a);
                prismY(context, tid + ("motorNeck" ~ toString(i)), [
                            [xDrive + r0 * ca - w0 * sa, g.zAxis + r0 * sa + w0 * ca],
                            [xDrive + r1 * ca - w1 * sa, g.zAxis + r1 * sa + w1 * ca],
                            [xDrive + r1 * ca + w1 * sa, g.zAxis + r1 * sa - w1 * ca],
                            [xDrive + r0 * ca + w0 * sa, g.zAxis + r0 * sa - w0 * ca]
                        ], yIn, yOut);
            }
        }
        // Screw holes beside the hub and above it each peak on their own, so the wall
        // between them and the hub's point hangs from a notch: a slicer starts that in
        // mid-air and supports it. One roof at the print overhang over all of them
        // (through each such hole's point) takes the notches out; the screw heads
        // still bear all round below it.
        if (up != 0 && m.boltCircle / 2 - M3_CLEARANCE / 2 < m.hubDia / 2 + 1 * millimeter)
        {
            const rr = M3_CLEARANCE / 2;
            const tipUp = rr / cos(PRINT_OVERHANG);
            var hG = 0 * meter;
            for (var i = 0; i < m.holeCount; i += 1)
            {
                const a = m.holeAngle + i * (360 * degree) / m.holeCount;
                const u = up * m.boltCircle / 2 * cos(a);
                const sv = m.boltCircle / 2 * sin(a);
                if (u > 0.01 * millimeter && abs(sv) > 0.01 * millimeter)
                    hG = max(hG, u + tipUp + abs(sv) * tan(PRINT_OVERHANG));
            }
            for (var i = 0; i < m.holeCount; i += 1)
            {
                const a = m.holeAngle + i * (360 * degree) / m.holeCount;
                const u = up * m.boltCircle / 2 * cos(a);
                const sv = m.boltCircle / 2 * sin(a);
                if (u > 0.01 * millimeter && abs(sv) > 0.01 * millimeter)
                {
                    prismY(context, tid + ("motorRoof" ~ toString(i)), [
                                [xDrive, g.zAxis],
                                [xDrive + up * u, g.zAxis + sv],
                                [xDrive + up * (u + tipUp), g.zAxis + sv],
                                [xDrive + up * hG, g.zAxis]
                            ], yIn, yOut);
                }
            }
        }
    }

    // Mounting holes near each end, through both skirts
    const mountZ = g.zBot + MOUNT_HOLE_HEIGHT;
    for (var s in [-1, 1])
    {
        for (var k = 0; k < MOUNT_HOLES_PER_END; k += 1)
        {
            var inset = MOUNT_HOLE_INSET;
            if (definition.motor == MotorType.CORE_HEX && s == g.driveSign)
            {
                inset = CORE_HEX_LENGTH - CORE_HEX_OUTPUT_FROM_END + 6 * millimeter;   // past the motor body
            }
            const hx = s * (halfC - inset - k * MOUNT_HOLE_SPACING);
            tearY(context, tid + ("mount" ~ (s > 0 ? "P" : "N") ~ toString(k)), hx, mountZ, -g.halfW - e, g.halfW + e, M3_CLEARANCE / 2, up, M3_CLEARANCE / 2 + tipMax);
        }
    }

    // Tie screws: through each skirt into the ties' inserts
    for (var i = 0; i < size(g.tieXs); i += 1)
    {
        for (var k in [-1, 1])
        {
            const hx = g.tieXs[i] + k * TIE_SCREW_SPACING / 2;
            tearY(context, tid + ("tieScrew" ~ toString(i) ~ (k > 0 ? "P" : "N")), hx, g.tieZMid, -g.halfW - e, g.halfW + e, M3_CLEARANCE / 2, up, M3_CLEARANCE / 2 + tipMax);
            // The flare's gusset sits over the skirt's outside at the intake end: room
            // through it for the screw's head and the key
            if (definition.flare)
            {
                for (var sd in [-1, 1])
                {
                    tearY(context, tid + ("tieHead" ~ toString(i) ~ (k > 0 ? "P" : "N") ~ (sd > 0 ? "P" : "N")), hx, g.tieZMid,
                        sd * (g.halfW - e), sd * (FLARE_MOUTH_WIDTH / 2 + WALL + 1 * millimeter), TIE_HEAD_HOLE / 2, up, TIE_HEAD_HOLE / 2 + tipMax);
                }
            }
        }
    }

    // Room to get the seam rib's bolts in, where one lines up with the exit tab
    for (var i = 0; i < size(g.seamBolts); i += 1)
    {
        const sb = g.seamBolts[i];
        tearY(context, tid + ("seamTool" ~ toString(i)), sb.x, sb.z, -g.halfW - e, g.halfW + e, NUT_DRIVER_HOLE / 2, up, NUT_DRIVER_HOLE / 2 + tipMax);
    }

    // Flywheel plate screws: through the exit tab or the side wall; the ones in the wall
    // get a countersink, sunk until the whole head is below the trough's curve
    for (var i = 0; i < size(g.lapScrews); i += 1)
    {
        const ls = g.lapScrews[i];
        tearY(context, tid + ("lapScrew" ~ toString(i)), ls.x, ls.z, -g.halfW - e, g.halfW + e, M3_CLEARANCE / 2, up, M3_CLEARANCE / 2 + tipMax);
        if (ls.flush)
        {
            const hr = M3_FLAT_HEAD / 2;
            const seat = sqrt(R ^ 2 - (ls.z + hr - R) ^ 2) + 0.2 * millimeter;   // curve, at the head's top edge
            for (var s in [-1, 1])
            {
                const sid = tid + ("lapSink" ~ toString(i) ~ (s > 0 ? "P" : "N"));
                tearY(context, sid + "bore", ls.x, ls.z, s * (seat - 10 * millimeter), s * seat, hr, up, hr + tipMax);
                fCone(context, sid + "cone", {
                            "bottomCenter" : vector(ls.x, s * seat, ls.z),
                            "topCenter" : vector(ls.x, s * (seat + hr - M3_CLEARANCE / 2), ls.z),
                            "bottomRadius" : hr,
                            "topRadius" : M3_CLEARANCE / 2
                        });
            }
        }
    }
}

/** A 608 in a wall whose outer face is at |Y| = outer: a lip, then the bearing, then bossIn. */
function troughBearing(x is ValueWithUnits, z is ValueWithUnits, side is number, spacerEnd is ValueWithUnits,
    outer is ValueWithUnits) returns map
{
    return { "x" : x, "z" : z, "side" : side, "spacerEnd" : spacerEnd, "outer" : outer,
            "seatOut" : outer - SEAT_LIP, "bossIn" : outer - SEAT_LIP - B608_W };
}

/** Flywheel plate outline: [x, z] points and a corner radius for each (the corners are
 *  rounded off, so this is a smooth outline): around both flywheel axles, over the ramp,
 *  on top of the halves' side walls and down over them and the exit tab. */
function flyPlateOutline(g is map) returns map
{
    const es = g.exitSign;
    const low = g.flyAxles[0];
    const la = g.flyLineAngle;
    const rc = FLY_PLATE_AROUND / cos(22.5 * degree);   // octagon corners, rounded to near-circles
    const uU = g.flyGap * cos(la);                      // upper axle, from the lower one
    const vU = g.flyGap * sin(la);
    const vT = g.zTop - low.z;                          // side wall top
    const vB = g.zBot - low.z;                          // skirt bottom
    const rr = FLY_PLATE_RAMP_COVER;
    const aEnd = g.rampWrap - 90 * degree;              // where the ramp stops, around the lower axle
    const fp = g.flyPost;                               // a tab round the post under the upper wheel
    const rt = (FLY_POST_DIA / 2 + 6 * millimeter) / cos(22.5 * degree);
    const big = 0.9 * rc;                               // octagon corners: nearly round
    // the top edge between the axles dips in a little: a waist
    const topA = [rc * cos(90 * degree + la), rc * sin(90 * degree + la)];
    const topB = [uU + rc * cos(90 * degree + la), vU + rc * sin(90 * degree + la)];
    const waist = [(topA[0] + topB[0]) / 2 + PLATE_WAIST * sin(la), (topA[1] + topB[1]) / 2 - PLATE_WAIST * cos(la)];
    // [u, v, corner radius]: u along the travel (toward the exit), v up, from the lower axle
    const uv = [
            [-rc, vT - LAP_REAR_DEPTH, 4 * millimeter],
            [-rc, 0 * meter, big],
            [rc * cos(135 * degree), rc * sin(135 * degree), big],
            [topA[0], topA[1], big],
            [waist[0], waist[1], 400 * millimeter],
            [topB[0], topB[1], big],
            [uU + rc * cos(45 * degree + la), vU + rc * sin(45 * degree + la), big],
            [uU + rc * cos(la), vU + rc * sin(la), big],
            [uU + rc * cos(la - 45 * degree), vU + rc * sin(la - 45 * degree), big],
            [uU + rc * cos(la - 90 * degree), vU + rc * sin(la - 90 * degree), big],
            [fp.u + rt * cos(45 * degree), fp.v - rt * sin(45 * degree), 40 * millimeter],
            [fp.u, fp.v - rt, rt],
            // straight on down under the ramp, in one long sweep
            [rr * cos(aEnd - 25 * degree), rr * sin(aEnd - 25 * degree), 60 * millimeter],
            [EXIT_TAB, vB, 6 * millimeter],
            [LAP_START, vB, 6 * millimeter],
            [LAP_START, vT - LAP_REAR_DEPTH, 10 * millimeter]
        ];
    var pts = [];
    var radii = [];
    for (var p in uv)
    {
        pts = append(pts, [low.x + es * p[0], low.z + p[1]]);
        radii = append(radii, p[2]);
    }
    return { "points" : pts, "radii" : radii };
}

/** Glue-on brace over the upper wheel, tying the plates' top lobes together. A wedge from
 *  the upper axle, out to a flat face past the wheel's rim (it prints on that face), with the
 *  middle cut away round the wheel, the lobes' slots cut in, and the lips on the plates' inner
 *  faces kept clear of the gearbox cup and its blend. */
function makeTopBrace(context is Context, id is Id, tid is Id, g is map)
{
    const e = g.e;
    const es = g.exitSign;
    const a = g.flyAxles[1];
    const phi = BRACE_FROM_GROUND - TROUGH_SLOPE;      // from the exit direction, up
    const h = BRACE_HALF_ANGLE;
    const rFace = FLYWHEEL_OD / 2 + BRACE_WHEEL_GAP + BRACE_T;   // flat face, at its middle
    const rEnd = rFace / cos(h);
    const yO = g.plateOut + BRACE_LIP;
    prismY(context, id, [
                [a.x, a.z],
                [a.x + es * rEnd * cos(phi - h), a.z + rEnd * sin(phi - h)],
                [a.x + es * rEnd * cos(phi + h), a.z + rEnd * sin(phi + h)]
            ], -yO, yO);
    throughY(context, tid + "hub", a.x, a.z, -yO - e, yO + e, BRACE_IN);
    const yIn = g.R - BRACE_LIP;
    throughY(context, tid + "wheel", a.x, a.z, -yIn, yIn, FLYWHEEL_OD / 2 + BRACE_WHEEL_GAP);
    const outline = flyPlateOutline(g);
    for (var side in [-1, 1])
    {
        const sn = side > 0 ? "P" : "N";
        throughY(context, tid + ("innerLip" ~ sn), a.x, a.z, side * (yIn - e), side * (g.R + e),
            g.flyCupR + BLEND + 1 * millimeter);
        prismYRounded(context, tid + ("slot" ~ sn), outline.points, outline.radii,
            side * (g.R - BRACE_FIT), side * (g.plateOut + BRACE_FIT));
    }
    opBoolean(context, tid + "cut", {
                "tools" : qCreatedBy(tid, EntityType.BODY),
                "targets" : qCreatedBy(id, EntityType.BODY),
                "operationType" : BooleanOperationType.SUBTRACTION
            });
    setProperty(context, { "entities" : qCreatedBy(id, EntityType.BODY),
                "propertyType" : PropertyType.NAME, "value" : "Upper wheel brace (glue on)" });
}

/** Cage over the conveyor: see the CAGE_ constants. Runs from just inside the intake mouth
 *  (past the bevel on the flare's top corner) to the flywheel plates, or near the exit end. */
function makeCage(context is Context, id is Id, partsId is Id, g is map, definition is map)
{
    const xs = g.intakeSign;
    const es = g.exitSign;
    const T = CAGE_BAR;
    const rM = FLARE_MOUTH_WIDTH / 2;
    const xJ = xs * (g.xEndIn - FLARE_LENGTH);
    // Roof: a ball against the belt fills the trough's round; the hoop's inside goes up the
    // walls, in at 45 deg and across, each part tangent to that round carried on up
    const zTop = g.zTop;
    const zC = zTop + g.R * (sqrt(2) - 1);       // 45 deg corner starts
    const hTop = zTop + g.R;                     // roof (inside)
    const run = hTop - zC;
    // Inside half-width of the trough at x (wider over the flare)
    const halfIn = function(x)
        {
            if (!definition.flare)
                return g.R;
            return g.R + (rM - g.R) * max(0, min(1, (x - xJ) * xs / FLARE_LENGTH));
        };
    // Ends: past the bevel at the mouth, and short of the plates
    const x0 = xs * (g.xEndIn - (definition.flare ? FLARE_LIP_ROUND : 0 * meter) - CAGE_PAD / 2 - 2 * millimeter);
    var x1 = es * (g.xEndOut - CAGE_PAD);
    if (definition.ramp)
    {
        const pb = evBox3d(context, { "topology" : qUnion([qCreatedBy(partsId + "plateA", EntityType.BODY),
                            qCreatedBy(partsId + "plateB", EntityType.BODY)]), "tight" : true });
        x1 = (es > 0 ? pb.minCorner[0] : pb.maxCorner[0]) - es * (CAGE_END_GAP + CAGE_PAD / 2);
    }
    const n = ceil(abs(x1 - x0) / CAGE_SPACING) + 1;
    const tan22 = tan(22.5 * degree);
    const zFoot = zTop + CAGE_FIT;
    const rise = CAGE_PAD / 2 - T / 2;           // the feet narrow to the hoop at 45 deg
    for (var i = 0; i < n; i += 1)
    {
        const x = x0 + (x1 - x0) * i / (n - 1);
        const w = halfIn(x);
        const hid = id + ("hoop" ~ toString(i));
        // The hoop: a U in Y-Z, T thick in X
        const sketch = newSketchOnPlane(context, hid + "sketch", {
                    "sketchPlane" : plane(vector(x - T / 2, 0 * meter, 0 * meter), vector(1, 0, 0), vector(0, 1, 0)) });
        var pts = [];
        for (var p in [[w + T, zFoot], [w + T, zC + T * tan22], [w - run + T * tan22, hTop + T],
                    [-(w - run + T * tan22), hTop + T], [-(w + T), zC + T * tan22], [-(w + T), zFoot],
                    [-w, zFoot], [-w, zC], [-(w - run), hTop], [w - run, hTop], [w, zC], [w, zFoot], [w + T, zFoot]])
        {
            pts = append(pts, vector(p[0], p[1]));
        }
        skPolyline(sketch, "u", { "points" : pts });
        skSolve(sketch);
        opExtrude(context, hid + "extrude", {
                    "entities" : qSketchRegion(hid + "sketch"),
                    "direction" : vector(1, 0, 0),
                    "endBound" : BoundingType.BLIND,
                    "endDepth" : T
                });
        opDeleteBodies(context, hid + "deleteSketch", { "entities" : qCreatedBy(hid + "sketch") });
        // Feet: a cap on the wall's top and a lip down its outside, narrowing to the hoop
        const xa = x - CAGE_PAD / 2;
        const xb = x + CAGE_PAD / 2;
        for (var sd in [-1, 1])
        {
            const fid = id + ("foot" ~ toString(i) ~ (sd > 0 ? "P" : "N"));
            const oa = halfIn(xa) + WALL + CAGE_FIT;
            const ob = halfIn(xb) + WALL + CAGE_FIT;
            prismZ(context, fid + "lip", [[xa, sd * oa], [xb, sd * ob], [xb, sd * (ob + CAGE_LIP_T)], [xa, sd * (oa + CAGE_LIP_T)]],
                zTop - CAGE_LIP, zFoot + rise);
            prismZ(context, fid + "cap", [[xa, sd * halfIn(xa)], [xb, sd * halfIn(xb)], [xb, sd * ob], [xa, sd * oa]],
                zFoot, zFoot + rise);
            opBoolean(context, fid + "shape", {
                        "tools" : qCreatedBy(fid, EntityType.BODY),
                        "operationType" : BooleanOperationType.UNION
                    });
            prismY(context, fid + "taper", [[xa, zTop - CAGE_LIP - 1 * millimeter], [xb, zTop - CAGE_LIP - 1 * millimeter],
                        [xb, zFoot], [x + T / 2, zFoot + rise], [x - T / 2, zFoot + rise], [xa, zFoot]],
                -(rM + 2 * WALL + CAGE_LIP_T), rM + 2 * WALL + CAGE_LIP_T);
            opBoolean(context, fid + "trim", {
                        "tools" : qCreatedBy(fid, EntityType.BODY),
                        "operationType" : BooleanOperationType.INTERSECTION
                    });
        }
    }
    // Rails along the roof: down the middle, and at each 45 deg corner (they follow the flare)
    var stations = [x0];
    if (definition.flare && (x1 - xJ) * xs < 0 && (x0 - xJ) * xs > 0)
        stations = append(stations, xJ);
    stations = append(stations, x1);
    const hw = CAGE_RAIL_WIDTH / 2;
    prismZ(context, id + "railMid", [[x0 + xs * T / 2, -hw], [x1 - xs * T / 2, -hw], [x1 - xs * T / 2, hw], [x0 + xs * T / 2, hw]],
        hTop, hTop + T);
    for (var sd in [-1, 1])
    {
        var a = [];
        var b = [];
        for (var k = 0; k < size(stations); k += 1)
        {
            const xk = stations[k];
            const xe = k == 0 ? xk + xs * T / 2 : (k == size(stations) - 1 ? xk - xs * T / 2 : xk);
            const yc = halfIn(xk) - run;
            a = append(a, [xe, sd * (yc - hw)]);
            b = concatenateArrays([[[xe, sd * (yc + hw)]], b]);
        }
        prismZ(context, id + ("rail" ~ (sd > 0 ? "P" : "N")), concatenateArrays([a, b]), hTop, hTop + T);
    }
    opBoolean(context, id + "join", {
                "tools" : qCreatedBy(id, EntityType.BODY),
                "operationType" : BooleanOperationType.UNION
            });
    setProperty(context, { "entities" : qCreatedBy(id, EntityType.BODY),
                "propertyType" : PropertyType.NAME, "value" : "Conveyor cage (glue on)" });
}

/** Cuts in one flywheel plate: where the half's side wall is, the lap inserts, the slot
 *  for the exit pulley, and the flywheel bearings or motors. */
function makePlateTools(context is Context, tid is Id, g is map, side is number)
{
    const e = g.e;
    const es = g.exitSign;
    // The half's side wall and tab: the plate sits on top and laps down outside it
    cornerBox(context, tid + "wall", vector(es * (g.halfC - 2 * FLY_PLATE_AROUND), side * g.R, g.zBot - e),
        vector(es * g.halfC, side * g.halfW, g.zTop));
    cornerBox(context, tid + "tab", vector(es * g.halfC, side * g.R, g.zBot - e),
        vector(es * g.xEndOut, side * g.halfW, EXIT_TAB_TOP));
    // ...and the trough's channel before the exit axle (blends at the ramp's start reach back into it)
    cornerBox(context, tid + "channel", vector(es * (g.halfC - 2 * FLY_PLATE_AROUND), -g.R, g.zBot - e),
        vector(es * g.halfC, g.R, g.zTop));
    for (var i = 0; i < size(g.lapScrews); i += 1)
    {
        const ls = g.lapScrews[i];
        throughY(context, tid + ("lapScrew" ~ toString(i)), ls.x, ls.z, side * (g.halfW - e), side * (g.plateOut + e), M3_CLEARANCE / 2);
    }
    // Post bolt: clearance through the post, then from outside the plate a hole for the
    // head (plate A) or the nylock (plate B) and a nut driver
    const fp = g.flyPost;
    throughY(context, tid + "postBolt", fp.x, fp.z, -SEAM_RIB_HALF - e, SEAM_RIB_HALF + e, M3_CLEARANCE / 2);
    throughY(context, tid + "postAccess", fp.x, fp.z, side * SEAM_RIB_HALF, side * (g.plateOut + e), NUT_DRIVER_HOLE / 2);
    // Seam rib bolts and the mount hole row
    for (var i = 0; i < size(g.seamBolts); i += 1)
    {
        const sb = g.seamBolts[i];
        throughY(context, tid + ("seamBolt" ~ toString(i)), sb.x, sb.z,
            -SEAM_RIB_HALF - e, SEAM_RIB_HALF + e, M3_CLEARANCE / 2);
        // Counterbore to a flat seat in the rib's sloped face, carrying on out through
        // whatever's beyond (the plate) for the bolt and a nut driver
        for (var sd in [-1, 1])
        {
            throughY(context, tid + ("seamTool" ~ toString(i) ~ (sd > 0 ? "P" : "N")), sb.x, sb.z,
                sd * SEAM_BOLT_SEAT, sd * (g.plateOut + e), NUT_DRIVER_HOLE / 2);
        }
    }
    for (var i = 0; i < size(g.plateMounts); i += 1)
    {
        const pm = g.plateMounts[i];
        throughY(context, tid + ("mount" ~ toString(i)), pm.x, pm.z, side * (g.R - e), side * (g.plateOut + e), M3_CLEARANCE / 2);
    }
    // Lead-in at the ramp's start: the channel tapers from the trough's curve up to the
    // ramp's (which starts at the belt's top, 1.8 mm higher) over RAMP_LEAD_IN
    const rl = g.R - 0.05 * millimeter;   // a hair small, clear of the web's inside face
    for (var k in [0, 1])
    {
        const sid = tid + ("leadProfile" ~ toString(k));
        const xk = es * (k == 0 ? g.halfC - e : g.halfC + RAMP_LEAD_IN);
        const zk = g.R + (k == 0 ? -g.rampZ0 * e / RAMP_LEAD_IN : g.rampZ0);
        const sk = newSketchOnPlane(context, sid, {
                    "sketchPlane" : plane(vector(xk, 0 * meter, 0 * meter), vector(1, 0, 0), vector(0, 1, 0)) });
        skCircle(sk, "circle", { "center" : vector(0 * meter, zk), "radius" : rl });
        skSolve(sk);
    }
    opLoft(context, tid + "lead", {
                "profileSubqueries" : [qSketchRegion(tid + "leadProfile0"), qSketchRegion(tid + "leadProfile1")],
                "bodyType" : ToolBodyType.SOLID
            });
    opDeleteBodies(context, tid + "deleteLeadProfiles", {
                "entities" : qUnion([qCreatedBy(tid + "leadProfile0", EntityType.BODY), qCreatedBy(tid + "leadProfile1", EntityType.BODY)])
            });
    // Slot in the ramp's start for the exit pulley and belt (like the trough's pulley pocket)
    const pocketHalf = PULLEY_WIDTH / 2 + PULLEY_CLEARANCE;
    cornerBox(context, tid + "rampSlot", vector(es * (g.halfC - e), -pocketHalf, g.zBot - e),
        vector(es * (g.halfC + g.pulleyRoom), pocketHalf, g.zTop));
    for (var a in g.flyAxles)
    {
        if (side == g.flyMotorSide)
        {
            // Gearbox pocket from the outside down to its face, the output disc's hole through
            // the web, and 6x M3 through the web (screws from inside, into the gearbox)
            hexShaftY(context, tid + ("pocket" ~ a.name), a.x, a.z, side * g.flyFace, side * (g.plateOut + e),
                GEARBOX_AF + 2 * GEARBOX_CLEARANCE);
            throughY(context, tid + ("disc" ~ a.name), a.x, a.z, side * (g.flyWebIn - e), side * (g.flyFace + e), OUTPUT_DISC_HOLE / 2);
            const m = FACE_MOTORS[MotorType.HD_HEX];
            for (var i = 0; i < m.holeCount; i += 1)
            {
                const ang = m.holeAngle + i * (360 * degree) / m.holeCount;
                throughY(context, tid + ("motorHole" ~ a.name ~ toString(i)),
                    a.x + m.boltCircle / 2 * cos(ang), a.z + m.boltCircle / 2 * sin(ang),
                    side * (g.flyWebIn - e), side * (g.flyFace + e), M3_CLEARANCE / 2);
            }
        }
        else
        {
            // 608: seat open to the wheel (it goes in from there), a hole behind to push it out
            throughY(context, tid + ("seat" ~ a.name), a.x, a.z,
                side * (g.flyBearingIn - e), side * g.flyBearingOut, (B608_OD + SEAT_OVERSIZE) / 2);
            throughY(context, tid + ("lip" ~ a.name), a.x, a.z,
                side * (g.flyBearingOut - e), side * (g.plateOut + e), B608_INNER_RACE / 2 + 0.5 * millimeter);
        }
    }
}

/** Rough GT2 pulley on an axis along Y at (x, z): teeth at the pitch diameter, a flange each side. */
function roughPulley(context is Context, id is Id, x is ValueWithUnits, z is ValueWithUnits,
    pitchDia is ValueWithUnits, flangeOD is ValueWithUnits)
{
    const hw = PULLEY_WIDTH / 2;
    const ht = PULLEY_TOOTH_WIDTH / 2;
    throughY(context, id + "teeth", x, z, -ht, ht, pitchDia / 2);
    throughY(context, id + "flangeA", x, z, -hw, -ht, flangeOD / 2);
    throughY(context, id + "flangeB", x, z, ht, hw, flangeOD / 2);
    opBoolean(context, id + "union", {
                "tools" : qUnion([qCreatedBy(id + "teeth", EntityType.BODY),
                            qCreatedBy(id + "flangeA", EntityType.BODY),
                            qCreatedBy(id + "flangeB", EntityType.BODY)]),
                "operationType" : BooleanOperationType.UNION
            });
}

/** Hex prism along Y at (x, z), from y0 to y1, flats top and bottom. */
function hexShaftY(context is Context, id is Id, x is ValueWithUnits, z is ValueWithUnits,
    y0 is ValueWithUnits, y1 is ValueWithUnits, acrossFlats is ValueWithUnits)
{
    // Sketch plane facing +Y: its x is world X, its y is world -Z
    const sketchPlane = plane(vector(0 * meter, min(y0, y1), 0 * meter), vector(0, 1, 0), vector(1, 0, 0));
    const sketch = newSketchOnPlane(context, id + "sketch", { "sketchPlane" : sketchPlane });
    const r = acrossFlats / 2 / cos(30 * degree);
    skRegularPolygon(sketch, "hex", {
                "center" : vector(x, -z),
                "firstVertex" : vector(x + r, -z),
                "sides" : 6
            });
    skSolve(sketch);
    opExtrude(context, id + "extrude", {
                "entities" : qSketchRegion(id + "sketch"),
                "direction" : vector(0, 1, 0),
                "endBound" : BoundingType.BLIND,
                "endDepth" : abs(y1 - y0)
            });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(id + "sketch") });
}

/** A prism along Z from z0 to z1, with a cross-section given as [x, y] points. */
function prismZ(context is Context, id is Id, points is array, z0 is ValueWithUnits, z1 is ValueWithUnits)
{
    // Sketch plane facing +Z: its x is world X, its y is world Y
    const sketchPlane = plane(vector(0 * meter, 0 * meter, min(z0, z1)), vector(0, 0, 1), vector(1, 0, 0));
    const sketch = newSketchOnPlane(context, id + "sketch", { "sketchPlane" : sketchPlane });
    var pts = [];
    for (var pt in points)
    {
        pts = append(pts, vector(pt[0], pt[1]));
    }
    pts = append(pts, pts[0]);   // closed
    skPolyline(sketch, "outline", { "points" : pts });
    skSolve(sketch);
    opExtrude(context, id + "extrude", {
                "entities" : qSketchRegion(id + "sketch"),
                "direction" : vector(0, 0, 1),
                "endBound" : BoundingType.BLIND,
                "endDepth" : abs(z1 - z0)
            });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(id + "sketch") });
}

/** A prism along Y from y0 to y1, with a cross-section given as [x, z] points. */
function prismY(context is Context, id is Id, points is array, y0 is ValueWithUnits, y1 is ValueWithUnits)
{
    // Sketch plane facing +Y: its x is world X, its y is world -Z
    const sketchPlane = plane(vector(0 * meter, min(y0, y1), 0 * meter), vector(0, 1, 0), vector(1, 0, 0));
    const sketch = newSketchOnPlane(context, id + "sketch", { "sketchPlane" : sketchPlane });
    var pts = [];
    for (var pt in points)
    {
        pts = append(pts, vector(pt[0], -pt[1]));
    }
    pts = append(pts, pts[0]);   // closed
    skPolyline(sketch, "outline", { "points" : pts });
    skSolve(sketch);
    opExtrude(context, id + "extrude", {
                "entities" : qSketchRegion(id + "sketch"),
                "direction" : vector(0, 1, 0),
                "endBound" : BoundingType.BLIND,
                "endDepth" : abs(y1 - y0)
            });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(id + "sketch") });
}

/** 608 seats for every bearing: pocket from the boss face (inside) out to the lip, a hole
 *  through the lip, and room to get the bearing in. Cut after the bosses are on. */
function makeSeatTools(context is Context, tid is Id, g is map, definition is map)
{
    const e = g.e;
    const up = definition.flare ? g.exitSign : 0;   // see makeTroughTools
    const seatR = (B608_OD + SEAT_OVERSIZE) / 2;
    const lipR = B608_INNER_RACE / 2 + 0.5 * millimeter;
    for (var bi = 0; bi < size(g.bearings); bi += 1)
    {
        const b = g.bearings[bi];
        tearY(context, tid + ("seat" ~ toString(bi)), b.x, b.z,
            b.side * (b.bossIn - e), b.side * b.seatOut, seatR, up, 2 * seatR);   // full point: the boss is pointed too
        tearY(context, tid + ("lip" ~ toString(bi)), b.x, b.z,
            b.side * (b.seatOut - e), b.side * (b.outer + e), lipR, up, lipR + TEAR_TIP_ABOVE);
        // ...on out through the flare's gusset, at the intake end, so the shaft can come through
        if (definition.flare)
        {
            tearY(context, tid + ("lipOut" ~ toString(bi)), b.x, b.z,
                b.side * b.outer, b.side * (FLARE_MOUTH_WIDTH / 2 + WALL + 1 * millimeter), lipR, up, lipR + TEAR_TIP_ABOVE);
        }
        // Assembly hollow: room just inside the boss for the bearing to come up from the
        // open bottom and slide out into its seat (only cuts anything with small pulleys,
        // where the seat reaches up under the trough floor)
        tearY(context, tid + ("assembly" ~ toString(bi)), b.x, b.z,
            b.side * (b.bossIn - B608_W - 0.5 * millimeter), b.side * b.bossIn, seatR, up, 2 * seatR);
    }
}

/** One side's ramp: the trough's quarter cross-section, revolved about the lower flywheel's axle. */
function makeRamp(context is Context, id is Id, g is map, side is number)
{
    const es = g.exitSign;
    const R = g.R;
    const t = g.t;
    const z0 = g.rampZ0;                     // ramp surface at the middle, at the start
    const xAxle = es * g.halfC;
    const zc = z0 + R;                       // cross-section's circle center
    const c45 = cos(45 * degree);

    // Quarter annulus (this half's side) in the plane through the axle, across the travel
    const sketchId = id + "sketch";
    const sketch = newSketchOnPlane(context, sketchId, {
                "sketchPlane" : plane(vector(xAxle, 0 * meter, 0 * meter), vector(1, 0, 0), vector(0, 1, 0))
            });
    skArc(sketch, "inner", { "start" : vector(0 * meter, z0), "mid" : vector(side * R * c45, zc - R * c45), "end" : vector(side * R, zc) });
    skArc(sketch, "outer", { "start" : vector(0 * meter, z0 - t), "mid" : vector(side * (R + t) * c45, zc - (R + t) * c45), "end" : vector(side * (R + t), zc) });
    skLineSegment(sketch, "middle", { "start" : vector(0 * meter, z0 - t), "end" : vector(0 * meter, z0) });
    skLineSegment(sketch, "top", { "start" : vector(side * R, zc), "end" : vector(side * (R + t), zc) });
    skSolve(sketch);
    opRevolve(context, id + "revolve", {
                "entities" : qSketchRegion(sketchId),
                "axis" : line(vector(xAxle, 0 * meter, g.flyZ), vector(0, -es, 0)),
                "angleForward" : g.rampWrap
            });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(sketchId, EntityType.BODY) });
}

/** One side's half of the seam rib: under the ramp, from the seam out SEAM_RIB_HALF and
 *  SEAM_RIB_DEPTH deep, its top a little into the ramp's floor; revolved about the lower
 *  flywheel's axle like the ramp, between SEAM_RIB_START and near the ramp's end. */
function makeSeamRib(context is Context, id is Id, g is map, side is number)
{
    const es = g.exitSign;
    const xAxle = es * g.halfC;
    const zc = g.rampZ0 + g.R;                   // the ramp cross-section's circle center
    const ro = g.R + g.t - 0.5 * millimeter;     // just inside the ramp's underside
    const w = SEAM_RIB_HALF;
    const zBottom = g.rampZ0 - g.t - SEAM_RIB_DEPTH;
    // Profile straight under the axle (where the ramp's sketch is), then swung round to its start
    const sketchId = id + "sketch";
    const sketch = newSketchOnPlane(context, sketchId, {
                "sketchPlane" : plane(vector(xAxle, 0 * meter, 0 * meter), vector(1, 0, 0), vector(0, 1, 0))
            });
    skArc(sketch, "top", { "start" : vector(0 * meter, zc - ro),
                "mid" : vector(side * w / 2, zc - sqrt(ro ^ 2 - (w / 2) ^ 2)),
                "end" : vector(side * w, zc - sqrt(ro ^ 2 - w ^ 2)) });
    // Far face: slopes in toward the seam going away from the ramp (so it prints)
    const zTopOuter = zc - sqrt(ro ^ 2 - w ^ 2);
    const wBottom = w - (zTopOuter - zBottom) * tan(SEAM_RIB_SLOPE);
    skLineSegment(sketch, "outer", { "start" : vector(side * w, zTopOuter), "end" : vector(side * wBottom, zBottom) });
    skLineSegment(sketch, "bottom", { "start" : vector(side * wBottom, zBottom), "end" : vector(0 * meter, zBottom) });
    skLineSegment(sketch, "seam", { "start" : vector(0 * meter, zBottom), "end" : vector(0 * meter, zc - ro) });
    skSolve(sketch);
    const axis = line(vector(xAxle, 0 * meter, g.flyZ), vector(0, -es, 0));
    const stop = g.rampWrap - SEAM_RIB_STOP_BEFORE_RAMP_END;
    opRevolve(context, id + "revolve", {
                "entities" : qSketchRegion(sketchId),
                "axis" : axis,
                "angleForward" : stop - SEAM_RIB_START
            });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(sketchId, EntityType.BODY) });
    opTransform(context, id + "swing", {
                "bodies" : qCreatedBy(id + "revolve", EntityType.BODY),
                "transform" : rotationAround(axis, SEAM_RIB_START)
            });
}

/** Flare corner fill profile at x, on this side: the corner between the floor (z = 0) and
 *  a wall at |Y| = wallY, filled out to a round of radius r. */
function flareFillProfile(context is Context, id is Id, x is ValueWithUnits, side is number,
    wallY is ValueWithUnits, r is ValueWithUnits)
{
    // Sketch plane across the travel: its x is world Y, its y is world Z
    const sketch = newSketchOnPlane(context, id, {
                "sketchPlane" : plane(vector(x, 0 * meter, 0 * meter), vector(1, 0, 0), vector(0, 1, 0))
            });
    const yc = wallY - r;                    // round's center, across
    const c45 = cos(45 * degree);
    skLineSegment(sketch, "floor", { "start" : vector(side * yc, 0 * meter), "end" : vector(side * wallY, 0 * meter) });
    skLineSegment(sketch, "wall", { "start" : vector(side * wallY, 0 * meter), "end" : vector(side * wallY, r) });
    skArc(sketch, "round", { "start" : vector(side * wallY, r), "mid" : vector(side * (yc + r * c45), r - r * c45),
                "end" : vector(side * yc, 0 * meter) });
    skSolve(sketch);
}

/** Round the given edges. If Onshape can't do them all at once, it tries them one at a
 *  time, then at half the radius; any it still can't do stay sharp, and are noted. */
function softFillet(context is Context, id is Id, edges is Query, radius is ValueWithUnits, what is string, fails is box)
{
    const list = evaluateQuery(context, edges);
    if (size(list) == 0)
    {
        return;
    }
    var done = false;
    try silent
    {
        opFillet(context, id + "all", { "entities" : edges, "radius" : radius });
        done = true;
    }
    if (done)
    {
        return;
    }
    // One at a time: find each edge again by its middle point, since rounding one
    // changes the others' ids
    var mids = [];
    var bodies = [];
    for (var ed in list)
    {
        mids = append(mids, evEdgeTangentLine(context, { "edge" : ed, "parameter" : 0.5 }).origin);
        bodies = append(bodies, qOwnerBody(ed));
    }
    var skipped = 0;
    for (var i = 0; i < size(mids); i += 1)
    {
        const ed = qContainsPoint(qOwnedByBody(bodies[i], EntityType.EDGE), mids[i]);
        if (size(evaluateQuery(context, ed)) != 1)
        {
            continue;   // taken by a neighbour's round
        }
        var ok = false;
        for (var r in [radius, radius / 2])
        {
            if (!ok)
            {
                try silent
                {
                    opFillet(context, id + ("e" ~ toString(i) ~ (r == radius ? "full" : "half")), { "entities" : ed, "radius" : r });
                    ok = true;
                }
            }
        }
        if (!ok)
        {
            skipped += 1;
        }
    }
    if (skipped > 0)
    {
        fails[] = append(fails[], what ~ ": " ~ toString(skipped) ~ " of " ~ toString(size(list)));
    }
}

/** A prism along Y from y0 to y1, its cross-section [x, z] points with each corner
 *  rounded to its radius. */
function prismYRounded(context is Context, id is Id, points is array, radii is array, y0 is ValueWithUnits, y1 is ValueWithUnits)
{
    // Sketch plane facing +Y: its x is world X, its y is world -Z
    const sketchPlane = plane(vector(0 * meter, min(y0, y1), 0 * meter), vector(0, 1, 0), vector(1, 0, 0));
    const sketch = newSketchOnPlane(context, id + "sketch", { "sketchPlane" : sketchPlane });
    var pts = [];
    for (var pt in points)
    {
        pts = append(pts, vector(pt[0], -pt[1]));
    }
    skRoundedLoop(sketch, pts, radii);
    skSolve(sketch);
    opExtrude(context, id + "extrude", {
                "entities" : qSketchRegion(id + "sketch"),
                "direction" : vector(0, 1, 0),
                "endBound" : BoundingType.BLIND,
                "endDepth" : abs(y1 - y0)
            });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(id + "sketch") });
}

/** Closed loop through 2D points, each corner (convex or concave) rounded with a tangent
 *  arc of its radius; radii shrink where two corners would overlap along a side. */
function skRoundedLoop(sketch is Sketch, p is array, radii is array)
{
    const n = size(p);
    var dirs = [];
    var lens = [];
    for (var i = 0; i < n; i += 1)
    {
        const d = p[(i + 1) % n] - p[i];
        lens = append(lens, norm(d));
        dirs = append(dirs, d / norm(d));
    }
    var turn = [];
    var dist = [];
    for (var i = 0; i < n; i += 1)
    {
        const c = dot(dirs[(i + n - 1) % n], dirs[i]);
        const th = acos(max(-1, min(1, c)));
        turn = append(turn, th);
        dist = append(dist, radii[i] * tan(th / 2));
    }
    var scale = makeArray(n, 1);
    for (var i = 0; i < n; i += 1)
    {
        const j = (i + 1) % n;
        const need = dist[i] + dist[j];
        if (need > 0.96 * lens[i])
        {
            const f = 0.96 * lens[i] / need;
            scale[i] = min(scale[i], f);
            scale[j] = min(scale[j], f);
        }
    }
    var starts = [];
    var ends = [];
    for (var i = 0; i < n; i += 1)
    {
        const din = dirs[(i + n - 1) % n];
        const dout = dirs[i];
        const d = dist[i] * scale[i];
        const r = radii[i] * scale[i];
        if (turn[i] > 0.5 * degree && d > 0.01 * millimeter)
        {
            const a = p[i] - din * d;
            const b = p[i] + dout * d;
            const bis = normalize(dout - din);
            const center = p[i] + bis * (r / cos(turn[i] / 2));
            skArc(sketch, "corner" ~ toString(i), { "start" : a, "mid" : center - bis * r, "end" : b });
            starts = append(starts, a);
            ends = append(ends, b);
        }
        else
        {
            starts = append(starts, p[i]);
            ends = append(ends, p[i]);
        }
    }
    for (var i = 0; i < n; i += 1)
    {
        skLineSegment(sketch, "side" ~ toString(i), { "start" : ends[i], "end" : starts[(i + 1) % n] });
    }
}

/** A box between two corners, in any order. */
function cornerBox(context is Context, id is Id, a is Vector, b is Vector)
{
    fCuboid(context, id, {
                "corner1" : vector(min(a[0], b[0]), min(a[1], b[1]), min(a[2], b[2])),
                "corner2" : vector(max(a[0], b[0]), max(a[1], b[1]), max(a[2], b[2]))
            });
}

/** A hole along Y at (x, z), from y0 to y1, as a teardrop pointing along X toward up (+1 or
 *  -1; 0 for a plain cylinder) for a part printed with that end up: sides at PRINT_OVERHANG
 *  from horizontal, the point cut flat at most tipMax from the center. As a solid (a boss),
 *  point it down instead. */
function tearY(context is Context, id is Id, x is ValueWithUnits, z is ValueWithUnits,
    y0 is ValueWithUnits, y1 is ValueWithUnits, radius is ValueWithUnits, up is number, tipMax is ValueWithUnits)
{
    if (up == 0)
    {
        throughY(context, id, x, z, y0, y1, radius);
        return;
    }
    throughY(context, id + "round", x, z, y0, y1, radius);
    const a = PRINT_OVERHANG;
    const full = radius / cos(a);                    // the point, from the center
    const tip = min(full, tipMax);
    const tx = radius * cos(a);                      // where the sides touch the circle
    const tz = radius * sin(a);
    var pts = [[x, z], [x + up * tx, z + tz]];
    if (tip < full - 0.01 * millimeter)
    {
        const w = (full - tip) / tan(a);
        pts = append(pts, [x + up * tip, z + w]);
        pts = append(pts, [x + up * tip, z - w]);
    }
    else
    {
        pts = append(pts, [x + up * full, z]);
    }
    pts = append(pts, [x + up * tx, z - tz]);
    prismY(context, id + "point", pts, y0, y1);
}

/** A cylinder along Y at (x, z), from y0 to y1. */
function throughY(context is Context, id is Id, x is ValueWithUnits, z is ValueWithUnits,
    y0 is ValueWithUnits, y1 is ValueWithUnits, radius is ValueWithUnits)
{
    fCylinder(context, id, {
                "bottomCenter" : vector(x, y0, z),
                "topCenter" : vector(x, y1, z),
                "radius" : radius
            });
}
