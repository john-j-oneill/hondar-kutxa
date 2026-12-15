FeatureScript 2491;
import(path : "onshape/std/common.fs", version : "2491.0");

// =============================================================================
//  FTC Ball Conveyor Trough
//
//  Builds one solid body: a semicircular trough that guides pickleballs along
//  a REV GT2 3mm-pitch belt. The belt runs in a slot in the trough floor and
//  sits a little above it, so the ball rides on the belt. Two equal pulleys
//  (one per end) sit between two side skirts; the belt returns underneath.
//
//  The dialog only offers what a team would actually change: belt, pulleys,
//  motor, and where the motor goes. Everything else is a constant below.
//
//  Coordinates before placement:
//    X = direction of travel (pulley shafts at X = +/- centerDistance / 2)
//    Y = across the trough
//    Z = up (Z = 0 is the lowest point of the trough floor)
//
//  Center distance for two equal pulleys is exact:
//      C = pitch * (beltTeeth - pulleyTeeth) / 2
// =============================================================================

// ---------------- Fixed design constants ----------------
const GT2_PITCH = 3 * millimeter;
const BELT_BACK_OFFSET = 0.9 * millimeter;   // pitch line to back of GT2 3mm belt

const BALL_DIAMETER = 74 * millimeter;       // pickleball, with a little margin
const BALL_CLEARANCE = 3 * millimeter;       // per side, ball to trough wall
const WALL = 4 * millimeter;                 // wall / skirt thickness
const BELT_PROTRUSION = 3 * millimeter;      // belt back above trough floor

const BELT_WIDTH = 9 * millimeter;           // VERIFY against REV belt
const BELT_SLOT_CLEARANCE = 1 * millimeter;  // per side
const PULLEY_WIDTH = 14 * millimeter;        // VERIFY: pulley incl. flanges
const PULLEY_FLANGE_EXTRA = 6 * millimeter;  // VERIFY: flange dia minus pitch dia
const PULLEY_CLEARANCE = 1.5 * millimeter;

const BEARING_DIAMETER = 14 * millimeter;    // VERIFY: 5mm hex bearing OD

const MOUNT_HOLE_DIAMETER = 3.2 * millimeter; // M3 clearance
const MOUNT_HOLES_PER_END = 2;
const MOUNT_HOLE_SPACING = 16 * millimeter;
const MOUNT_HOLE_INSET = 20 * millimeter;     // first hole, from shaft toward middle
const MOUNT_HOLE_HEIGHT = 6 * millimeter;     // above skirt bottom

// ---------------- Motors ----------------
export enum MotorType
{
    annotation { "Name" : "Core Hex" }
    CORE_HEX,
    annotation { "Name" : "HD Hex (holes unverified)" }
    HD_HEX,
    annotation { "Name" : "Servo (holes unverified)" }
    SERVO,
    annotation { "Name" : "None (bearings both ends)" }
    NONE
}

// Face-mounted motors: screws on a bolt circle around the output.
//   Core Hex: from REV drawing. 6x M3 tapped on 16 mm circle, 60 deg apart,
//             5 mm hex bore, ~12 mm output hub. Body 95.72 x 36.47 x 34.50.
//   HD Hex:   PLACEHOLDER, not checked against a REV drawing.
const FACE_MOTORS = {
        MotorType.CORE_HEX : { "hubDia" : 13 * millimeter, "boltCircle" : 16 * millimeter,
                               "holeCount" : 6, "holeAngle" : 0 * degree },
        MotorType.HD_HEX : { "hubDia" : 16 * millimeter, "boltCircle" : 32 * millimeter,
                             "holeCount" : 4, "holeAngle" : 45 * degree }
    };

// Servo: body drops through a rectangular cutout, tabs screw to the skirt.
// PLACEHOLDER standard-size servo numbers, not checked against a REV drawing.
const SERVO_BODY_LENGTH = 41 * millimeter;    // cutout, along travel
const SERVO_BODY_WIDTH = 21 * millimeter;     // cutout, vertical
const SERVO_SPLINE_OFFSET = 10 * millimeter;  // spline from body center
const SERVO_TAB_HOLE_SPACING_L = 49 * millimeter;
const SERVO_TAB_HOLE_SPACING_W = 10 * millimeter;
const SERVO_TAB_HOLE_DIAMETER = 3.2 * millimeter;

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

const PULLEY_TEETH = {
        PulleySize.P12 : 12, PulleySize.P24 : 24, PulleySize.P30 : 30,
        PulleySize.P36 : 36, PulleySize.P48 : 48, PulleySize.P60 : 60
    };

