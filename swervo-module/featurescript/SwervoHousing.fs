FeatureScript 2491;
import(path : "onshape/std/common.fs", version : "2491.0");
// ^ Replace the two lines above with the two lines Onshape puts at the top of a
//   new Feature Studio, so the version numbers match your Onshape.
//   Put this in its own Feature Studio (not the same one as Swervo fork).

/*
 * Swervo housing: the parts that don't turn with steering, plus placeholders for
 * the pulleys and drive gears. Uses the same coordinates as the Swervo fork
 * feature (Z up from the floor, steering axis = Z), so with both at their
 * defaults they line up.
 *
 * Bottom to top along the steering axis:
 *   fork top -> lower 6003 (held in the lower plate; locating) -> steering pulley
 *   (its hub clamps the lower 6003's inner ring from above) -> upper 6003 (in the
 *   top plate; floats on the tube) -> drive gear on the hex -> 608 in the hex bridge.
 *
 * The drive motor hangs upside down under the top plate (output up) beside the
 * module, and the servo hangs upside down in a bracket on the other side that slides
 * in slots in the top plate to tension the steering belt. Their
 * distances from the axis come from the drive gears and the steering belt, and
 * the feature checks they clear the circle the wheels sweep.
 *
 * Sizes marked (measure) are guesses: check them against your parts.
 */

const LEN_SMALL = { (millimeter) : [0, 2, 50] } as LengthBoundSpec;
const Z_BOUNDS = { (millimeter) : [10, 70.5, 400] } as LengthBoundSpec;
const TOP_Z_BOUNDS = { (millimeter) : [10, 105, 400] } as LengthBoundSpec;
const THICK_BOUNDS = { (millimeter) : [3, 12, 40] } as LengthBoundSpec;
const SEAT_BOUNDS = { (millimeter) : [-0.5, 0.1, 1] } as LengthBoundSpec;
const MODULE_BOUNDS = { (millimeter) : [0.5, 1.25, 5] } as LengthBoundSpec;
const TEETH_BOUNDS = { (unitless) : [10, 42, 150] } as IntegerBoundSpec;
const PULLEY_TEETH_BOUNDS = { (unitless) : [12, 36, 120] } as IntegerBoundSpec;
const FACE_BOUNDS = { (millimeter) : [3, 8, 30] } as LengthBoundSpec;
const BELT_BOUNDS = { (millimeter) : [3, 6, 30] } as LengthBoundSpec;
const ANGLE_BOUNDS = { (degree) : [-360, 0, 360] } as AngleBoundSpec;
const SERVO_ANGLE_BOUNDS = { (degree) : [-360, 180, 360] } as AngleBoundSpec;
const DIST_BOUNDS = { (millimeter) : [20, 46, 200] } as LengthBoundSpec;
const MOTOR_D_BOUNDS = { (millimeter) : [20, 37, 80] } as LengthBoundSpec;
const BOSS_BOUNDS = { (millimeter) : [5, 22, 60] } as LengthBoundSpec;
const BC_BOUNDS = { (millimeter) : [10, 32, 80] } as LengthBoundSpec;
const OUT_BC_BOUNDS = { (millimeter) : [6, 16, 40] } as LengthBoundSpec;
const OUT_COUNT_BOUNDS = { (unitless) : [2, 5, 12] } as IntegerBoundSpec;
const OUT_RISE_BOUNDS = { (millimeter) : [-10, 6, 20] } as LengthBoundSpec;
const HORN_D_BOUNDS = { (millimeter) : [8, 20, 40] } as LengthBoundSpec;
const HORN_T_BOUNDS = { (millimeter) : [0.5, 2.5, 8] } as LengthBoundSpec;
const HORN_BC_BOUNDS = { (millimeter) : [4, 14, 36] } as LengthBoundSpec;
const HORN_SCREW_L_BOUNDS = { (millimeter) : [3, 8, 30] } as LengthBoundSpec;
const HORN_SCREW_D_BOUNDS = { (millimeter) : [1, 2.4, 5] } as LengthBoundSpec;
const HORN_HEAD_BOUNDS = { (millimeter) : [2, 4.5, 10] } as LengthBoundSpec;
const HORN_SCREWS_BOUNDS = { (unitless) : [2, 4, 8] } as IntegerBoundSpec;
const GT2_ADJ_BOUNDS = { (millimeter) : [-0.3, 0.05, 0.5] } as LengthBoundSpec;
const HEX_BOUNDS = { (millimeter) : [3, 5, 10] } as LengthBoundSpec;
const FIT_BOUNDS = { (millimeter) : [0, 0.15, 1] } as LengthBoundSpec;
const HOLE_BOUNDS = { (millimeter) : [1, 3.4, 10] } as LengthBoundSpec;
const INSERT_BOUNDS = { (millimeter) : [2, 4.0, 10] } as LengthBoundSpec;
const SWEEP_BOUNDS = { (millimeter) : [10, 31.5, 150] } as LengthBoundSpec;
const SERVO_L_BOUNDS = { (millimeter) : [10, 40.7, 100] } as LengthBoundSpec;
const SERVO_W_BOUNDS = { (millimeter) : [5, 19.7, 60] } as LengthBoundSpec;
const SERVO_OFFSET_BOUNDS = { (millimeter) : [0, 10.2, 60] } as LengthBoundSpec;
const TAB_SPACING_BOUNDS = { (millimeter) : [10, 49.5, 120] } as LengthBoundSpec;
const TAB_ACROSS_BOUNDS = { (millimeter) : [2, 10, 40] } as LengthBoundSpec;
const TAB_DROP_BOUNDS = { (millimeter) : [2, 17, 60] } as LengthBoundSpec;
const SENSOR_HOLES_BOUNDS = { (millimeter) : [5, 17, 50] } as LengthBoundSpec;
const SENSOR_GAP_BOUNDS = { (millimeter) : [1, 4, 20] } as LengthBoundSpec;
const BACKLASH_BOUNDS = { (millimeter) : [0, 0.1, 1] } as LengthBoundSpec;
const SLIDE_BOUNDS = { (millimeter) : [0, 3, 20] } as LengthBoundSpec;
const MAX_TEETH_BOUNDS = { (unitless) : [12, 72, 120] } as IntegerBoundSpec;
const POST_BOUNDS = { (millimeter) : [20, 44, 100] } as LengthBoundSpec;
const POST_Y_BOUNDS = { (millimeter) : [20, 60, 100] } as LengthBoundSpec;

// Bearings.
const B6003_OD = 35 * millimeter;
const B6003_W = 10 * millimeter;
const B6003_INNER_RING_OD = 21 * millimeter;
const B608_OD = 22 * millimeter;
const B608_W = 7 * millimeter;
const B608_INNER_RACE = 12 * millimeter;
const TUBE_D = 17 * millimeter;
const GT2_PITCH = 2 * millimeter;

annotation { "Feature Type Name" : "Swervo housing",
             "Feature Type Description" : "Plates, bearing seats, motor and servo mounts, hex bridge, pulley and drive gear placeholders" }
