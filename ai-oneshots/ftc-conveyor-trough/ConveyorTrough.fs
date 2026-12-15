FeatureScript 2491;
import(path : "onshape/std/common.fs", version : "2491.0");

// =============================================================================
//  FTC Ball Conveyor Trough
//
//  Builds one solid body: a semicircular trough that guides balls along a
//  GT2 3mm-pitch belt. The belt runs in a slot in the trough floor and sits a
//  little above it, so the ball rides on the belt. Two equal pulleys (one per
//  end) sit between two side skirts. The belt returns underneath.
//
//  Coordinates before placement:
//    X = direction of travel (pulley shafts at X = +/- centerDistance / 2)
//    Y = across the trough
//    Z = up (Z = 0 is the lowest point of the trough floor)
//
//  Center distance for two equal pulleys is exact:
//      C = pitch * (beltTeeth - pulleyTeeth) / 2
//
//  Core Hex face (from REV drawing): 6x M3 tapped holes on a 16 mm bolt
//  circle, 60 deg apart, 5 mm hex output, ~12 mm output hub. The motor body
//  is 95.72 x 36.47 x 34.50 mm with the output 16.48 mm from one long edge.
//
//  Other defaults marked VERIFY are best guesses. Check them against REV's CAD
//  (or a physical part) before you print.
// =============================================================================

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

const GT2_PITCH = 3 * millimeter;
// Distance from the belt pitch line to the back (smooth side) of a GT2 3mm belt.
const BELT_BACK_OFFSET = 0.9 * millimeter;

annotation { "Feature Type Name" : "FTC Ball Conveyor Trough",
             "Feature Type Description" : "Semicircular ball trough for a REV GT2 3mm belt and Core Hex motor" }