annotation { "Feature Type Name" : "FTC Ball Conveyor Trough",
             "Feature Type Description" : "Semicircular pickleball trough for a REV GT2 3mm belt" }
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

        annotation { "Name" : "Placement mate connector (optional)",
                     "Filter" : BodyType.MATE_CONNECTOR, "MaxNumberOfPicks" : 1 }
        definition.placement is Query;
    }
    {
        // ------------------------------------------------------------------
        // Derived dimensions
        // ------------------------------------------------------------------
        const beltTeeth = BELT_TEETH[definition.belt];
        const pulleyTeeth = PULLEY_TEETH[definition.pulley];

        const pitchDia = pulleyTeeth * GT2_PITCH / PI;
        const flangeR = (pitchDia + PULLEY_FLANGE_EXTRA) / 2;
        const centerDist = GT2_PITCH * (beltTeeth - pulleyTeeth) / 2;

        if (centerDist < 2 * flangeR + 10 * millimeter)
        {
            throw regenError("This belt is too short for this pulley size. Pick a longer belt or a smaller pulley.",
                ["belt", "pulley"]);
        }

        const halfC = centerDist / 2;
        const R = BALL_DIAMETER / 2 + BALL_CLEARANCE;   // trough inner radius
        const t = WALL;
        const halfW = R + t;
        const zTop = R;
        const bearingR = BEARING_DIAMETER / 2;

        // Pulley axis height: belt back sits BELT_PROTRUSION above the floor.
        const zAxis = BELT_PROTRUSION - (pitchDia / 2 + BELT_BACK_OFFSET);
        const pulleyRoom = flangeR + PULLEY_CLEARANCE;
        const zBot = min(zAxis - max(pulleyRoom, bearingR + t), -t - 5 * millimeter);
        const endExt = max(pulleyRoom, bearingR + t);
        const xMin = -halfC - endExt;
        const xMax = halfC + endExt;
        const e = 1 * millimeter; // overshoot for clean cuts

        // ------------------------------------------------------------------
        // Main block and trough
        // ------------------------------------------------------------------
        fCuboid(context, id + "body", {
                    "corner1" : vector(xMin, -halfW, zBot),
                    "corner2" : vector(xMax, halfW, zTop)
                });

        const tools = id + "tools";

        fCylinder(context, tools + "bore", {
                    "bottomCenter" : vector(xMin - e, 0 * meter, R),
                    "topCenter" : vector(xMax + e, 0 * meter, R),
                    "radius" : R
                });

        // Cavity under the floor for pulleys and the belt return
        fCuboid(context, tools + "cavity", {
                    "corner1" : vector(xMin - e, -R, zBot - e),
                    "corner2" : vector(xMax + e, R, -t)
                });

        // Belt slot through the floor
        const slotHalf = BELT_WIDTH / 2 + BELT_SLOT_CLEARANCE;
        fCuboid(context, tools + "slot", {
                    "corner1" : vector(-halfC, -slotHalf, zBot - e),
                    "corner2" : vector(halfC, slotHalf, R)
                });

        // Pulley pockets, open out the ends so balls leave over the pulley
        const pocketHalf = PULLEY_WIDTH / 2 + PULLEY_CLEARANCE;
        fCuboid(context, tools + "pocketPos", {
                    "corner1" : vector(halfC - pulleyRoom, -pocketHalf, zBot - e),
                    "corner2" : vector(xMax + e, pocketHalf, R)
                });
        fCuboid(context, tools + "pocketNeg", {
                    "corner1" : vector(xMin - e, -pocketHalf, zBot - e),
                    "corner2" : vector(-halfC + pulleyRoom, pocketHalf, R)
                });

        // ------------------------------------------------------------------
        // Shaft holes
        // ------------------------------------------------------------------
        const hasMotor = definition.motor != MotorType.NONE;
        const driveSign = (hasMotor && definition.motorOtherEnd) ? -1 : 1;
        const motorSide = (hasMotor && definition.motorOtherSide) ? -1 : 1;
        const xDrive = driveSign * halfC;
        const xIdler = -driveSign * halfC;

        // Idler: bearing through both skirts
        fCylinder(context, tools + "idlerShaft", {
                    "bottomCenter" : vector(xIdler, -halfW - e, zAxis),
                    "topCenter" : vector(xIdler, halfW + e, zAxis),
                    "radius" : bearingR
                });

        // Drive: bearing on the far side
        fCylinder(context, tools + "driveFar", {
                    "bottomCenter" : vector(xDrive, 0 * meter, zAxis),
                    "topCenter" : vector(xDrive, -motorSide * (halfW + e), zAxis),
                    "radius" : bearingR
                });

        // Drive: motor side
        const yIn = motorSide * (R - e);
        const yOut = motorSide * (halfW + e);
        if (definition.motor == MotorType.NONE)
        {
            fCylinder(context, tools + "driveNear", {
                        "bottomCenter" : vector(xDrive, 0 * meter, zAxis),
                        "topCenter" : vector(xDrive, yOut, zAxis),
                        "radius" : bearingR
                    });
        }
        else if (definition.motor == MotorType.SERVO)
        {
            // Servo body sits toward the middle of the trough
            const xc = xDrive - driveSign * SERVO_SPLINE_OFFSET;
            fCuboid(context, tools + "servoCutout", {
                        "corner1" : vector(xc - SERVO_BODY_LENGTH / 2, yIn, zAxis - SERVO_BODY_WIDTH / 2),
                        "corner2" : vector(xc + SERVO_BODY_LENGTH / 2, yOut, zAxis + SERVO_BODY_WIDTH / 2)
                    });
            for (var sx in [-1, 1])
            {
                for (var sz in [-1, 1])
                {
                    const hx = xc + sx * SERVO_TAB_HOLE_SPACING_L / 2;
                    const hz = zAxis + sz * SERVO_TAB_HOLE_SPACING_W / 2;
                    fCylinder(context, tools + ("servoHole" ~ (sx > 0 ? "P" : "N") ~ (sz > 0 ? "P" : "N")), {
                                "bottomCenter" : vector(hx, yIn, hz),
                                "topCenter" : vector(hx, yOut, hz),
                                "radius" : SERVO_TAB_HOLE_DIAMETER / 2
                            });
                }
            }
        }
        else
        {
            const m = FACE_MOTORS[definition.motor];
            fCylinder(context, tools + "driveNear", {
                        "bottomCenter" : vector(xDrive, 0 * meter, zAxis),
                        "topCenter" : vector(xDrive, yOut, zAxis),
                        "radius" : m.hubDia / 2
                    });
            const rbc = m.boltCircle / 2;
            for (var i = 0; i < m.holeCount; i += 1)
            {
                const a = m.holeAngle + i * (360 * degree) / m.holeCount;
                const hx = xDrive + rbc * cos(a);
                const hz = zAxis + rbc * sin(a);
                fCylinder(context, tools + ("motorHole" ~ i), {
                            "bottomCenter" : vector(hx, yIn, hz),
                            "topCenter" : vector(hx, yOut, hz),
                            "radius" : MOUNT_HOLE_DIAMETER / 2
                        });
            }
        }

        // ------------------------------------------------------------------
        // End mounting holes (through both skirts, near each end)
        // ------------------------------------------------------------------
        const mountZ = zBot + MOUNT_HOLE_HEIGHT;
        for (var s in [-1, 1])
        {
            for (var k = 0; k < MOUNT_HOLES_PER_END; k += 1)
            {
                const hx = s * (halfC - MOUNT_HOLE_INSET - k * MOUNT_HOLE_SPACING);
                fCylinder(context, tools + ("mount" ~ (s > 0 ? "P" : "N") ~ k), {
                            "bottomCenter" : vector(hx, -halfW - e, mountZ),
                            "topCenter" : vector(hx, halfW + e, mountZ),
                            "radius" : MOUNT_HOLE_DIAMETER / 2
                        });
            }
        }

        // ------------------------------------------------------------------
        // Cut everything out of the block
        // ------------------------------------------------------------------
        opBoolean(context, id + "cut", {
                    "tools" : qCreatedBy(tools, EntityType.BODY),
                    "targets" : qCreatedBy(id + "body", EntityType.BODY),
                    "operationType" : BooleanOperationType.SUBTRACTION
                });

        // ------------------------------------------------------------------
        // Optional placement on a mate connector
        // ------------------------------------------------------------------
        if (size(evaluateQuery(context, definition.placement)) > 0)
        {
            const cs = evMateConnector(context, { "mateConnector" : definition.placement });
            opTransform(context, id + "place", {
                        "bodies" : qCreatedBy(id + "body", EntityType.BODY),
                        "transform" : toWorld(cs)
                    });
        }

        setVariable(context, "conveyorCenterDistance", centerDist);
        setVariable(context, "conveyorPulleyPitchDiameter", pitchDia);
        setVariable(context, "conveyorShaftHeight", zAxis);

        reportFeatureInfo(context, id,
            "Shaft center distance " ~ toString(roundToPrecision(centerDist / millimeter, 2)) ~ " mm, " ~
            "pulley pitch dia " ~ toString(roundToPrecision(pitchDia / millimeter, 2)) ~ " mm, " ~
            "overall length " ~ toString(roundToPrecision((xMax - xMin) / millimeter, 1)) ~ " mm");
    });