export const swervoHousing = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Group Name" : "Stack", "Collapsed By Default" : false }
        {
            annotation { "Name" : "Lower 6003 bottom height (from Swervo fork's info)" }
            isLength(definition.lowerBearingZ, Z_BOUNDS);
            annotation { "Name" : "Top plate underside height (clears the inverted motor)" }
            isLength(definition.topPlateZ, TOP_Z_BOUNDS);
            annotation { "Name" : "Top plate thickness" }
            isLength(definition.topPlateThickness, THICK_BOUNDS);
            annotation { "Name" : "Bearing lip thickness" }
            isLength(definition.lip, LEN_SMALL);
            annotation { "Name" : "Bearing seat oversize (diameter)" }
            isLength(definition.seatOversize, SEAT_BOUNDS);
            annotation { "Name" : "Steering sweep radius (from Swervo fork's info)" }
            isLength(definition.sweepRadius, SWEEP_BOUNDS);
            annotation { "Name" : "Lower plate post spacing in X (along the motor and servo)" }
            isLength(definition.postSpacing, POST_BOUNDS);
            annotation { "Name" : "Lower plate post spacing in Y" }
            isLength(definition.postSpacingY, POST_Y_BOUNDS);
        }
        annotation { "Group Name" : "Drive (motor beside the module)", "Collapsed By Default" : false }
        {
            annotation { "Name" : "Drive gear module" }
            isLength(definition.driveModule, MODULE_BOUNDS);
            annotation { "Name" : "Gear teeth on the hex shaft" }
            isInteger(definition.shaftGearTeeth, TEETH_BOUNDS);
            annotation { "Name" : "Gear teeth on the motor" }
            isInteger(definition.motorGearTeeth, TEETH_BOUNDS);
            annotation { "Name" : "Drive gear face width" }
            isLength(definition.driveFace, FACE_BOUNDS);
            annotation { "Name" : "Hex shaft across flats" }
            isLength(definition.hexAcrossFlats, HEX_BOUNDS);
            annotation { "Name" : "Hex bore clearance" }
            isLength(definition.hexClearance, FIT_BOUNDS);
            annotation { "Name" : "Drive gear backlash (tooth thinning for printing)" }
            isLength(definition.backlash, BACKLASH_BOUNDS);
            annotation { "Name" : "Motor direction from the axis" }
            isAngle(definition.motorAngle, ANGLE_BOUNDS);
            annotation { "Name" : "Motor body diameter (measure)" }
            isLength(definition.motorDiameter, MOTOR_D_BOUNDS);
            annotation { "Name" : "Gearbox turning output disc diameter (measure)" }
            isLength(definition.motorBoss, BOSS_BOUNDS);
            annotation { "Name" : "Gearbox bolt circle (6 x M3)" }
            isLength(definition.motorBoltCircle, BC_BOUNDS);
            annotation { "Name" : "Output: tapped M3 holes in the turning part" }
            isInteger(definition.outputBolts, OUT_COUNT_BOUNDS);
            annotation { "Name" : "Output: their bolt circle (measure)" }
            isLength(definition.outputBoltCircle, OUT_BC_BOUNDS);
            annotation { "Name" : "Output: angle of the first hole" }
            isAngle(definition.outputBoltAngle, ANGLE_BOUNDS);
            annotation { "Name" : "Output face height above the mounting face (measure; minus if sunk)" }
            isLength(definition.outputRise, OUT_RISE_BOUNDS);
        }
        annotation { "Group Name" : "Steering (servo beside the module)", "Collapsed By Default" : false }
        {
            annotation { "Name" : "Module pulley teeth (GT2)" }
            isInteger(definition.modulePulleyTeeth, PULLEY_TEETH_BOUNDS);
            annotation { "Name" : "Servo pulley teeth (GT2)" }
            isInteger(definition.servoPulleyTeeth, PULLEY_TEETH_BOUNDS);
            annotation { "Name" : "Servo bracket and posts leave room for servo pulleys up to (teeth)" }
            isInteger(definition.maxServoPulleyTeeth, MAX_TEETH_BOUNDS);
            annotation { "Name" : "Belt width" }
            isLength(definition.beltWidth, BELT_BOUNDS);
            annotation { "Name" : "GT2 groove oversize (printing tweak)" }
            isLength(definition.gt2Adjust, GT2_ADJ_BOUNDS);
            annotation { "Name" : "Servo direction from the axis" }
            isAngle(definition.servoAngle, SERVO_ANGLE_BOUNDS);
            annotation { "Name" : "Servo shaft distance from the axis (sets the belt length)" }
            isLength(definition.servoDistance, DIST_BOUNDS);
            annotation { "Name" : "Servo bracket slide each way (belt tension)" }
            isLength(definition.servoSlide, SLIDE_BOUNDS);
            annotation { "Name" : "Servo body length" }
            isLength(definition.servoLength, SERVO_L_BOUNDS);
            annotation { "Name" : "Servo body width" }
            isLength(definition.servoWidth, SERVO_W_BOUNDS);
            annotation { "Name" : "Servo shaft distance from the body's end" }
            isLength(definition.servoShaftOffset, SERVO_OFFSET_BOUNDS);
            annotation { "Name" : "Servo tab hole spacing (along the body)" }
            isLength(definition.servoTabSpacing, TAB_SPACING_BOUNDS);
            annotation { "Name" : "Servo tab hole spacing (across the body)" }
            isLength(definition.servoTabAcross, TAB_ACROSS_BOUNDS);
            annotation { "Name" : "Spline top to underside of tabs (measure)" }
            isLength(definition.servoTabDrop, TAB_DROP_BOUNDS);
            annotation { "Name" : "Round servo horn diameter (measure)" }
            isLength(definition.hornDiameter, HORN_D_BOUNDS);
            annotation { "Name" : "Horn disc thickness (measure)" }
            isLength(definition.hornThickness, HORN_T_BOUNDS);
            annotation { "Name" : "Horn holes used for screws: bolt circle (measure)" }
            isLength(definition.hornBoltCircle, HORN_BC_BOUNDS);
            annotation { "Name" : "Horn screws (the small self-tappers from the servo kit)" }
            isInteger(definition.hornScrews, HORN_SCREWS_BOUNDS);
            annotation { "Name" : "Horn screw length under the head (measure)" }
            isLength(definition.hornScrewLength, HORN_SCREW_L_BOUNDS);
            annotation { "Name" : "Horn screw clearance hole (measure the thread)" }
            isLength(definition.hornScrewHole, HORN_SCREW_D_BOUNDS);
            annotation { "Name" : "Horn screw head diameter (measure)" }
            isLength(definition.hornScrewHeadD, HORN_HEAD_BOUNDS);
            annotation { "Name" : "AS5600 board hole spacing (measure)" }
            isLength(definition.sensorHoleSpacing, SENSOR_HOLES_BOUNDS);
            annotation { "Name" : "Pulley top to sensor pad (board + chip + air gap)" }
            isLength(definition.sensorStandoff, SENSOR_GAP_BOUNDS);
        }
        annotation { "Group Name" : "Fasteners", "Collapsed By Default" : true }
        {
            annotation { "Name" : "M3 clearance hole" }
            isLength(definition.clearanceHole, HOLE_BOUNDS);
            annotation { "Name" : "M3 heat-set insert hole" }
            isLength(definition.insertHole, INSERT_BOUNDS);
        }
    }
    {
        const mm = millimeter;
        const lowerZ = definition.lowerBearingZ;
        const lip = definition.lip;
        const seatR = (B6003_OD + definition.seatOversize) / 2;
        const lipHoleR = B6003_INNER_RING_OD / 2 + 0.5 * mm;      // clears the spinning inner ring

        // ---- Steering pulley level --------------------------------------------------------
        const flange = 1.5 * mm;
        const pulleyPd = definition.modulePulleyTeeth * GT2_PITCH / PI;
        const servoPd = definition.servoPulleyTeeth * GT2_PITCH / PI;
        const lowerPlateTop = lowerZ + B6003_W + lip;
        const pulleyBottom = lowerPlateTop + 1 * mm;               // toothed part starts here
        const pulleyTop = pulleyBottom + definition.beltWidth + 2 * flange;
        const topZ = definition.topPlateZ;
        const topPlateTop = topZ + definition.topPlateThickness;
        const clampH = 7 * mm;                                      // clamping hub on top of the module pulley
        if (pulleyTop + clampH + 1 * mm > topZ)
            throw regenError("The steering pulley and its clamp don't fit under the top plate: raise the top plate.", ["topPlateZ"]);
        if (definition.topPlateThickness < B6003_W + lip)
            throw regenError("The top plate must be at least the 6003's width plus the lip.", ["topPlateThickness", "lip"]);

        // ---- Motor and servo positions -------------------------------------------------------
        const driveC = definition.driveModule * (definition.shaftGearTeeth + definition.motorGearTeeth) / 2;
        const motorXY = vector(driveC * cos(definition.motorAngle), driveC * sin(definition.motorAngle));
        const motorClear = driveC - definition.motorDiameter / 2 - definition.sweepRadius;
        if (motorClear < 1 * mm)
            throw regenError("The motor would hit the wheels as they steer (" ~ toString(roundToPrecision(motorClear / mm, 1)) ~
                " mm): use more drive gear teeth.", ["shaftGearTeeth", "motorGearTeeth"]);
        const travel = definition.servoSlide;
        const servoClear = definition.servoDistance - travel - definition.servoWidth / 2 - definition.sweepRadius;
        if (servoClear < 1 * mm)
            throw regenError("The servo would hit the wheels as they steer: move it further out.", ["servoDistance"]);
        const sa = definition.servoAngle;
        const servoXY = vector(definition.servoDistance * cos(sa), definition.servoDistance * sin(sa));
        // Belt length for these pulleys at this distance (open belt).
        const c = definition.servoDistance;
        const beltLength = openBeltLength(pulleyPd, servoPd, c);
        const beltShortest = openBeltLength(pulleyPd, servoPd, c - travel);   // the bracket slides +/- travel
        const beltLongest = openBeltLength(pulleyPd, servoPd, c + travel);
        if (definition.servoPulleyTeeth > definition.maxServoPulleyTeeth)
            throw regenError("The servo pulley is bigger than the bracket leaves room for.", ["servoPulleyTeeth", "maxServoPulleyTeeth"]);
        const maxServoPd = definition.maxServoPulleyTeeth * GT2_PITCH / PI;
        const maxServoFl = (maxServoPd - 0.508 * mm) / 2 + 1.8 * mm;          // flange radius of the biggest pulley

        // ---- Lower plate (with posts up to the top plate) -----------------------------------------
        const halfX = definition.postSpacing / 2 + 7 * mm;
        const halfY = definition.postSpacingY / 2 + 7 * mm;
        const psX = definition.postSpacing / 2;
        const psY = definition.postSpacingY / 2;
        const postR = 5 * mm;
        // The lower plate sits at the height of the servo's and motor's upper bodies: keep it clear
        // of both (the servo slid all the way in).
        const servoDir = vector(cos(definition.servoAngle), sin(definition.servoAngle));
        const motorDir = vector(cos(definition.motorAngle), sin(definition.motorAngle));
        if (definition.servoDistance - travel - definition.servoWidth / 2 - 1 * mm < halfX * abs(servoDir[0]) + halfY * abs(servoDir[1]))
            throw regenError("The lower plate would hit the servo: use a smaller post spacing or move the servo out.", ["postSpacing", "postSpacingY", "servoDistance"]);
        if (driveC - definition.motorDiameter / 2 - 1 * mm < halfX * abs(motorDir[0]) + halfY * abs(motorDir[1]))
            throw regenError("The lower plate would hit the motor: use a smaller post spacing.", ["postSpacing", "postSpacingY"]);
        // Posts against the belt (both ratios the bracket allows, slid in and out), the servo pulley and the motor.
        var postClear = 1000 * mm;
        for (var corner in [[1, 1], [1, -1], [-1, 1], [-1, -1]])
        {
            // Post centre in the servo's frame: +X towards the servo.
            const wx = corner[0] * psX;
            const wy = corner[1] * psY;
            const lx = wx * cos(definition.servoAngle) + wy * sin(definition.servoAngle);
            const ly = -wx * sin(definition.servoAngle) + wy * cos(definition.servoAngle);
            for (var spd in [servoPd, maxServoPd])
            {
                for (var cc in [c - travel, c + travel])
                {
                    postClear = min(postClear, beltPointClearance(lx, ly, pulleyPd / 2, spd / 2, cc) - postR - 1.1 * mm);
                    postClear = min(postClear, sqrt((lx - cc) * (lx - cc) + ly * ly) - postR - ((spd - 0.508 * mm) / 2 + 1.8 * mm));
                }
            }
            postClear = min(postClear, sqrt((wx - motorXY[0]) * (wx - motorXY[0]) + (wy - motorXY[1]) * (wy - motorXY[1])) -
                    postR - definition.motorDiameter / 2);
        }
        if (postClear < 1 * mm)
            throw regenError("A post would hit the steering belt, the servo pulley or the motor (" ~
                toString(roundToPrecision(postClear / mm, 1)) ~ " mm): change the post spacing.", ["postSpacing", "postSpacingY"]);
        fCuboid(context, id + "lowerPlate", {
                "corner1" : vector(-halfX, -halfY, lowerZ),
                "corner2" : vector(halfX, halfY, lowerPlateTop)
        });
        var lowerParts = [qCreatedBy(id + "lowerPlate", EntityType.BODY)];
        var postHoles = [];
        var topPostHoles = [];
        for (var corner in [[1, 1], [1, -1], [-1, 1], [-1, -1]])
        {
            const tag = "post" ~ (corner[0] > 0 ? "P" : "N") ~ (corner[1] > 0 ? "P" : "N");
            const px = corner[0] * psX;
            const py = corner[1] * psY;
            fCylinder(context, id + tag, {
                    "bottomCenter" : vector(px, py, lowerPlateTop - 1 * mm),
                    "topCenter" : vector(px, py, topZ),
                    "radius" : 5 * mm
            });
            lowerParts = append(lowerParts, qCreatedBy(id + tag, EntityType.BODY));
            fCylinder(context, id + (tag ~ "Insert"), {
                    "bottomCenter" : vector(px, py, topZ - 6 * mm),
                    "topCenter" : vector(px, py, topZ + 1 * mm),
                    "radius" : definition.insertHole / 2
            });
            postHoles = append(postHoles, qCreatedBy(id + (tag ~ "Insert"), EntityType.BODY));
            fCylinder(context, id + (tag ~ "Screw"), {
                    "bottomCenter" : vector(px, py, topZ - 1 * mm),
                    "topCenter" : vector(px, py, topPlateTop + 1 * mm),
                    "radius" : definition.clearanceHole / 2
            });
            topPostHoles = append(topPostHoles, qCreatedBy(id + (tag ~ "Screw"), EntityType.BODY));
        }
        opBoolean(context, id + "lowerUnion", { "tools" : qUnion(lowerParts), "operationType" : BooleanOperationType.UNION });
        const lowerPlate = qUnion(lowerParts);
        // 6003 seat from below, lip on top pressing the outer ring down.
        fCylinder(context, id + "lowerSeat", {
                "bottomCenter" : vector(0 * mm, 0 * mm, lowerZ - 1 * mm),
                "topCenter" : vector(0 * mm, 0 * mm, lowerZ + B6003_W),
                "radius" : seatR
        });
        fCylinder(context, id + "lowerLipHole", {
                "bottomCenter" : vector(0 * mm, 0 * mm, lowerZ),
                "topCenter" : vector(0 * mm, 0 * mm, lowerPlateTop + 1 * mm),
                "radius" : lipHoleR
        });
        opBoolean(context, id + "lowerCuts", {
                "tools" : qUnion(concatenateArrays([[qCreatedBy(id + "lowerSeat", EntityType.BODY), qCreatedBy(id + "lowerLipHole", EntityType.BODY)], postHoles])),
                "targets" : lowerPlate,
                "operationType" : BooleanOperationType.SUBTRACTION
        });
        setProperty(context, { "entities" : lowerPlate, "propertyType" : PropertyType.NAME, "value" : "Lower plate (lower 6003, posts)" });

        // ---- Servo bracket: its own part, built at angle 0 (servo on +X) then turned to servoAngle ----
        // Local frame: +X away from the module, +Y along the servo body. It hangs from the top plate
        // on two M3s (heat-set inserts in the top of its back wall) that pass through slots in the
        // plate, so the servo, its pulley and the AS5600 all slide together to tension the belt.
        const d = definition.servoDistance;
        const sw = definition.servoWidth;
        const yEndA = -definition.servoShaftOffset;                   // body from yEndA to yEndB
        const yEndB = definition.servoLength - definition.servoShaftOffset;
        const yMid = (yEndA + yEndB) / 2;
        // The round horn goes on the spline first; the pulley sits over it (horn in a pocket underneath).
        const splineTop = pulleyBottom - definition.hornThickness - 0.8 * mm;
        const mountTop = splineTop - definition.servoTabDrop;         // tabs rest on this
        const mountBottom = mountTop - 4 * mm;
        const tabHalf = definition.servoTabSpacing / 2;
        const plateHalfY = tabHalf + 6 * mm;
        const plateHalfX = max(sw / 2 + 5 * mm, definition.servoTabAcross / 2 + 4 * mm);
        // Back wall, clear of the servo body and of the biggest servo pulley the bracket allows.
        const wallIn = d + max(sw / 2 + 1 * mm, maxServoFl + 1.5 * mm);
        const xOut = wallIn + 8 * mm;                                 // thick enough for the inserts
        const wallScrewX = (wallIn + xOut) / 2;
        const wallScrewYs = [yMid - plateHalfY + 5 * mm, yMid + plateHalfY - 5 * mm];
        // The mount is at the height of the fork's top plate: keep its inner edge outside the
        // circle the fork and wheels sweep, even slid all the way in (if that leaves only a
        // sliver beside the servo, drop it).
        var mountInnerX = max(d - plateHalfX, definition.sweepRadius + 1 * mm + travel);
        if (d - sw / 2 - 0.3 * mm - mountInnerX < 2 * mm)
            mountInnerX = max(mountInnerX, d - sw / 2 - 0.3 * mm);
        if (mountInnerX > d - definition.servoTabAcross / 2 - 3 * mm)
            throw regenError("The servo's mounting screws would be inside the circle the fork sweeps: move the servo out.", ["servoDistance"]);
        fCuboid(context, id + "servoMount", {
                "corner1" : vector(mountInnerX, yMid - plateHalfY, mountBottom),
                "corner2" : vector(xOut, yMid + plateHalfY, mountTop)
        });
        // Back wall up to the top plate, on the side away from the module (clear of the belt).
        fCuboid(context, id + "servoWall", {
                "corner1" : vector(wallIn, yMid - plateHalfY, mountBottom),
                "corner2" : vector(xOut, yMid + plateHalfY, topZ)
        });
        // AS5600 pad above the servo pulley, also up against the top plate.
        const padBottom = pulleyTop + definition.sensorStandoff;
        fCuboid(context, id + "sensorPad", {
                "corner1" : vector(d - 6 * mm, -definition.sensorHoleSpacing / 2 - 4 * mm, padBottom),
                "corner2" : vector(xOut, definition.sensorHoleSpacing / 2 + 4 * mm, topZ)
        });
        opBoolean(context, id + "bracketUnion", {
                "tools" : qUnion([qCreatedBy(id + "servoMount", EntityType.BODY), qCreatedBy(id + "servoWall", EntityType.BODY),
                        qCreatedBy(id + "sensorPad", EntityType.BODY)]),
                "operationType" : BooleanOperationType.UNION
        });
        const bracket = qUnion([qCreatedBy(id + "servoMount", EntityType.BODY), qCreatedBy(id + "servoWall", EntityType.BODY),
                qCreatedBy(id + "sensorPad", EntityType.BODY)]);
        // Servo body cut-out, tab holes, sensor holes, and room for the servo pulley.
        fCuboid(context, id + "servoCut", {
                "corner1" : vector(d - sw / 2 - 0.3 * mm, yEndA - 0.3 * mm, mountBottom - 1 * mm),
                "corner2" : vector(d + sw / 2 + 0.3 * mm, yEndB + 0.3 * mm, mountTop + 1 * mm)
        });
        var bracketCuts = [qCreatedBy(id + "servoCut", EntityType.BODY)];
        var k = 0;
        for (var ty in [yMid - tabHalf, yMid + tabHalf])
        {
            for (var tx in [d - definition.servoTabAcross / 2, d + definition.servoTabAcross / 2])
            {
                fCylinder(context, id + ("tabHole" ~ toString(k)), {
                        "bottomCenter" : vector(tx, ty, mountBottom - 1 * mm),
                        "topCenter" : vector(tx, ty, mountTop + 1 * mm),
                        "radius" : definition.insertHole / 2
                });
                bracketCuts = append(bracketCuts, qCreatedBy(id + ("tabHole" ~ toString(k)), EntityType.BODY));
                k += 1;
            }
        }
        for (var sy in [-definition.sensorHoleSpacing / 2, definition.sensorHoleSpacing / 2])
        {
            fCylinder(context, id + ("sensorHole" ~ toString(k)), {
                    "bottomCenter" : vector(d, sy, padBottom - 1 * mm),
                    "topCenter" : vector(d, sy, padBottom + 5 * mm),
                    "radius" : 0.9 * mm          // M2 pilot
            });
            bracketCuts = append(bracketCuts, qCreatedBy(id + ("sensorHole" ~ toString(k)), EntityType.BODY));
            k += 1;
        }
        fCylinder(context, id + "servoPulleyRoom", {
                "bottomCenter" : vector(d, 0 * mm, mountTop),
                "topCenter" : vector(d, 0 * mm, padBottom),
                "radius" : maxServoFl + 1.5 * mm
        });
        bracketCuts = append(bracketCuts, qCreatedBy(id + "servoPulleyRoom", EntityType.BODY));
        for (var j = 0; j < 2; j += 1)
        {
            fCylinder(context, id + ("wallInsert" ~ toString(j)), {
                    "bottomCenter" : vector(wallScrewX, wallScrewYs[j], topZ - 6 * mm),
                    "topCenter" : vector(wallScrewX, wallScrewYs[j], topZ + 1 * mm),
                    "radius" : definition.insertHole / 2
            });
            bracketCuts = append(bracketCuts, qCreatedBy(id + ("wallInsert" ~ toString(j)), EntityType.BODY));
        }
        opBoolean(context, id + "bracketCuts", {
                "tools" : qUnion(bracketCuts), "targets" : bracket, "operationType" : BooleanOperationType.SUBTRACTION
        });
        opTransform(context, id + "bracketTurn", { "bodies" : bracket, "transform" : rotationAround(line(vector(0, 0, 0) * meter, vector(0, 0, 1)), sa) });
        setProperty(context, { "entities" : bracket, "propertyType" : PropertyType.NAME,
                "value" : "Servo bracket (slides for belt tension; servo, pulley and AS5600 move with it)" });
        // Slots in the top plate for the bracket's two screws, along the slide direction.
        var slotTools = [];
        for (var j = 0; j < 2; j += 1)
        {
            const sy = wallScrewYs[j];
            fCuboid(context, id + ("slotMid" ~ toString(j)), {
                    "corner1" : vector(wallScrewX - travel, sy - definition.clearanceHole / 2, topZ - 1 * mm),
                    "corner2" : vector(wallScrewX + travel + 0.001 * mm, sy + definition.clearanceHole / 2, topPlateTop + 1 * mm)
            });
            slotTools = append(slotTools, qCreatedBy(id + ("slotMid" ~ toString(j)), EntityType.BODY));
            for (var e in [-1, 1])
            {
                const tag = "slotEnd" ~ toString(j) ~ (e > 0 ? "P" : "N");
                fCylinder(context, id + tag, {
                        "bottomCenter" : vector(wallScrewX + e * travel, sy, topZ - 1 * mm),
                        "topCenter" : vector(wallScrewX + e * travel, sy, topPlateTop + 1 * mm),
                        "radius" : definition.clearanceHole / 2
                });
                slotTools = append(slotTools, qCreatedBy(id + tag, EntityType.BODY));
            }
        }
        opTransform(context, id + "slotTurn", { "bodies" : qUnion(slotTools), "transform" : rotationAround(line(vector(0, 0, 0) * meter, vector(0, 0, 1)), sa) });

        // ---- Top plate -----------------------------------------------------------------------------
        // Sized to cover the module, the motor (plus its bolts), the servo bracket and the bridge feet.
        const gearOuterShaft = definition.driveModule * (definition.shaftGearTeeth / 2 + 1);
        const legY = gearOuterShaft + 4 * mm;
        var xs = [-halfX, halfX];
        var ys = [-halfY, halfY];
        for (var s in [-1, 1])
        {
            const far = s * (legY + 9 * mm);
            xs = append(xs, -far * sin(definition.motorAngle));
            ys = append(ys, far * cos(definition.motorAngle));
        }
        const motorR = max(definition.motorDiameter / 2, definition.motorBoltCircle / 2 + 4 * mm) + 2 * mm;
        xs = concatenateArrays([xs, [motorXY[0] - motorR, motorXY[0] + motorR]]);
        ys = concatenateArrays([ys, [motorXY[1] - motorR, motorXY[1] + motorR]]);
        for (var cx in [mountInnerX - travel, xOut + travel])
        {
            for (var cy in [yMid - plateHalfY, yMid + plateHalfY])
            {
                xs = append(xs, cx * cos(sa) - cy * sin(sa));
                ys = append(ys, cx * sin(sa) + cy * cos(sa));
            }
        }
        var x0 = xs[0]; var x1 = xs[0]; var y0 = ys[0]; var y1 = ys[0];
        for (var v in xs) { x0 = min(x0, v); x1 = max(x1, v); }
        for (var v in ys) { y0 = min(y0, v); y1 = max(y1, v); }
        fCuboid(context, id + "topPlate", {
                "corner1" : vector(x0, y0, topZ),
                "corner2" : vector(x1, y1, topPlateTop)
        });
        const topPlate = qCreatedBy(id + "topPlate", EntityType.BODY);
        const top = topPlate;
        var topCuts = concatenateArrays([topPostHoles, slotTools]);
        // Upper 6003: seat from below (it floats on the tube), lip on top.
        fCylinder(context, id + "upperSeat", {
                "bottomCenter" : vector(0 * mm, 0 * mm, topZ - 1 * mm),
                "topCenter" : vector(0 * mm, 0 * mm, topZ + B6003_W),
                "radius" : seatR
        });
        fCylinder(context, id + "upperLipHole", {
                "bottomCenter" : vector(0 * mm, 0 * mm, topZ),
                "topCenter" : vector(0 * mm, 0 * mm, topPlateTop + 1 * mm),
                "radius" : lipHoleR
        });
        topCuts = concatenateArrays([topCuts, [qCreatedBy(id + "upperSeat", EntityType.BODY), qCreatedBy(id + "upperLipHole", EntityType.BODY)]]);
        // Motor: output boss and 6 x M3 on the bolt circle (screws from the top into the gearbox).
        fCylinder(context, id + "motorBoss", {
                "bottomCenter" : vector(motorXY[0], motorXY[1], topZ - 1 * mm),
                "topCenter" : vector(motorXY[0], motorXY[1], topPlateTop + 1 * mm),
                "radius" : definition.motorBoss / 2 + 0.5 * mm          // the output disc spins in here
        });
        topCuts = append(topCuts, qCreatedBy(id + "motorBoss", EntityType.BODY));
        for (var i = 0; i < 6; i += 1)
        {
            const a = i * 60 * degree + definition.motorAngle;
            const hx = motorXY[0] + definition.motorBoltCircle / 2 * cos(a);
            const hy = motorXY[1] + definition.motorBoltCircle / 2 * sin(a);
            fCylinder(context, id + ("motorBolt" ~ toString(i)), {
                    "bottomCenter" : vector(hx, hy, topZ - 1 * mm),
                    "topCenter" : vector(hx, hy, topPlateTop + 1 * mm),
                    "radius" : definition.clearanceHole / 2
            });
            topCuts = append(topCuts, qCreatedBy(id + ("motorBolt" ~ toString(i)), EntityType.BODY));
        }
        // Hex bridge legs land on the top plate, at right angles to the motor: insert holes for them.
        for (var s in [-1, 1])
        {
            const lx = -s * (legY + 3 * mm) * sin(definition.motorAngle);
            const ly = s * (legY + 3 * mm) * cos(definition.motorAngle);
            fCylinder(context, id + ("bridgeInsert" ~ (s > 0 ? "P" : "N")), {
                    "bottomCenter" : vector(lx, ly, topPlateTop - 6 * mm),
                    "topCenter" : vector(lx, ly, topPlateTop + 1 * mm),
                    "radius" : definition.insertHole / 2
            });
            topCuts = append(topCuts, qCreatedBy(id + ("bridgeInsert" ~ (s > 0 ? "P" : "N")), EntityType.BODY));
        }
        opBoolean(context, id + "topCuts", { "tools" : qUnion(topCuts), "targets" : top, "operationType" : BooleanOperationType.SUBTRACTION });
        setProperty(context, { "entities" : top, "propertyType" : PropertyType.NAME, "value" : "Top plate (upper 6003, motor, servo bracket slots)" });

        // ---- Hex bridge over the drive gears -------------------------------------------------------
        // Clamp collar on the hex just above the plate, the drive gear resting on it, and a ring on
        // the gear's top pushing on the bridge 608's inner ring: the bevel's upward push ends here.
        const collarZ0 = topPlateTop + 0.5 * mm;
        const collarZ1 = collarZ0 + 7 * mm;
        const gearZ0 = collarZ1;
        const gearZ1 = gearZ0 + definition.driveFace;
        const bridgeZ0 = gearZ1 + 1 * mm;
        const bridgeZ1 = bridgeZ0 + B608_W + 3 * mm;
        var bridgeParts = [];
        for (var s in [-1, 1])
        {
            fCuboid(context, id + ("leg" ~ (s > 0 ? "P" : "N")), {
                    "corner1" : vector(-6 * mm, s > 0 ? legY : -legY - 6 * mm, topPlateTop),
                    "corner2" : vector(6 * mm, s > 0 ? legY + 6 * mm : -legY, bridgeZ1)
            });
            bridgeParts = append(bridgeParts, qCreatedBy(id + ("leg" ~ (s > 0 ? "P" : "N")), EntityType.BODY));
        }
        fCuboid(context, id + "bridgeBeam", {
                "corner1" : vector(-B608_OD / 2 - 3 * mm, -(legY + 6 * mm), bridgeZ0),
                "corner2" : vector(B608_OD / 2 + 3 * mm, legY + 6 * mm, bridgeZ1)
        });
        bridgeParts = append(bridgeParts, qCreatedBy(id + "bridgeBeam", EntityType.BODY));
        opBoolean(context, id + "bridgeUnion", { "tools" : qUnion(bridgeParts), "operationType" : BooleanOperationType.UNION });
        const bridge = qUnion(bridgeParts);
        fCylinder(context, id + "bridgeSeat", {
                "bottomCenter" : vector(0 * mm, 0 * mm, bridgeZ0 - 1 * mm),
                "topCenter" : vector(0 * mm, 0 * mm, bridgeZ0 + B608_W),
                "radius" : (B608_OD + definition.seatOversize) / 2
        });
        fCylinder(context, id + "bridgeHole", {
                "bottomCenter" : vector(0 * mm, 0 * mm, bridgeZ0),
                "topCenter" : vector(0 * mm, 0 * mm, bridgeZ1 + 1 * mm),
                "radius" : B608_INNER_RACE / 2
        });
        var bridgeCuts = [qCreatedBy(id + "bridgeSeat", EntityType.BODY), qCreatedBy(id + "bridgeHole", EntityType.BODY)];
        for (var s in [-1, 1])
        {
            fCylinder(context, id + ("legScrew" ~ (s > 0 ? "P" : "N")), {
                    "bottomCenter" : vector(0 * mm, s * (legY + 3 * mm), topPlateTop - 1 * mm),
                    "topCenter" : vector(0 * mm, s * (legY + 3 * mm), bridgeZ1 + 1 * mm),
                    "radius" : definition.clearanceHole / 2
            });
            bridgeCuts = append(bridgeCuts, qCreatedBy(id + ("legScrew" ~ (s > 0 ? "P" : "N")), EntityType.BODY));
        }
        opBoolean(context, id + "bridgeCuts", { "tools" : qUnion(bridgeCuts), "targets" : bridge, "operationType" : BooleanOperationType.SUBTRACTION });
        opTransform(context, id + "bridgeTurn", { "bodies" : bridge,
                "transform" : rotationAround(line(vector(0, 0, 0) * meter, vector(0, 0, 1)), definition.motorAngle) });
        setProperty(context, { "entities" : bridge, "propertyType" : PropertyType.NAME, "value" : "Hex bridge (608 for the drive shaft)" });

        // ---- Pulleys and drive gears --------------------------------------------------------------
        const zAxis = line(vector(0, 0, 0) * meter, vector(0, 0, 1));
        const steerPlane = plane(vector(0, 0, 0) * meter, vector(0, -1, 0), vector(1, 0, 0));
        const teethZ0 = pulleyBottom + flange;
        const teethZ1 = pulleyTop - flange;
        const moduleOd = pulleyPd - 0.508 * mm;                  // GT2: outside is 0.254 mm in from the pitch line
        const servoOd = servoPd - 0.508 * mm;
        const moduleFl = moduleOd / 2 + 1.8 * mm;
        const servoFl = servoOd / 2 + 1.8 * mm;
        if (definition.servoDistance - moduleFl - max(servoFl, definition.hornDiameter / 2 + 1.2 * mm) < 1 * mm)
            throw regenError("The two pulleys would touch: move the servo out or use smaller pulleys.", ["servoDistance"]);

        // Module pulley: hub down onto the lower 6003's inner ring, toothed part between flanges,
        // then a split clamping hub on top that grips the fork's 17 mm tube.
        const boreR = TUBE_D / 2 + 0.1 * mm;
        const clampR = 14.5 * mm;
        const modulePulley = housingRevolve(context, id + "modulePulley", steerPlane, [
                vector(boreR, lowerZ + B6003_W), vector(B6003_INNER_RING_OD / 2 - 0.3 * mm, lowerZ + B6003_W),
                vector(B6003_INNER_RING_OD / 2 - 0.3 * mm, pulleyBottom), vector(moduleFl, pulleyBottom),
                vector(moduleFl, teethZ0), vector(moduleOd / 2, teethZ0),
                vector(moduleOd / 2, teethZ1), vector(moduleFl, teethZ1),
                vector(moduleFl, pulleyTop), vector(clampR, pulleyTop),
                vector(clampR, pulleyTop + clampH), vector(boreR, pulleyTop + clampH)
        ], zAxis, "Module pulley (" ~ toString(definition.modulePulleyTeeth) ~ "T GT2, clamps the tube)");
        var moduleCuts = gt2Grooves(context, id + "moduleTeeth", vector(0 * mm, 0 * mm), definition.modulePulleyTeeth,
                moduleOd, teethZ0, teethZ1, definition.gt2Adjust);
        const moduleScrewX = boreR + definition.clearanceHole / 2 + 1 * mm;
        moduleCuts = concatenateArrays([moduleCuts, clampCuts(context, id + "moduleClamp", vector(0 * mm, 0 * mm), 0 * degree,
                pulleyTop, pulleyTop + clampH, moduleScrewX, clampR, definition)]);
        opBoolean(context, id + "modulePulleyCuts", { "tools" : qUnion(moduleCuts), "targets" : modulePulley,
                "operationType" : BooleanOperationType.SUBTRACTION });

        // Servo pulley: pocket underneath for the round horn (screw the horn onto the spline first),
        // room for the horn's centre screw head, the kit's self-tappers down into the horn, and a sealed pocket
        // just under the top for the 6 x 2.5 magnet: pause the print and drop it in.
        const servoPulleyPlane = plane(vector(servoXY[0], servoXY[1], 0 * mm), vector(sin(sa), -cos(sa), 0), vector(cos(sa), sin(sa), 0));
        const servoAxis = line(vector(servoXY[0], servoXY[1], 0 * mm), vector(0, 0, 1));
        const hornTop = splineTop + definition.hornThickness;
        const hornPocketR = definition.hornDiameter / 2 + 0.2 * mm;
        const servoBaseR = max(servoFl, hornPocketR + 1.2 * mm);
        const headR = 3.2 * mm;
        const headH = 3 * mm;
        const magnetR = 3.1 * mm;                 // drop-in fit
        const magnetDepth = 2.7 * mm;
        const magnetSkin = 0.6 * mm;              // plastic over the magnet (the sensor reads through it)
        const magnetPocketTop = pulleyTop - magnetSkin;
        const magnetPocketBottom = magnetPocketTop - magnetDepth;
        const servoPulley = housingRevolve(context, id + "servoPulley", servoPulleyPlane, [
                vector(hornPocketR, splineTop), vector(servoBaseR, splineTop),
                vector(servoBaseR, teethZ0), vector(servoOd / 2, teethZ0),
                vector(servoOd / 2, teethZ1), vector(servoFl, teethZ1),
                vector(servoFl, pulleyTop), vector(0 * mm, pulleyTop),
                vector(0 * mm, hornTop + headH), vector(headR, hornTop + headH),
                vector(headR, hornTop), vector(hornPocketR, hornTop)
        ], servoAxis, "Servo pulley (" ~ toString(definition.servoPulleyTeeth) ~ "T GT2, on the round horn; magnet printed in)");
        var servoCuts = gt2Grooves(context, id + "servoTeeth", servoXY, definition.servoPulleyTeeth,
                servoOd, teethZ0, teethZ1, definition.gt2Adjust);
        fCylinder(context, id + "magnetPocket", {
                "bottomCenter" : vector(servoXY[0], servoXY[1], magnetPocketBottom),
                "topCenter" : vector(servoXY[0], servoXY[1], magnetPocketTop),
                "radius" : magnetR
        });
        servoCuts = append(servoCuts, qCreatedBy(id + "magnetPocket", EntityType.BODY));
        // Printed top face up, the pulley's lowest point is the bottom of the horn pocket.
        const magnetPauseZ = magnetPocketTop - splineTop;
        // The kit's screws are short: sink their heads so each one passes through just enough
        // pulley to reach through the horn (tip flush with the horn's underside).
        const hornScrewSeat = hornTop + definition.hornScrewLength - definition.hornThickness;
        if (hornScrewSeat - hornTop < 1.5 * mm)
            throw regenError("The horn screws are too short to hold the pulley (they need at least 1.5 mm of pulley under the head).",
                ["hornScrewLength", "hornThickness"]);
        if (hornScrewSeat > pulleyTop)
            throw regenError("The horn screws are longer than the pulley: their tips would poke out under the horn into the servo.",
                ["hornScrewLength"]);
        const hornScrewHead = pulleyTop - hornScrewSeat;           // depth of the counterbore
        for (var i = 0; i < definition.hornScrews; i += 1)
        {
            const a = sa + 45 * degree + i * 360 / definition.hornScrews * degree;
            const hx = servoXY[0] + definition.hornBoltCircle / 2 * cos(a);
            const hy = servoXY[1] + definition.hornBoltCircle / 2 * sin(a);
            fCylinder(context, id + ("hornScrew" ~ toString(i)), {
                    "bottomCenter" : vector(hx, hy, hornTop - 0.5 * mm), "topCenter" : vector(hx, hy, pulleyTop + 1 * mm),
                    "radius" : definition.hornScrewHole / 2
            });
            fCylinder(context, id + ("hornHead" ~ toString(i)), {
                    "bottomCenter" : vector(hx, hy, hornScrewSeat), "topCenter" : vector(hx, hy, pulleyTop + 1 * mm),
                    "radius" : definition.hornScrewHeadD / 2 + 0.3 * mm
            });
            servoCuts = concatenateArrays([servoCuts, [qCreatedBy(id + ("hornScrew" ~ toString(i)), EntityType.BODY),
                    qCreatedBy(id + ("hornHead" ~ toString(i)), EntityType.BODY)]]);
        }
        opBoolean(context, id + "servoPulleyCuts", { "tools" : qUnion(servoCuts), "targets" : servoPulley,
                "operationType" : BooleanOperationType.SUBTRACTION });

        // Drive shaft parts: clamp collar, drive gear (resting on the collar, ring on top), bridge sleeve.
        const hexTool = definition.hexAcrossFlats + 2 * definition.hexClearance;
        const hexCorner = hexTool / sqrt(3);
        const collarR = 9 * mm;
        const collarScrewX = hexCorner + definition.clearanceHole / 2 + 0.8 * mm;
        fCylinder(context, id + "collar", {
                "bottomCenter" : vector(0 * mm, 0 * mm, collarZ0), "topCenter" : vector(0 * mm, 0 * mm, collarZ1), "radius" : collarR
        });
        const collar = qCreatedBy(id + "collar", EntityType.BODY);
        const rShaft = definition.driveModule * definition.shaftGearTeeth / 2;
        const rMotor = definition.driveModule * definition.motorGearTeeth / 2;
        // Involute spur gears, 20 degree pressure angle. The shaft gear has a tooth pointing at the
        // motor; the motor gear has a gap pointing back, so they mesh as generated.
        const shaftGearTeeth = involuteGear(context, id + "shaftGear", vector(0 * mm, 0 * mm, gearZ0), definition.shaftGearTeeth,
                definition.driveModule, definition.driveFace, definition.motorAngle, definition.backlash);
        fCylinder(context, id + "shaftGearRing", {
                "bottomCenter" : vector(0 * mm, 0 * mm, gearZ1 - 0.5 * mm), "topCenter" : vector(0 * mm, 0 * mm, bridgeZ0),
                "radius" : B608_INNER_RACE / 2 - 0.5 * mm
        });
        const shaftGear = qUnion([shaftGearTeeth, qCreatedBy(id + "shaftGearRing", EntityType.BODY)]);
        opBoolean(context, id + "shaftGearUnion", { "tools" : shaftGear, "operationType" : BooleanOperationType.UNION });
        setProperty(context, { "entities" : shaftGear, "propertyType" : PropertyType.NAME,
                "value" : "Drive gear on the hex (" ~ toString(definition.shaftGearTeeth) ~ "T, ring on top for the 608)" });
        const bridgeSleeve = housingRevolve(context, id + "bridgeSleeve", steerPlane, [
                vector(0 * mm, bridgeZ0), vector(4 * mm, bridgeZ0), vector(4 * mm, bridgeZ0 + B608_W), vector(0 * mm, bridgeZ0 + B608_W)
        ], zAxis, "Hex sleeve (bridge 608)");
        const shaftHexTool = housingHex(context, id + "shaftHex", collarZ0 - 1 * mm, bridgeZ0 + B608_W + 1 * mm, hexTool);
        var collarCuts = clampCuts(context, id + "collarClamp", vector(0 * mm, 0 * mm), 0 * degree,
                collarZ0, collarZ1, collarScrewX, collarR, definition);
        opBoolean(context, id + "collarCuts", { "tools" : qUnion(collarCuts), "targets" : collar,
                "operationType" : BooleanOperationType.SUBTRACTION });
        opBoolean(context, id + "shaftHexCut", { "tools" : shaftHexTool, "targets" : qUnion([collar, shaftGear, bridgeSleeve]),
                "operationType" : BooleanOperationType.SUBTRACTION });
        setProperty(context, { "entities" : collar, "propertyType" : PropertyType.NAME, "value" : "Shaft collar (clamps the hex)" });
        const moduleClampScrew = 2 * sqrt(clampR * clampR - moduleScrewX * moduleScrewX) - 4 * mm;
        const collarClampScrew = 2 * sqrt(collarR * collarR - collarScrewX * collarScrewX) - 4 * mm;

        // Motor gear: bolted straight to the gearbox's turning output face with M3s from the top.
        // A hub reaches down through the top plate to the output face, and a round pilot
        // drops into the output's 5 mm hex socket to centre it.
        const outputFace = topZ + definition.outputRise;
        const hubR = definition.motorBoss / 2 - 0.5 * mm;
        if (hubR + 2 * mm > rMotor - 1.25 * definition.driveModule)
            throw regenError("The motor gear is too small for its hub: use more teeth on the motor gear.", ["motorGearTeeth"]);
        const hubWall = hubR - definition.outputBoltCircle / 2 - definition.clearanceHole / 2;
        if (hubWall < 0.6 * mm - TOLERANCE.zeroLength * meter)
            throw regenError("Only " ~ toString(roundToPrecision(hubWall / mm, 2)) ~ " mm of hub outside the motor gear's screw holes (need 0.6): " ~
                "check the output disc diameter and bolt circle.",
                ["motorBoss", "outputBoltCircle"]);
        const mx = motorXY[0];
        const my = motorXY[1];
        involuteGear(context, id + "motorGear", vector(mx, my, gearZ0), definition.motorGearTeeth, definition.driveModule,
                definition.driveFace, definition.motorAngle + 180 * degree + 180 * degree / definition.motorGearTeeth, definition.backlash);
        fCylinder(context, id + "motorGearHub", {
                "bottomCenter" : vector(mx, my, outputFace), "topCenter" : vector(mx, my, gearZ0 + 0.5 * mm),
                "radius" : hubR
        });
        fCylinder(context, id + "motorGearPilot", {
                "bottomCenter" : vector(mx, my, outputFace - 3 * mm), "topCenter" : vector(mx, my, outputFace + 0.5 * mm),
                "radius" : 2.4 * mm          // round, fits the 5 mm hex socket's flats
        });
        const motorGearParts = qUnion([qCreatedBy(id + "motorGear", EntityType.BODY), qCreatedBy(id + "motorGearHub", EntityType.BODY),
                qCreatedBy(id + "motorGearPilot", EntityType.BODY)]);
        opBoolean(context, id + "motorGearUnion", { "tools" : motorGearParts, "operationType" : BooleanOperationType.UNION });
        const counterbore = 3.2 * mm;        // M3 socket head
        var gearScrewCuts = [];
        for (var i = 0; i < definition.outputBolts; i += 1)
        {
            const a = definition.outputBoltAngle + definition.motorAngle + i * 360 / definition.outputBolts * degree;
            const hx = mx + definition.outputBoltCircle / 2 * cos(a);
            const hy = my + definition.outputBoltCircle / 2 * sin(a);
            fCylinder(context, id + ("gearScrew" ~ toString(i)), {
                    "bottomCenter" : vector(hx, hy, outputFace - 1 * mm), "topCenter" : vector(hx, hy, gearZ1 + 1 * mm),
                    "radius" : definition.clearanceHole / 2
            });
            fCylinder(context, id + ("gearHead" ~ toString(i)), {
                    "bottomCenter" : vector(hx, hy, gearZ1 - counterbore), "topCenter" : vector(hx, hy, gearZ1 + 1 * mm),
                    "radius" : 2.9 * mm
            });
            gearScrewCuts = concatenateArrays([gearScrewCuts, [qCreatedBy(id + ("gearScrew" ~ toString(i)), EntityType.BODY),
                    qCreatedBy(id + ("gearHead" ~ toString(i)), EntityType.BODY)]]);
        }
        opBoolean(context, id + "motorGearScrews", { "tools" : qUnion(gearScrewCuts), "targets" : motorGearParts,
                "operationType" : BooleanOperationType.SUBTRACTION });
        setProperty(context, { "entities" : motorGearParts, "propertyType" : PropertyType.NAME,
                "value" : "Drive gear on the motor (" ~ toString(definition.motorGearTeeth) ~ "T, bolts to the output)" });
        const gearScrewGrip = gearZ1 - counterbore - outputFace;

        // ---- Mate connectors for the bought parts (Z points into the part; flip in the mate if needed) ----
        const up = vector(0, 0, 1);
        const down = vector(0, 0, -1);
        const ex = vector(1, 0, 0);
        addMate(context, id + "mateLower6003", vector(0 * mm, 0 * mm, lowerZ + B6003_W), ex, down, lowerPlate,
                "Lower 6003 (under the lip, bearing goes down)");
        addMate(context, id + "mateUpper6003", vector(0 * mm, 0 * mm, topZ + B6003_W), ex, down, top,
                "Upper 6003 (under the lip, bearing goes down)");
        addMate(context, id + "mateBridge608", vector(0 * mm, 0 * mm, bridgeZ0 + B608_W), ex, down, bridge,
                "Bridge 608 (under the lip, bearing goes down)");
        const motorX = vector(cos(definition.motorAngle), sin(definition.motorAngle), 0);
        addMate(context, id + "mateMotor", vector(motorXY[0], motorXY[1], topZ), motorX, down, top,
                "Motor gearbox face (motor hangs down; X toward a mounting hole)");
        const outX = vector(cos(definition.motorAngle + definition.outputBoltAngle), sin(definition.motorAngle + definition.outputBoltAngle), 0);
        addMate(context, id + "mateOutput", vector(motorXY[0], motorXY[1], outputFace), outX, down, motorGearParts,
                "Gearbox output face (X toward the first tapped hole)");
        const servoAlong = vector(-sin(sa), cos(sa), 0);       // along the servo body, toward its far end
        addMate(context, id + "mateServo", vector(servoXY[0], servoXY[1], splineTop), servoAlong, up, bracket,
                "Servo output spline top (Z up the spline, X along the body)");
        addMate(context, id + "mateHorn", vector(servoXY[0], servoXY[1], splineTop), servoAlong, up, servoPulley,
                "Round horn (bottom face of the horn)");
        addMate(context, id + "mateMagnet", vector(servoXY[0], servoXY[1], magnetPocketBottom), servoAlong, up, servoPulley,
                "6 x 2.5 magnet (bottom of its pocket)");
        addMate(context, id + "mateAS5600", vector(servoXY[0], servoXY[1], padBottom), servoAlong, down, bracket,
                "AS5600 board (back of the board against the pad; chip over the magnet, X along the holes)");
        // Heat-set inserts (Z down the hole from its mouth) and the M3s that go into them (Z from under the head).
        var n = 0;
        for (var corner in [[1, 1], [1, -1], [-1, 1], [-1, -1]])
        {
            const px = corner[0] * psX;
            const py = corner[1] * psY;
            addMate(context, id + ("matePostInsert" ~ toString(n)), vector(px, py, topZ), ex, down, lowerPlate, "M3 insert (post top)");
            n += 1;
        }
        for (var s in [-1, 1])
        {
            const lx = -s * (legY + 3 * mm) * sin(definition.motorAngle);
            const ly = s * (legY + 3 * mm) * cos(definition.motorAngle);
            addMate(context, id + ("mateBridgeInsert" ~ (s > 0 ? "P" : "N")), vector(lx, ly, topPlateTop), ex, down, top, "M3 insert (bridge foot)");
        }
        n = 0;
        for (var ty in [yMid - tabHalf, yMid + tabHalf])
        {
            for (var tx in [d - definition.servoTabAcross / 2, d + definition.servoTabAcross / 2])
            {
                const wx = tx * cos(sa) - ty * sin(sa);
                const wy = tx * sin(sa) + ty * cos(sa);
                addMate(context, id + ("mateServoInsert" ~ toString(n)), vector(wx, wy, mountTop), ex, down, bracket,
                        "M3 insert (servo tab; the screw goes down through the tab)");
                n += 1;
            }
        }
        for (var j = 0; j < 2; j += 1)
        {
            const wx = wallScrewX * cos(sa) - wallScrewYs[j] * sin(sa);
            const wy = wallScrewX * sin(sa) + wallScrewYs[j] * cos(sa);
            addMate(context, id + ("mateBracketInsert" ~ toString(j)), vector(wx, wy, topZ), ex, down, bracket,
                    "M3 insert (servo bracket; the screw comes down through the top plate's slot)");
        }
        for (var i = 0; i < 6; i += 1)
        {
            const a = i * 60 * degree + definition.motorAngle;
            addMate(context, id + ("mateMotorScrew" ~ toString(i)), vector(motorXY[0] + definition.motorBoltCircle / 2 * cos(a),
                    motorXY[1] + definition.motorBoltCircle / 2 * sin(a), topPlateTop), ex, down, top, "M3 screw (top plate into the gearbox)");
        }
        for (var i = 0; i < definition.outputBolts; i += 1)
        {
            const a = definition.outputBoltAngle + definition.motorAngle + i * 360 / definition.outputBolts * degree;
            addMate(context, id + ("mateGearScrew" ~ toString(i)), vector(motorXY[0] + definition.outputBoltCircle / 2 * cos(a),
                    motorXY[1] + definition.outputBoltCircle / 2 * sin(a), gearZ1 - counterbore), ex, down, motorGearParts,
                    "M3 socket head (motor gear into the output)");
        }
        for (var i = 0; i < definition.hornScrews; i += 1)
        {
            const a = sa + 45 * degree + i * 360 / definition.hornScrews * degree;
            addMate(context, id + ("mateHornScrew" ~ toString(i)), vector(servoXY[0] + definition.hornBoltCircle / 2 * cos(a),
                    servoXY[1] + definition.hornBoltCircle / 2 * sin(a), pulleyTop - hornScrewHead), ex, down, servoPulley,
                    "Horn screw (servo pulley into the horn)");
        }
        clampMates(context, id + "moduleClampMates", vector(0 * mm, 0 * mm), 0 * degree, pulleyTop, pulleyTop + clampH,
                moduleScrewX, clampR, modulePulley, "pulley clamp");
        clampMates(context, id + "collarClampMates", vector(0 * mm, 0 * mm), 0 * degree, collarZ0, collarZ1,
                collarScrewX, collarR, collar, "shaft collar");
        // Pairs for revolute mates between groups:
        // steering (pairs with the fork's lower 6003 connector, Z up at the same height),
        // the motor gear on its output, and the servo pulley (mateServo + mateHorn above already pair).
        addMate(context, id + "mateSteering", vector(0 * mm, 0 * mm, lowerZ), ex, up, lowerPlate,
                "Steering axis (housing side; pairs with the fork's lower 6003 connector)");
        addMate(context, id + "mateMotorAxisPlate", vector(motorXY[0], motorXY[1], outputFace), motorX, up, top, "Motor axis (plate side)");
        addMate(context, id + "mateMotorAxisGear", vector(motorXY[0], motorXY[1], outputFace), motorX, up, motorGearParts, "Motor axis (gear side)");
        addMate(context, id + "mateCollarScrew", vector(0 * mm, 0 * mm, (collarZ0 + collarZ1) / 2), ex, up, collar,
                "Shaft collar (middle; the clamp screw is across +X)");

        reportFeatureInfo(context, id,
                "Motor " ~ toString(roundToPrecision(driveC / mm, 1)) ~ " mm from the axis (" ~ toString(roundToPrecision(motorClear / mm, 1)) ~ " mm clear of the wheels)" ~
                "  |  Servo clear of the wheels by " ~ toString(roundToPrecision(servoClear / mm, 1)) ~ " mm" ~
                "  |  Steering belt: " ~ toString(roundToPrecision(beltLength / mm, 1)) ~ " mm (" ~
                toString(roundToPrecision(beltLength / GT2_PITCH, 1)) ~ " teeth) with the bracket centred; any belt from " ~
                toString(roundToPrecision(beltShortest / mm, 1)) ~ " to " ~ toString(roundToPrecision(beltLongest / mm, 1)) ~ " mm fits the slots" ~
                "  |  Posts clear the belt, pulleys and motor by " ~ toString(roundToPrecision(postClear / mm, 1)) ~ " mm" ~
                "  |  Pulleys " ~ toString(roundToPrecision(pulleyBottom / mm, 1)) ~ "-" ~ toString(roundToPrecision(pulleyTop / mm, 1)) ~ " mm" ~
                "  |  Drive gears " ~ toString(roundToPrecision(gearZ0 / mm, 1)) ~ "-" ~ toString(roundToPrecision(gearZ1 / mm, 1)) ~ " mm" ~
                "  |  Motor gear screws: M3 x " ~ toString(roundToPrecision((gearScrewGrip + 4 * mm) / mm, 1)) ~
                " (4 mm into the output; use the next size down)" ~
                "  |  Screws: pulley clamp M3 x " ~ toString(roundToPrecision(moduleClampScrew / mm, 0)) ~
                ", collar clamp M3 x " ~ toString(roundToPrecision(collarClampScrew / mm, 0)) ~
                " (or the next size down); horn screws sunk " ~ toString(roundToPrecision(hornScrewHead / mm, 1)) ~ " mm into the pulley" ~
                "  |  Hex shaft must reach " ~ toString(roundToPrecision((bridgeZ0 + B608_W + 1 * mm) / mm, 1)) ~ " mm" ~
                "  |  Servo pulley (printed top up): pause at Z " ~ toString(roundToPrecision(magnetPauseZ / mm, 2)) ~
                " mm, before the first layer over the magnet pocket, and drop the magnet in" ~
                "  |  Top of bridge " ~ toString(roundToPrecision(bridgeZ1 / mm, 1)) ~ " mm");
    });