export const ftcConveyorTrough = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        // ---------------- Belt & pulleys ----------------
        annotation { "Name" : "Belt", "Default" : BeltSize.T210 }
        definition.belt is BeltSize;

        annotation { "Name" : "Pulleys (both ends)", "Default" : PulleySize.P36 }
        definition.pulley is PulleySize;

        annotation { "Name" : "Center distance adjustment (+ = tighter)" }
        isLength(definition.centerAdjust, { (millimeter) : [-5, 0, 5] } as LengthBoundSpec);

        annotation { "Name" : "Belt width (VERIFY)" }
        isLength(definition.beltWidth, { (millimeter) : [3, 9, 30] } as LengthBoundSpec);

        annotation { "Name" : "Belt slot clearance (per side)" }
        isLength(definition.beltSlotClearance, { (millimeter) : [0, 1, 5] } as LengthBoundSpec);

        annotation { "Name" : "Belt height above trough floor" }
        isLength(definition.beltProtrusion, { (millimeter) : [0, 3, 15] } as LengthBoundSpec);

        annotation { "Name" : "Pulley width incl. flanges (VERIFY)" }
        isLength(definition.pulleyWidth, { (millimeter) : [5, 14, 40] } as LengthBoundSpec);

        annotation { "Name" : "Pulley flange dia. over pitch dia. (VERIFY)" }
        isLength(definition.flangeExtra, { (millimeter) : [0, 6, 20] } as LengthBoundSpec);

        annotation { "Name" : "Pulley pocket clearance" }
        isLength(definition.pulleyClearance, { (millimeter) : [0, 1.5, 10] } as LengthBoundSpec);

        // ---------------- Trough ----------------
        annotation { "Name" : "Ball diameter" }
        isLength(definition.ballDiameter, { (millimeter) : [20, 74, 250] } as LengthBoundSpec);

        annotation { "Name" : "Ball clearance (per side)" }
        isLength(definition.ballClearance, { (millimeter) : [0, 3, 30] } as LengthBoundSpec);

        annotation { "Name" : "Wall thickness" }
        isLength(definition.wall, { (millimeter) : [1.5, 4, 20] } as LengthBoundSpec);

        annotation { "Name" : "Extra side wall height above ball center" }
        isLength(definition.extraWallHeight, { (millimeter) : [0, 0, 150] } as LengthBoundSpec);

        // ---------------- Shafts ----------------
        annotation { "Name" : "Bearing hole diameter (VERIFY)" }
        isLength(definition.bearingDiameter, { (millimeter) : [3, 14, 40] } as LengthBoundSpec);

        // ---------------- Core Hex motor ----------------
        annotation { "Name" : "Core Hex motor mount", "Default" : true }
        definition.motorMount is boolean;

        if (definition.motorMount)
        {
            annotation { "Name" : "Motor on other end" }
            definition.motorOtherEnd is boolean;

            annotation { "Name" : "Motor on other side" }
            definition.motorOtherSide is boolean;

            annotation { "Name" : "Motor output hub clearance dia." }
            isLength(definition.motorBossDiameter, { (millimeter) : [3, 13, 40] } as LengthBoundSpec);

            annotation { "Name" : "Motor screw hole diameter" }
            isLength(definition.motorHoleDiameter, { (millimeter) : [1, 3.2, 10] } as LengthBoundSpec);

            annotation { "Name" : "Motor screw bolt circle dia." }
            isLength(definition.motorBoltCircle, { (millimeter) : [5, 16, 80] } as LengthBoundSpec);

            annotation { "Name" : "Motor screw count" }
            isInteger(definition.motorHoleCount, { (unitless) : [0, 6, 12] } as IntegerBoundSpec);

            annotation { "Name" : "Motor screw pattern rotation" }
            isAngle(definition.motorHoleAngle, { (degree) : [-360, 0, 360] } as AngleBoundSpec);
        }

        // ---------------- End mounting holes ----------------
        annotation { "Name" : "End mounting holes (through both skirts)", "Default" : true }
        definition.mountHoles is boolean;

        if (definition.mountHoles)
        {
            annotation { "Name" : "Mounting hole diameter (M3 clearance)" }
            isLength(definition.mountHoleDiameter, { (millimeter) : [1, 3.2, 10] } as LengthBoundSpec);

            annotation { "Name" : "Holes per end" }
            isInteger(definition.mountHoleCount, { (unitless) : [1, 2, 8] } as IntegerBoundSpec);

            annotation { "Name" : "Hole spacing" }
            isLength(definition.mountHoleSpacing, { (millimeter) : [3, 16, 100] } as LengthBoundSpec);

            annotation { "Name" : "First hole distance from shaft" }
            isLength(definition.mountHoleInset, { (millimeter) : [5, 20, 200] } as LengthBoundSpec);

            annotation { "Name" : "Hole height above skirt bottom" }
            isLength(definition.mountHoleHeight, { (millimeter) : [2, 6, 100] } as LengthBoundSpec);
        }

        // ---------------- Placement ----------------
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
        const flangeR = (pitchDia + definition.flangeExtra) / 2;
        const centerDist = GT2_PITCH * (beltTeeth - pulleyTeeth) / 2 - definition.centerAdjust;

        if (centerDist < 2 * flangeR + 10 * millimeter)
        {
            throw regenError("This belt is too short for this pulley size. Pick a longer belt or a smaller pulley.",
                ["belt", "pulley"]);
        }

        const halfC = centerDist / 2;
        const R = definition.ballDiameter / 2 + definition.ballClearance;   // trough inner radius
        const t = definition.wall;
        const halfW = R + t;                                                  // half outer width
        const zTop = R + definition.extraWallHeight;
        const bearingR = definition.bearingDiameter / 2;

        // Pulley axis height: belt back sits beltProtrusion above the floor.
        const zAxis = definition.beltProtrusion - (pitchDia / 2 + BELT_BACK_OFFSET);
        const pulleyRoom = flangeR + definition.pulleyClearance;
        const belowAxis = max(pulleyRoom, bearingR + t);
        const zBot = min(zAxis - belowAxis, -t - 5 * millimeter);
        const endExt = max(pulleyRoom, bearingR + t);
        const xMin = -halfC - endExt;
        const xMax = halfC + endExt;
        const e = 1 * millimeter; // overshoot for clean cuts

        if (definition.pulleyWidth + 2 * definition.pulleyClearance >= 2 * R)
        {
            throw regenError("Pulley is wider than the trough.", ["pulleyWidth"]);
        }

        // ------------------------------------------------------------------
        // Main block
        // ------------------------------------------------------------------
        fCuboid(context, id + "body", {
                    "corner1" : vector(xMin, -halfW, zBot),
                    "corner2" : vector(xMax, halfW, zTop)
                });

        const tools = id + "tools";

        // Semicircular trough bore (axis along X at height R)
        fCylinder(context, tools + "bore", {
                    "bottomCenter" : vector(xMin - e, 0 * meter, R),
                    "topCenter" : vector(xMax + e, 0 * meter, R),
                    "radius" : R
                });

        // Open top above the ball center
        fCuboid(context, tools + "top", {
                    "corner1" : vector(xMin - e, -R, R),
                    "corner2" : vector(xMax + e, R, zTop + e)
                });

        // Cavity under the floor for pulleys and the belt return
        fCuboid(context, tools + "cavity", {
                    "corner1" : vector(xMin - e, -R, zBot - e),
                    "corner2" : vector(xMax + e, R, -t)
                });

        // Belt slot through the floor
        const slotHalf = definition.beltWidth / 2 + definition.beltSlotClearance;
        fCuboid(context, tools + "slot", {
                    "corner1" : vector(-halfC, -slotHalf, zBot - e),
                    "corner2" : vector(halfC, slotHalf, R)
                });

        // Pulley pockets, open out the ends so balls leave over the pulley
        const pocketHalf = definition.pulleyWidth / 2 + definition.pulleyClearance;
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
        const driveSign = (definition.motorMount && definition.motorOtherEnd) ? -1 : 1;
        const motorSide = (definition.motorMount && definition.motorOtherSide) ? -1 : 1;
        const xDrive = driveSign * halfC;
        const xIdler = -driveSign * halfC;

        // Idler: bearing hole through both skirts
        fCylinder(context, tools + "idlerShaft", {
                    "bottomCenter" : vector(xIdler, -halfW - e, zAxis),
                    "topCenter" : vector(xIdler, halfW + e, zAxis),
                    "radius" : bearingR
                });

        // Drive: bearing on the far side, motor boss clearance on the motor side
        fCylinder(context, tools + "driveFar", {
                    "bottomCenter" : vector(xDrive, 0 * meter, zAxis),
                    "topCenter" : vector(xDrive, -motorSide * (halfW + e), zAxis),
                    "radius" : bearingR
                });
        const nearR = definition.motorMount ? definition.motorBossDiameter / 2 : bearingR;
        fCylinder(context, tools + "driveNear", {
                    "bottomCenter" : vector(xDrive, 0 * meter, zAxis),
                    "topCenter" : vector(xDrive, motorSide * (halfW + e), zAxis),
                    "radius" : nearR
                });

        // ------------------------------------------------------------------
        // Core Hex motor screw holes (through the motor-side skirt only)
        // ------------------------------------------------------------------
        if (definition.motorMount && definition.motorHoleCount > 0)
        {
            const rbc = definition.motorBoltCircle / 2;
            for (var i = 0; i < definition.motorHoleCount; i += 1)
            {
                const a = definition.motorHoleAngle + i * (360 * degree) / definition.motorHoleCount;
                const hx = xDrive + rbc * cos(a);
                const hz = zAxis + rbc * sin(a);
                fCylinder(context, tools + ("motorHole" ~ i), {
                            "bottomCenter" : vector(hx, motorSide * (R - e), hz),
                            "topCenter" : vector(hx, motorSide * (halfW + e), hz),
                            "radius" : definition.motorHoleDiameter / 2
                        });
            }
        }

        // ------------------------------------------------------------------
        // End mounting holes (through both skirts, near each end)
        // ------------------------------------------------------------------
        if (definition.mountHoles)
        {
            const hz = zBot + definition.mountHoleHeight;
            if (hz + definition.mountHoleDiameter / 2 > -t)
            {
                throw regenError("Mounting holes are too high: they would cut into the trough floor.",
                    ["mountHoleHeight"]);
            }
            for (var s in [-1, 1])
            {
                for (var k = 0; k < definition.mountHoleCount; k += 1)
                {
                    // step inward from each shaft toward the middle
                    const hx = s * (halfC - definition.mountHoleInset - k * definition.mountHoleSpacing);
                    fCylinder(context, tools + ("mount" ~ (s > 0 ? "P" : "N") ~ k), {
                                "bottomCenter" : vector(hx, -halfW - e, hz),
                                "topCenter" : vector(hx, halfW + e, hz),
                                "radius" : definition.mountHoleDiameter / 2
                            });
                }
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

        // Expose key numbers as variables (#conveyorCenterDistance, etc.)
        setVariable(context, "conveyorCenterDistance", centerDist);
        setVariable(context, "conveyorPulleyPitchDiameter", pitchDia);
        setVariable(context, "conveyorShaftHeight", zAxis);

        reportFeatureInfo(context, id,
            "Shaft center distance " ~ toString(roundToPrecision(centerDist / millimeter, 2)) ~ " mm, " ~
            "pulley pitch dia " ~ toString(roundToPrecision(pitchDia / millimeter, 2)) ~ " mm, " ~
            "overall length " ~ toString(roundToPrecision((xMax - xMin) / millimeter, 1)) ~ " mm");
    });