/** Revolves a closed polygon (2D points in the plane's coordinates) a full turn and names the body. */
function housingRevolve(context is Context, id is Id, sketchPlane is Plane, points is array, axis is Line, name is string) returns Query
{
    const sketchId = id + "sketch";
    const sketch = newSketchOnPlane(context, sketchId, { "sketchPlane" : sketchPlane });
    skPolyline(sketch, "outline", { "points" : append(points, points[0]) });
    skSolve(sketch);
    opRevolve(context, id + "revolve", {
            "entities" : qSketchRegion(sketchId),
            "axis" : axis,
            "angleForward" : 2 * PI * radian
    });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(sketchId, EntityType.BODY) });
    const body = qCreatedBy(id + "revolve", EntityType.BODY);
    setProperty(context, { "entities" : body, "propertyType" : PropertyType.NAME, "value" : name });
    return body;
}

/** Cylinders for the grooves of a GT2 pulley, to subtract from a cylinder of the pulley's outside diameter. */
function gt2Grooves(context is Context, id is Id, center is Vector, teeth is number, od is ValueWithUnits,
    z0 is ValueWithUnits, z1 is ValueWithUnits, adjust is ValueWithUnits) returns array
{
    const grooveR = 0.555 * millimeter + adjust;
    const centreR = od / 2 - 0.75 * millimeter + 0.555 * millimeter;   // groove 0.75 mm deep
    var tools = [];
    for (var i = 0; i < teeth; i += 1)
    {
        const a = i * 360 / teeth * degree;
        const gx = center[0] + centreR * cos(a);
        const gy = center[1] + centreR * sin(a);
        fCylinder(context, id + ("g" ~ toString(i)), {
                "bottomCenter" : vector(gx, gy, z0), "topCenter" : vector(gx, gy, z1), "radius" : grooveR
        });
        tools = append(tools, qCreatedBy(id + ("g" ~ toString(i)), EntityType.BODY));
    }
    return tools;
}

/**
 * Tools that make a split clamp in a hub from z0 to z1: a slot out along the angle direction,
 * and an M3 across it (screw head from one side, heat-set insert from the other).
 */
function clampCuts(context is Context, id is Id, center is Vector, angle is ValueWithUnits, z0 is ValueWithUnits,
    z1 is ValueWithUnits, screwX is ValueWithUnits, outerR is ValueWithUnits, definition is map) returns array
{
    const mm = millimeter;
    const zm = (z0 + z1) / 2;
    const chord = sqrt(outerR * outerR - screwX * screwX);
    const u = vector(cos(angle), sin(angle), 0);       // along the slot
    const v = vector(-sin(angle), cos(angle), 0);      // along the screw
    const c3 = vector(center[0], center[1], 0 * mm);
    // Slot: a thin box from the axis out past the hub.
    const slotSketchId = id + "slotSketch";
    const slotSketch = newSketchOnPlane(context, slotSketchId, { "sketchPlane" : plane(clampPoint(c3, u, v, 0 * mm, 0 * mm, z0), vector(0, 0, 1), u) });
    skRectangle(slotSketch, "slot", { "firstCorner" : vector(0 * mm, -0.6 * mm), "secondCorner" : vector(outerR + 1 * mm, 0.6 * mm) });
    skSolve(slotSketch);
    opExtrude(context, id + "slot", { "entities" : qSketchRegion(slotSketchId), "direction" : vector(0, 0, 1),
            "endBound" : BoundingType.BLIND, "endDepth" : z1 - z0 + 1 * mm });
    opDeleteBodies(context, id + "deleteSlotSketch", { "entities" : qCreatedBy(slotSketchId, EntityType.BODY) });
    fCylinder(context, id + "screw", { "bottomCenter" : clampPoint(c3, u, v, screwX, -chord - 1 * mm, zm), "topCenter" : clampPoint(c3, u, v, screwX, chord + 1 * mm, zm),
            "radius" : definition.clearanceHole / 2 });
    fCylinder(context, id + "head", { "bottomCenter" : clampPoint(c3, u, v, screwX, -chord - 1 * mm, zm), "topCenter" : clampPoint(c3, u, v, screwX, -(chord - 2.5 * mm), zm),
            "radius" : 2.9 * mm });
    fCylinder(context, id + "insert", { "bottomCenter" : clampPoint(c3, u, v, screwX, max(chord - 6 * mm, 1.2 * mm), zm), "topCenter" : clampPoint(c3, u, v, screwX, chord + 1 * mm, zm),
            "radius" : definition.insertHole / 2 });
    return [qCreatedBy(id + "slot", EntityType.BODY), qCreatedBy(id + "screw", EntityType.BODY),
            qCreatedBy(id + "head", EntityType.BODY), qCreatedBy(id + "insert", EntityType.BODY)];
}

/** A hex prism on the steering axis from z0 to z1. */
function housingHex(context is Context, id is Id, z0 is ValueWithUnits, z1 is ValueWithUnits, acrossFlats is ValueWithUnits) returns Query
{
    const sketchId = id + "sketch";
    const sketch = newSketchOnPlane(context, sketchId, { "sketchPlane" : plane(vector(0, 0, 0) * meter + vector(0 * meter, 0 * meter, z0), vector(0, 0, 1), vector(1, 0, 0)) });
    const cornerRadius = acrossFlats / sqrt(3);
    var points = [];
    for (var k = 0; k <= 6; k += 1)
    {
        const a = (k % 6) * 60 * degree;
        points = append(points, vector(cornerRadius * cos(a), cornerRadius * sin(a)));
    }
    skPolyline(sketch, "hex", { "points" : points });
    skSolve(sketch);
    opExtrude(context, id + "extrude", { "entities" : qSketchRegion(sketchId), "direction" : vector(0, 0, 1),
            "endBound" : BoundingType.BLIND, "endDepth" : z1 - z0 });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(sketchId, EntityType.BODY) });
    return qCreatedBy(id + "extrude", EntityType.BODY);
}

function clampPoint(c3 is Vector, u is Vector, v is Vector, x is ValueWithUnits, y is ValueWithUnits, z is ValueWithUnits) returns Vector
{
    return c3 + u * x + v * y + vector(0 * millimeter, 0 * millimeter, z);
}

/** A mate connector owned by a part: origin, X direction and Z direction (unitless vectors). The name is only for reading the code: FeatureScript can't name these. */
function addMate(context is Context, id is Id, origin is Vector, xAxis is Vector, zAxis is Vector, owner is Query, name is string)
{
    opMateConnector(context, id, { "coordSystem" : coordSystem(origin, xAxis, zAxis), "owner" : owner });
}

/** Mate connector for the heat-set insert (and its screw) of a clamp made by clampCuts (same arguments). */
function clampMates(context is Context, id is Id, center is Vector, angle is ValueWithUnits, z0 is ValueWithUnits,
    z1 is ValueWithUnits, screwX is ValueWithUnits, outerR is ValueWithUnits, owner is Query, label is string)
{
    const zm = (z0 + z1) / 2;
    const chord = sqrt(outerR * outerR - screwX * screwX);
    const u = vector(cos(angle), sin(angle), 0);
    const v = vector(-sin(angle), cos(angle), 0);
    const c3 = vector(center[0], center[1], 0 * millimeter);
    addMate(context, id + "insert", clampPoint(c3, u, v, screwX, chord, zm), vector(0, 0, 1), -v, owner,
            "M3 insert (" ~ label ~ ")");
}

/**
 * An involute spur gear (20 degree pressure angle, no profile shift) extruded up from center
 * (its bottom face). phase is the direction of the first tooth's centre line; backlash thins
 * every tooth by that much at the pitch circle. Flanks are polylines, fine for printing.
 */
function involuteGear(context is Context, id is Id, center is Vector, teeth is number, m is ValueWithUnits,
    height is ValueWithUnits, phase is ValueWithUnits, backlash is ValueWithUnits) returns Query
{
    const pa = 20 * degree;
    const r = m * teeth / 2;
    const rb = r * cos(pa);
    const ra = r + m;
    const rf = r - 1.25 * m;
    const rs = max(rb, rf);                      // flanks start here (no undercut modelled)
    const halfPitchAngle = (PI / (2 * teeth) - backlash / (2 * r)) * radian;
    const invP = tan(pa) - pa / radian;
    const n = 8;
    var pts = [];
    for (var k = 0; k < teeth; k += 1)
    {
        const th = phase + k * 360 / teeth * degree;
        const psiS = gearHalfAngle(rs, rb, halfPitchAngle, invP);
        const psiA = gearHalfAngle(ra, rb, halfPitchAngle, invP);
        if (rs > rf + 0.001 * millimeter)
            pts = append(pts, gearPolar(rf, th - psiS));
        for (var i = 0; i <= n; i += 1)
        {
            const rho = rs + (ra - rs) * i / n;
            pts = append(pts, gearPolar(rho, th - gearHalfAngle(rho, rb, halfPitchAngle, invP)));
        }
        for (var i = 1; i <= 2; i += 1)
            pts = append(pts, gearPolar(ra, th - psiA + 2 * psiA * i / 3));
        for (var i = n; i >= 0; i -= 1)
        {
            const rho = rs + (ra - rs) * i / n;
            pts = append(pts, gearPolar(rho, th + gearHalfAngle(rho, rb, halfPitchAngle, invP)));
        }
        if (rs > rf + 0.001 * millimeter)
            pts = append(pts, gearPolar(rf, th + psiS));
        const a0 = th + psiS;
        const a1 = th + 360 / teeth * degree - psiS;
        for (var i = 1; i <= 2; i += 1)
            pts = append(pts, gearPolar(rf, a0 + (a1 - a0) * i / 3));
    }
    pts = append(pts, pts[0]);
    const sketchId = id + "sketch";
    const sketch = newSketchOnPlane(context, sketchId, { "sketchPlane" : plane(center, vector(0, 0, 1), vector(1, 0, 0)) });
    skPolyline(sketch, "teeth", { "points" : pts });
    skSolve(sketch);
    opExtrude(context, id + "extrude", { "entities" : qSketchRegion(sketchId), "direction" : vector(0, 0, 1),
            "endBound" : BoundingType.BLIND, "endDepth" : height });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(sketchId, EntityType.BODY) });
    return qCreatedBy(id + "extrude", EntityType.BODY);
}

/** Half the angular thickness of an involute tooth at radius rho. */
function gearHalfAngle(rho is ValueWithUnits, rb is ValueWithUnits, halfPitchAngle is ValueWithUnits, invP is number) returns ValueWithUnits
{
    const alpha = acos(min(1, rb / rho));
    return halfPitchAngle + (invP - (tan(alpha) - alpha / radian)) * radian;
}

function gearPolar(rho is ValueWithUnits, a is ValueWithUnits) returns Vector
{
    return vector(rho * cos(a), rho * sin(a));
}

/** Length of an open belt around two pulleys (pitch diameters) at centre distance c. */
function openBeltLength(pd1 is ValueWithUnits, pd2 is ValueWithUnits, c is ValueWithUnits) returns ValueWithUnits
{
    return 2 * c + PI * (pd1 + pd2) / 2 + (pd2 - pd1) * (pd2 - pd1) / (4 * c);
}

/**
 * Distance from point (x, y) to the two straight runs of a belt between a pulley of pitch radius r1 at
 * the origin and one of r2 at (c, 0).
 */
function beltPointClearance(x is ValueWithUnits, y is ValueWithUnits, r1 is ValueWithUnits, r2 is ValueWithUnits,
    c is ValueWithUnits) returns ValueWithUnits
{
    const sb = (r2 - r1) / c;
    const cb = sqrt(1 - sb * sb);
    var best = 1000 * millimeter;
    for (var side in [-1, 1])
    {
        const ax = -r1 * sb;
        const ay = side * r1 * cb;
        const bx = c - r2 * sb;
        const by = side * r2 * cb;
        const dx = bx - ax;
        const dy = by - ay;
        var t = ((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy);
        t = max(0, min(1, t));
        const ex = x - (ax + t * dx);
        const ey = y - (ay + t * dy);
        best = min(best, sqrt(ex * ex + ey * ey));
    }
    return best;
}
