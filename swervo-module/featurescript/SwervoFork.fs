FeatureScript 2491;
import(path : "onshape/std/common.fs", version : "2491.0");
// ^ Replace the two lines above with the two lines Onshape puts at the top of a
//   new Feature Studio, so the version numbers match your Onshape.

/*
 * Swervo fork: the rotating part of a split-wheel swerve module.
 *
 * Coordinates: Z up with the floor at Z = 0, the steering axis is the Z axis,
 * and the wheel axle runs along Y. Everything is centred on the origin, so put
 * the feature in a Part Studio and position the parts from there.
 *
 *   - Fork (one part): two arms holding 608s for the live wheel axle, a top
 *     plate holding a 608 for the hex drive shaft just above the pinion, and
 *     the 17 mm swivel tube going up through the two 6003s.
 *   - Wheel assembly, one printed part: both wheels, a thick axle tube between
 *     them under the pinion, and 8 mm journals that go through the fork arms.
 *     Assembly: drop it between the arms, press a 608 onto each journal from the
 *     outside into the arm's seat, then an M3 screw and a large washer (DIN 9021,
 *     about 9 mm across, so it reaches the inner ring but not the outer one) into a
 *     heat-set insert in each journal end (set the inserts before pressing the
 *     bearings on). The journal stops 0.3 mm short of the bearing face so the washer
 *     clamps the inner ring; a collar bears on the inner ring from inside.
 *   - Two TPU treads, rounded on the outside so the contact stays near the middle.
 *   - Straight bevel pinion and gear with real teeth (Tredgold's approximation: involute
 *     teeth of the equivalent spur gear on the back cone, lofted to the apex), with a
 *     profile shift so the 12-tooth pinion isn't undercut. The gear is part of the
 *     wheel assembly; the pinion has the hex bore.
 *   - A pinion spacer carries the bevel's upward push on the pinion into the inner
 *     ring of the 608 in the fork top: wide on the pinion, thin (one or two nozzle
 *     lines outside the hex corners) where it passes between the treads, and a thin
 *     flange under the 608's inner ring. The tread gap is set by this spacer.
 *     The pinion, spacer and the fork-top 608's hex sleeve are one printed part.
 *     Assembly: press the fork-top 608 into the fork; put the pinion part inside the
 *     wheel assembly; push both up into the fork together (the sleeve end goes up into
 *     the 608); press in the axle 608s from outside; slide the shaft down from the top.
 *   - A printed hex-to-608 sleeve for the drive shaft, and the shaft itself for
 *     checking fits.
 *   - A raised ring on the fork top for the lower 6003's inner ring to sit on.
 *
 * Section across the wheel axle (Y to the right):
 *
 *          | arm | side  rim       rim  side | arm |
 *          | 608 |  |   |TPU|  .  |TPU|   |  | 608 |
 *          |     |  |__________________|  |  |     |   <- flat sides set out beyond
 *          | 608 |  [hex]  gear) ^pinion [hex] | 608 |      the gears; the axle is
 *                                                         keyed to both sides and the gear
 */

const WHEEL_BOUNDS = { (millimeter) : [30, 58, 200] } as LengthBoundSpec;
const WIDTH_BOUNDS = { (millimeter) : [3, 8, 50] } as LengthBoundSpec;
const SPACER_WALL_BOUNDS = { (millimeter) : [0.3, 0.85, 3] } as LengthBoundSpec;
const SPACER_CLEAR_BOUNDS = { (millimeter) : [0.1, 0.4, 3] } as LengthBoundSpec;
const TREAD_GAP_BOUNDS = { (millimeter) : [3, 8.6, 50] } as LengthBoundSpec;
const TREAD_BOUNDS = { (millimeter) : [1, 4, 20] } as LengthBoundSpec;
const RIM_BOUNDS = { (millimeter) : [1, 3, 20] } as LengthBoundSpec;
const MODULE_BOUNDS = { (millimeter) : [0.5, 1.25, 5] } as LengthBoundSpec;
const PINION_BOUNDS = { (unitless) : [8, 12, 60] } as IntegerBoundSpec;
const GEAR_BOUNDS = { (unitless) : [8, 24, 120] } as IntegerBoundSpec;
const FACE_BOUNDS = { (millimeter) : [1, 6, 30] } as LengthBoundSpec;
const SHIFT_BOUNDS = { (unitless) : [-0.6, 0.25, 0.6] } as RealBoundSpec;
const BEVEL_BACKLASH_BOUNDS = { (millimeter) : [0, 0.1, 1] } as LengthBoundSpec;
const BACK_BOUNDS = { (millimeter) : [0.5, 2, 20] } as LengthBoundSpec;
const HEX_BOUNDS = { (millimeter) : [3, 5, 20] } as LengthBoundSpec;
const FIT_BOUNDS = { (millimeter) : [0, 0.15, 2] } as LengthBoundSpec;
const SEAT_BOUNDS = { (millimeter) : [-0.5, 0.1, 1] } as LengthBoundSpec;
const SLEEVE_BOUNDS = { (millimeter) : [5, 8, 20] } as LengthBoundSpec;
const JOURNAL_BOUNDS = { (millimeter) : [4, 8, 20] } as LengthBoundSpec;
const AXLE_TUBE_BOUNDS = { (millimeter) : [3, 7, 30] } as LengthBoundSpec;
const COLLAR_BOUNDS = { (millimeter) : [3, 5.5, 20] } as LengthBoundSpec;
const INSERT_HOLE_BOUNDS = { (millimeter) : [2, 4.0, 10] } as LengthBoundSpec;
const INSERT_DEPTH_BOUNDS = { (millimeter) : [2, 6.0, 20] } as LengthBoundSpec;
const GAP_BOUNDS = { (millimeter) : [0.2, 1.5, 10] } as LengthBoundSpec;
const WALL_BOUNDS = { (millimeter) : [1, 2.5, 10] } as LengthBoundSpec;
const PLATE_BOUNDS = { (millimeter) : [3, 10, 40] } as LengthBoundSpec;
const TUBE_BOUNDS = { (millimeter) : [8, 17, 60] } as LengthBoundSpec;
const TUBE_TOP_BOUNDS = { (millimeter) : [50, 117, 400] } as LengthBoundSpec;
const HUB_EXTRA_BOUNDS = { (millimeter) : [1, 3, 20] } as LengthBoundSpec;

// 608: 8 x 22 x 7 mm.
const B608_OD = 22 * millimeter;
const B608_W = 7 * millimeter;
const B608_INNER_RACE = 12 * millimeter;   // clearance hole for the rotating inner race
// 6003: 17 x 35 x 10 mm. Its inner ring reaches about 21 mm across, so a shoulder up to
// that size bears on the inner ring without touching the outer one.
const B6003_INNER_RING_OD = 21 * millimeter;
const SHOULDER_HEIGHT = 1.0 * millimeter;

annotation { "Feature Type Name" : "Swervo fork",
             "Feature Type Description" : "Fork, split wheel, bevel placeholders and sleeves for a Swervo module" }
export const swervoFork = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Group Name" : "Wheel", "Collapsed By Default" : false }
        {
            annotation { "Name" : "Wheel diameter" }
            isLength(definition.wheelDiameter, WHEEL_BOUNDS);
            annotation { "Name" : "Width of each tread" }
            isLength(definition.treadWidth, WIDTH_BOUNDS);
            annotation { "Name" : "Gap between the treads (the hex shaft passes through)" }
            isLength(definition.treadGap, TREAD_GAP_BOUNDS);
            annotation { "Name" : "TPU tread thickness" }
            isLength(definition.treadThickness, TREAD_BOUNDS);
            annotation { "Name" : "Rim thickness" }
            isLength(definition.rimThickness, RIM_BOUNDS);
            annotation { "Name" : "Wheel side thickness (beyond the gears)" }
            isLength(definition.hubExtra, HUB_EXTRA_BOUNDS);
            annotation { "Name" : "Axle tube radius (between the wheels, under the pinion)" }
            isLength(definition.axleTubeRadius, AXLE_TUBE_BOUNDS);
            annotation { "Name" : "Journal diameter (into the 608s)" }
            isLength(definition.journalDiameter, JOURNAL_BOUNDS);
            annotation { "Name" : "Collar radius (presses on the 608 inner ring)" }
            isLength(definition.collarRadius, COLLAR_BOUNDS);
            annotation { "Name" : "Heat-set insert hole diameter (journal ends)" }
            isLength(definition.insertHole, INSERT_HOLE_BOUNDS);
            annotation { "Name" : "Heat-set insert hole depth" }
            isLength(definition.insertDepth, INSERT_DEPTH_BOUNDS);
        }
        annotation { "Group Name" : "Bevel gears", "Collapsed By Default" : false }
        {
            annotation { "Name" : "Module" }
            isLength(definition.bevelModule, MODULE_BOUNDS);
            annotation { "Name" : "Pinion teeth (on the hex shaft)" }
            isInteger(definition.pinionTeeth, PINION_BOUNDS);
            annotation { "Name" : "Gear teeth (on the axle)" }
            isInteger(definition.gearTeeth, GEAR_BOUNDS);
            annotation { "Name" : "Face width" }
            isLength(definition.faceWidth, FACE_BOUNDS);
            annotation { "Name" : "Back thickness behind the teeth" }
            isLength(definition.gearBack, BACK_BOUNDS);
            annotation { "Name" : "Pinion profile shift (gear gets the opposite; avoids undercut on a small pinion)" }
            isReal(definition.profileShift, SHIFT_BOUNDS);
            annotation { "Name" : "Bevel backlash (tooth thinning for printing)" }
            isLength(definition.bevelBacklash, BEVEL_BACKLASH_BOUNDS);
        }
        annotation { "Group Name" : "Shafts and fits", "Collapsed By Default" : false }
        {
            annotation { "Name" : "Hex shaft across flats" }
            isLength(definition.hexAcrossFlats, HEX_BOUNDS);
            annotation { "Name" : "Hex bore clearance" }
            isLength(definition.hexClearance, FIT_BOUNDS);
            annotation { "Name" : "Pinion spacer wall at the hex corners (2 lines of your nozzle)" }
            isLength(definition.spacerWall, SPACER_WALL_BOUNDS);
            annotation { "Name" : "Pinion spacer clearance to the treads" }
            isLength(definition.spacerClearance, SPACER_CLEAR_BOUNDS);
            annotation { "Name" : "Bearing seat oversize (diameter)" }
            isLength(definition.seatOversize, SEAT_BOUNDS);
            annotation { "Name" : "Drive shaft sleeve outside diameter (608 bore)" }
            isLength(definition.sleeveDiameter, SLEEVE_BOUNDS);
        }
        annotation { "Group Name" : "Fork", "Collapsed By Default" : false }
        {
            annotation { "Name" : "Running clearance" }
            isLength(definition.gap, GAP_BOUNDS);
            annotation { "Name" : "Wall around bearings" }
            isLength(definition.wall, WALL_BOUNDS);
            annotation { "Name" : "Top plate thickness" }
            isLength(definition.forkPlate, PLATE_BOUNDS);
            annotation { "Name" : "Swivel tube diameter (6003 bore)" }
            isLength(definition.tubeDiameter, TUBE_BOUNDS);
            annotation { "Name" : "Swivel tube top height (above the floor)" }
            isLength(definition.tubeTop, TUBE_TOP_BOUNDS);
        }
        annotation { "Name" : "Show the hex drive shaft", "Default" : true }
        definition.showShafts is boolean;
    }
    {
        const mm = millimeter;
        const R = definition.wheelDiameter / 2;
        const axleZ = R;
        const rimOuter = R - definition.treadThickness;
        const rimInner = rimOuter - definition.rimThickness;
        const gap = definition.gap;

        // ---- Bevel geometry ----------------------------------------------------
        // Apex on the axle, under the steering axis. Pinion on the hex shaft,
        // gear on the axle on the -Y side.
        const m = definition.bevelModule;
        const rp = m * definition.pinionTeeth / 2;          // pitch radii
        const rg = m * definition.gearTeeth / 2;
        const gp = atan(definition.pinionTeeth / definition.gearTeeth);   // pinion pitch cone half-angle
        const coneDist = sqrt(rp * rp + rg * rg);
        if (definition.faceWidth >= coneDist * 0.6)
            throw regenError("Face width is too big for these gears.", ["faceWidth"]);
        const toeFraction = (coneDist - definition.faceWidth) / coneDist;
        const gg = 90 * degree - gp;                        // gear pitch cone half-angle
        const xs = definition.profileShift;                 // pinion +x, gear -x (long/short addendum)
        // Tip radii on the heel planes (the teeth are lofted from the heel plane towards the apex).
        const pinionOuter = bevelRadiusOnHeelPlane(rp, rg, m * (1 + xs), gp);
        const gearOuter = bevelRadiusOnHeelPlane(rg, rp, m * (1 - xs), gg);
        const pinionHeelZ = axleZ + rg;                     // pinion heel plane
        const pinionBackZ = pinionHeelZ + definition.gearBack;
        const gearHeelY = -rp;                              // gear heel plane
        const gearBackY = gearHeelY - definition.gearBack;

        // Everything between the treads has to stay inside the rim.
        const pinionCorner = sqrt(pinionOuter * pinionOuter + (pinionBackZ - axleZ) * (pinionBackZ - axleZ));
        if (pinionCorner > rimInner - gap)
            throw regenError("The pinion doesn't fit inside the wheel rim: use smaller gears or a bigger wheel.",
                ["bevelModule", "pinionTeeth", "gearTeeth", "wheelDiameter"]);
        if (gearOuter > axleZ - 2 * mm)
            throw regenError("The bevel gear on the axle would touch the floor.", ["gearTeeth", "bevelModule"]);
        const hexCorner = definition.hexAcrossFlats / sqrt(3) + definition.hexClearance;
        if (definition.axleTubeRadius > rg * (1 - definition.faceWidth / coneDist) - gap)
            throw regenError("The axle tube would hit the pinion: make it at most " ~
                toString(roundToPrecision((rg * (1 - definition.faceWidth / coneDist) - gap) / mm, 1)) ~ " mm in radius.", ["axleTubeRadius"]);
        if ((definition.journalDiameter - definition.insertHole) / 2 < 1.25 * mm)
            throw regenError("Less than 1.25 mm of wall around the heat-set insert: use a smaller insert or a bigger journal.",
                ["insertHole", "journalDiameter"]);
        if (definition.collarRadius >= B608_INNER_RACE / 2)
            throw regenError("The collar must be smaller than the 608's inner ring (" ~
                toString(roundToPrecision(B608_INNER_RACE / 2 / mm, 1)) ~ " mm radius) so it clears the arm's lip.", ["collarRadius"]);
        // The pinion spacer is the widest thing that passes between the treads.
        const spacerNarrowR = hexCorner + definition.spacerWall;
        const minTreadGap = 2 * (spacerNarrowR + definition.spacerClearance);
        if (definition.treadGap < minTreadGap - TOLERANCE.zeroLength * meter)
            throw regenError("The pinion spacer doesn't fit between the treads: make the tread gap at least " ~
                toString(roundToPrecision(minTreadGap / mm, 2)) ~ " mm (or use a smaller hex or thinner spacer wall).",
                ["treadGap", "spacerWall", "spacerClearance", "hexAcrossFlats"]);

        // ---- Wheel and fork layout along Y -----------------------------------------
        const t0 = definition.treadGap / 2;                 // treads span |y| t0..t1
        const t1 = t0 + definition.treadWidth;
        const dishPos = pinionOuter + gap;                  // +Y side: clear of the pinion
        const dishNeg = max(pinionOuter, -gearBackY) + gap; // -Y side: clear of the gear and pinion
        const hubOut = max(t1, max(dishPos, dishNeg) + definition.hubExtra);
        const armIn = hubOut + gap;
        const armOut = armIn + B608_W + definition.wall;
        const armHalfX = B608_OD / 2 + definition.wall;
        const forkTop0 = max(definition.wheelDiameter, pinionBackZ) + gap;
        const forkTop1 = forkTop0 + definition.forkPlate;
        if (definition.tubeTop <= forkTop1 + 10 * mm)
            throw regenError("The swivel tube top must be well above the fork's top plate (" ~
                toString(roundToPrecision(forkTop1 / mm, 1)) ~ " mm).", ["tubeTop"]);

        const origin = vector(0, 0, 0) * meter;
        const zAxis = line(origin, vector(0, 0, 1));
        const axleOrigin = vector(0 * mm, 0 * mm, axleZ);
        const axleAxis = line(axleOrigin, vector(0, 1, 0));
        // Sketch planes for revolving: (u, v) = (y, distance from the axle) and (x, z).
        const axlePlane = plane(axleOrigin, vector(1, 0, 0), vector(0, 1, 0));
        const steerPlane = plane(origin, vector(0, -1, 0), vector(1, 0, 0));

        const hexTool = definition.hexAcrossFlats + 2 * definition.hexClearance;

        // ---- Fork ------------------------------------------------------------------------
        var forkParts = [];
        for (var s in [-1, 1])
        {
            const armId = id + ("arm" ~ (s > 0 ? "Pos" : "Neg"));
            fCuboid(context, armId, {
                    "corner1" : vector(-armHalfX, s * armIn, axleZ - armHalfX),
                    "corner2" : vector(armHalfX, s * armOut, forkTop1)
            });
            forkParts = append(forkParts, qCreatedBy(armId, EntityType.BODY));
        }
        fCuboid(context, id + "forkPlate", {
                "corner1" : vector(-armHalfX, -armOut, forkTop0),
                "corner2" : vector(armHalfX, armOut, forkTop1)
        });
        fCylinder(context, id + "tube", {
                "bottomCenter" : vector(0 * mm, 0 * mm, forkTop1 - 1 * mm),
                "topCenter" : vector(0 * mm, 0 * mm, definition.tubeTop),
                "radius" : definition.tubeDiameter / 2
        });
        // Raised ring on top of the fork plate: the lower 6003's inner ring sits on it, so
        // the robot's weight goes housing -> outer ring -> balls -> inner ring -> fork,
        // and the outer ring stays clear of the spinning fork.
        fCylinder(context, id + "shoulder", {
                "bottomCenter" : vector(0 * mm, 0 * mm, forkTop1 - 0.5 * mm),
                "topCenter" : vector(0 * mm, 0 * mm, forkTop1 + SHOULDER_HEIGHT),
                "radius" : B6003_INNER_RING_OD / 2
        });
        forkParts = concatenateArrays([forkParts, [qCreatedBy(id + "forkPlate", EntityType.BODY), qCreatedBy(id + "tube", EntityType.BODY),
                qCreatedBy(id + "shoulder", EntityType.BODY)]]);
        opBoolean(context, id + "forkUnion", {
                "tools" : qUnion(forkParts),
                "operationType" : BooleanOperationType.UNION
        });
        // After the union, the query over all the pieces resolves to the merged fork.
        const fork = qUnion(forkParts);

        // Axle bearings go in from the OUTSIDE of each arm (after the wheel assembly is
        // in place), against a lip on the inside. The lip's hole clears the inner ring
        // and the journal's collar.
        var forkCuts = [];
        for (var s in [-1, 1])
        {
            const tag = s > 0 ? "Pos" : "Neg";
            fCylinder(context, id + ("seat" ~ tag), {
                    "bottomCenter" : vector(0 * mm, s * (armIn + definition.wall), axleZ),
                    "topCenter" : vector(0 * mm, s * (armOut + 1 * mm), axleZ),
                    "radius" : (B608_OD + definition.seatOversize) / 2
            });
            fCylinder(context, id + ("lipHole" ~ tag), {
                    "bottomCenter" : vector(0 * mm, s * (armIn - 1 * mm), axleZ),
                    "topCenter" : vector(0 * mm, s * (armIn + definition.wall + 0.1 * mm), axleZ),
                    "radius" : B608_INNER_RACE / 2
            });
            forkCuts = concatenateArrays([forkCuts, [qCreatedBy(id + ("seat" ~ tag), EntityType.BODY), qCreatedBy(id + ("lipHole" ~ tag), EntityType.BODY)]]);
        }
        // Hex shaft bearing in the top plate, from below; clearance for the inner race and
        // the hex up through the rest of the plate and the swivel tube.
        fCylinder(context, id + "hexSeat", {
                "bottomCenter" : vector(0 * mm, 0 * mm, forkTop0 - 1 * mm),
                "topCenter" : vector(0 * mm, 0 * mm, forkTop0 + B608_W),
                "radius" : (B608_OD + definition.seatOversize) / 2
        });
        fCylinder(context, id + "hexBore", {
                "bottomCenter" : vector(0 * mm, 0 * mm, forkTop0),
                "topCenter" : vector(0 * mm, 0 * mm, definition.tubeTop + 1 * mm),
                "radius" : hexCorner + 0.4 * mm
        });
        // The inner race needs room to spin just above the bearing.
        fCylinder(context, id + "hexRaceRelief", {
                "bottomCenter" : vector(0 * mm, 0 * mm, forkTop0 + B608_W - 0.1 * mm),
                "topCenter" : vector(0 * mm, 0 * mm, forkTop0 + B608_W + 0.6 * mm),
                "radius" : B608_INNER_RACE / 2
        });
        forkCuts = concatenateArrays([forkCuts, [qCreatedBy(id + "hexSeat", EntityType.BODY),
                qCreatedBy(id + "hexBore", EntityType.BODY), qCreatedBy(id + "hexRaceRelief", EntityType.BODY)]]);
        opBoolean(context, id + "forkCuts", {
                "tools" : qUnion(forkCuts),
                "targets" : fork,
                "operationType" : BooleanOperationType.SUBTRACTION
        });
        // Round off the fork's corners: trim it to a circle that still leaves 1.5 mm of wall
        // around the axle bearing seats, so it sweeps less as it steers.
        const forkSweep = sqrt(armOut * armOut + ((B608_OD + definition.seatOversize) / 2 + 1.5 * mm) * ((B608_OD + definition.seatOversize) / 2 + 1.5 * mm));
        fCylinder(context, id + "trimOuter", {
                "bottomCenter" : vector(0 * mm, 0 * mm, -10 * mm), "topCenter" : vector(0 * mm, 0 * mm, definition.tubeTop + 10 * mm),
                "radius" : forkSweep + 50 * mm
        });
        fCylinder(context, id + "trimInner", {
                "bottomCenter" : vector(0 * mm, 0 * mm, -20 * mm), "topCenter" : vector(0 * mm, 0 * mm, definition.tubeTop + 20 * mm),
                "radius" : forkSweep
        });
        opBoolean(context, id + "trimRing", { "tools" : qCreatedBy(id + "trimInner", EntityType.BODY),
                "targets" : qCreatedBy(id + "trimOuter", EntityType.BODY), "operationType" : BooleanOperationType.SUBTRACTION });
        opBoolean(context, id + "trimFork", { "tools" : qCreatedBy(id + "trimOuter", EntityType.BODY),
                "targets" : fork, "operationType" : BooleanOperationType.SUBTRACTION });
        setProperty(context, { "entities" : fork, "propertyType" : PropertyType.NAME, "value" : "Fork" });

        // ---- Wheel halves and treads -------------------------------------------------------
        var wheelBodies = [];
        for (var s in [-1, 1])
        {
            const tag = s > 0 ? "Pos" : "Neg";
            const dish = s > 0 ? dishPos : dishNeg;
            // The rim (under the tread) and a flat side set out beyond the gears (|y| from
            // the dish to the hub), so between the treads there's nothing inside the rim
            // for the pinion or gear to hit as the wheel turns.
            const points = [
                    vector(s * t0, rimOuter), vector(s * t1, rimOuter), vector(s * t1, rimInner),
                    vector(s * hubOut, rimInner), vector(s * hubOut, 0 * mm),
                    vector(s * dish, 0 * mm), vector(s * dish, rimInner), vector(s * t0, rimInner)
            ];
            const wheel = revolvePolygon(context, id + ("wheel" ~ tag), axlePlane, points, axleAxis,
                    "Wheel half (" ~ (s > 0 ? "pinion side" : "gear side") ~ ")");
            wheelBodies = append(wheelBodies, wheel);
            // TPU tread with the outer edge rounded off (as a chamfer here; fillet it in Onshape if you like).
            const round = min(definition.treadWidth, definition.treadThickness) * 0.75;
            const treadPoints = [
                    vector(s * t0, rimOuter), vector(s * t1, rimOuter), vector(s * t1, R - round),
                    vector(s * (t1 - round), R), vector(s * t0, R)
            ];
            revolvePolygon(context, id + ("tread" ~ tag), axlePlane, treadPoints, axleAxis, "Tread (TPU)");
        }

        // The axle is printed as part of the wheels: a thick tube between them (under
        // the pinion), then on each side a collar that presses on the 608's inner ring
        // and an 8 mm journal through it, with a hole for a heat-set insert so an M3
        // screw and washer can clamp the inner ring from outside.
        var axleParts = [];
        axleParts = append(axleParts, revolvePolygon(context, id + "axleTube", axlePlane, [
                vector(-hubOut, 0 * mm), vector(hubOut, 0 * mm),
                vector(hubOut, definition.axleTubeRadius), vector(-hubOut, definition.axleTubeRadius)
        ], axleAxis, "Axle tube"));
        for (var s in [-1, 1])
        {
            const tag = s > 0 ? "Pos" : "Neg";
            // The journal stops 0.3 mm short of the bearing's outer face, so the washer
            // clamps the inner ring rather than the plastic.
            const journalEnd = armOut - 0.3 * mm;
            axleParts = append(axleParts, revolvePolygon(context, id + ("journal" ~ tag), axlePlane, [
                    vector(s * (hubOut - 0.5 * mm), 0 * mm), vector(s * journalEnd, 0 * mm),
                    vector(s * journalEnd, definition.journalDiameter / 2),
                    vector(s * (armIn + definition.wall), definition.journalDiameter / 2),
                    vector(s * (armIn + definition.wall), definition.collarRadius),
                    vector(s * (hubOut - 0.5 * mm), definition.collarRadius)
            ], axleAxis, "Journal"));
        }
        opBoolean(context, id + "wheelUnion", {
                "tools" : qUnion(concatenateArrays([wheelBodies, axleParts])),
                "operationType" : BooleanOperationType.UNION
        });
        const wheelAssembly = qUnion(concatenateArrays([wheelBodies, axleParts]));
        var pilots = [];
        for (var s in [-1, 1])
        {
            const tag = s > 0 ? "Pos" : "Neg";
            fCylinder(context, id + ("pilot" ~ tag), {
                    "bottomCenter" : vector(0 * mm, s * (armOut - definition.insertDepth), axleZ),
                    "topCenter" : vector(0 * mm, s * (armOut + 1 * mm), axleZ),
                    "radius" : definition.insertHole / 2
            });
            pilots = append(pilots, qCreatedBy(id + ("pilot" ~ tag), EntityType.BODY));
        }
        opBoolean(context, id + "pilotCut", {
                "tools" : qUnion(pilots),
                "targets" : wheelAssembly,
                "operationType" : BooleanOperationType.SUBTRACTION
        });
        setProperty(context, { "entities" : wheelAssembly, "propertyType" : PropertyType.NAME,
                "value" : "Wheel assembly (wheels + axle; unite the bevel gear once it has teeth)" });

        // ---- Bevel gears (straight teeth, Tredgold's approximation) -----------------------------
        // Each tooth outline is an involute spur tooth of the equivalent ("virtual") gear on the
        // back cone, laid on the heel plane and lofted towards the cone apex, so every line of
        // every tooth runs to the apex. The pinion has a tooth centred on the line where the two
        // pitch cones touch (towards -Y) and the gear a gap there, so they mesh as generated.
        const apex = vector(0 * mm, 0 * mm, axleZ);
        const gearTeethBody = bevelGear(context, id + "gear", apex, vector(0, -1, 0), vector(0, 0, 1), definition.gearTeeth, gg,
                m, -xs, toeFraction, 180 * degree / definition.gearTeeth, definition.bevelBacklash);
        fCylinder(context, id + "gearBackDisc", {
                "bottomCenter" : vector(0 * mm, gearHeelY + 0.01 * mm, axleZ), "topCenter" : vector(0 * mm, gearBackY, axleZ),
                "radius" : bevelRadiusOnHeelPlane(rg, rp, -m * (1.25 + xs), gg)
        });
        // The gear is printed as part of the wheel assembly (it overlaps the axle tube).
        opBoolean(context, id + "gearIntoWheel", {
                "tools" : qUnion([gearTeethBody, qCreatedBy(id + "gearBackDisc", EntityType.BODY)]),
                "targets" : wheelAssembly,
                "operationType" : BooleanOperationType.UNION
        });
        setProperty(context, { "entities" : wheelAssembly, "propertyType" : PropertyType.NAME,
                "value" : "Wheel assembly (wheels, axle and " ~ toString(definition.gearTeeth) ~ "T bevel gear)" });

        // Pinion on the hex shaft: heel at axleZ + rg, toe nearer the apex, a back disc up to pinionBackZ.
        const pinionToeZ = axleZ + rg * toeFraction;
        const pinionTeethBody = bevelGear(context, id + "pinion", apex, vector(0, 0, 1), vector(0, -1, 0), definition.pinionTeeth, gp,
                m, xs, toeFraction, 0 * degree, definition.bevelBacklash);
        const pinionRootHeel = bevelRadiusOnHeelPlane(rp, rg, -m * (1.25 - xs), gp);
        if (pinionRootHeel * toeFraction - hexCorner < 0.6 * mm)
            throw regenError("The pinion's toe is too thin around the hex (" ~
                toString(roundToPrecision((pinionRootHeel * toeFraction - hexCorner) / mm, 2)) ~ " mm): use a smaller face width or more pinion teeth.",
                ["faceWidth", "pinionTeeth"]);
        fCylinder(context, id + "pinionBackDisc", {
                "bottomCenter" : vector(0 * mm, 0 * mm, pinionHeelZ - 0.01 * mm), "topCenter" : vector(0 * mm, 0 * mm, pinionBackZ),
                "radius" : pinionRootHeel
        });
        const pinion = qUnion([pinionTeethBody, qCreatedBy(id + "pinionBackDisc", EntityType.BODY)]);
        opBoolean(context, id + "pinionUnion", { "tools" : pinion, "operationType" : BooleanOperationType.UNION });
        setProperty(context, { "entities" : pinion, "propertyType" : PropertyType.NAME,
                "value" : "Bevel pinion (" ~ toString(definition.pinionTeeth) ~ "T)" });

        // ---- Pinion spacer ---------------------------------------------------------------------------
        // Wide on the pinion while it's still inside the rims' inner circle, thin between the treads,
        // and a flange under the 608's inner ring (narrower than the ring so it can't rub the outer one).
        const wideR = B608_INNER_RACE / 2 - 0.5 * mm;
        const flangeT = gap - 0.5 * mm;
        const wheelTop = definition.wheelDiameter;
        const flangeBottom = forkTop0 - flangeT;
        if (flangeBottom - wheelTop < 0.4 * mm)
            throw regenError("No room for the spacer's flange between the wheels and the 608: increase the gap.", ["gap"]);
        const insideRim = rimInner - gap;
        var wideTop = pinionBackZ;
        if (insideRim > wideR)
            wideTop = max(pinionBackZ, min(flangeBottom, axleZ + sqrt(insideRim * insideRim - wideR * wideR)));
        var spacerPoints = [vector(0 * mm, pinionBackZ)];
        if (wideTop > pinionBackZ)
            spacerPoints = concatenateArrays([spacerPoints, [vector(wideR, pinionBackZ), vector(wideR, wideTop)]]);
        spacerPoints = concatenateArrays([spacerPoints, [
                vector(spacerNarrowR, wideTop), vector(spacerNarrowR, flangeBottom),
                vector(wideR, flangeBottom), vector(wideR, forkTop0), vector(0 * mm, forkTop0)]]);
        const spacer = revolvePolygon(context, id + "pinionSpacer", steerPlane, spacerPoints, zAxis, "Pinion spacer");

        // ---- Drive shaft sleeve (hex inside, 608 bore outside) ---------------------------------
        const shaftSleeve = revolvePolygon(context, id + "shaftSleeve", steerPlane, [
                vector(0 * mm, forkTop0), vector(definition.sleeveDiameter / 2, forkTop0),
                vector(definition.sleeveDiameter / 2, forkTop0 + B608_W), vector(0 * mm, forkTop0 + B608_W)
        ], zAxis, "Hex sleeve (drive shaft)");

        // ---- Hex bore through the pinion, the spacer and the sleeve ----------------------------------
        const shaftHex = hexPrism(context, id + "shaftHexTool", vector(0 * mm, 0 * mm, pinionToeZ - 5 * mm),
                vector(0, 0, 1), definition.tubeTop - pinionToeZ + 10 * mm, hexTool);
        opBoolean(context, id + "shaftHexCut", {
                "tools" : shaftHex,
                "targets" : qUnion([pinion, spacer, shaftSleeve]),
                "operationType" : BooleanOperationType.SUBTRACTION
        });
        // Pinion, spacer and sleeve print as one part: it goes into the wheel with the pinion, and the
        // sleeve end slides up into the fork-top 608 as the wheel assembly goes up into the fork.
        opBoolean(context, id + "pinionOnePiece", {
                "tools" : qUnion([spacer, shaftSleeve]),
                "targets" : pinion,
                "operationType" : BooleanOperationType.UNION
        });
        setProperty(context, { "entities" : pinion, "propertyType" : PropertyType.NAME,
                "value" : "Bevel pinion + spacer + 608 sleeve (" ~ toString(definition.pinionTeeth) ~ "T, one print)" });

        // ---- Reference shafts ----------------------------------------------------------------------
        if (definition.showShafts)
        {
            const shaft = hexPrism(context, id + "shaft", vector(0 * mm, 0 * mm, pinionToeZ),
                    vector(0, 0, 1), definition.tubeTop + 25 * mm - pinionToeZ, definition.hexAcrossFlats);
            setProperty(context, { "entities" : shaft, "propertyType" : PropertyType.NAME, "value" : "Drive shaft (5 mm hex)" });
        }

        // ---- Mate connectors for the bought parts (Z points into the part; flip in the mate if needed) ----
        for (var s in [-1, 1])
        {
            const tag = s > 0 ? "Pos" : "Neg";
            // Axle 608: on the lip, the bearing goes outward from here.
            addMate(context, id + ("mate608" ~ tag), vector(0 * mm, s * (armIn + definition.wall), axleZ),
                    vector(1, 0, 0), vector(0, s, 0), fork, "608 axle bearing (" ~ (s > 0 ? "+Y" : "-Y") ~ " arm)");
            // Washer + M3 screw: on the bearing's outer face, pointing out of the fork.
            addMate(context, id + ("mateWasher" ~ tag), vector(0 * mm, s * armOut, axleZ),
                    vector(1, 0, 0), vector(0, s, 0), wheelAssembly, "Axle washer, M3 and insert (" ~ (s > 0 ? "+Y" : "-Y") ~ " side)");
        }
        addMate(context, id + "mate608Top", vector(0 * mm, 0 * mm, forkTop0 + B608_W), vector(1, 0, 0), vector(0, 0, -1),
                fork, "608 drive shaft bearing (top of its seat, bearing goes down)");
        addMate(context, id + "mate6003", vector(0 * mm, 0 * mm, forkTop1 + SHOULDER_HEIGHT), vector(1, 0, 0), vector(0, 0, 1),
                fork, "Lower 6003 (on the fork's ring)");
        // Pairs for revolute mates between groups (each pair is at the same point, same Z):
        // wheel on the fork's axle, and the drive shaft (pinion group) in the fork.
        addMate(context, id + "mateAxleFork", vector(0 * mm, 0 * mm, axleZ), vector(1, 0, 0), vector(0, 1, 0), fork, "Axle axis (fork side)");
        addMate(context, id + "mateAxleWheel", vector(0 * mm, 0 * mm, axleZ), vector(1, 0, 0), vector(0, 1, 0), wheelAssembly, "Axle axis (wheel side)");
        addMate(context, id + "mateShaftFork", vector(0 * mm, 0 * mm, pinionToeZ), vector(1, 0, 0), vector(0, 0, 1), fork,
                "Drive shaft axis (fork side; pairs with the shaft connector on the pinion)");
        addMate(context, id + "mateShaft", vector(0 * mm, 0 * mm, pinionToeZ), vector(1, 0, 0), vector(0, 0, 1),
                pinion, "Hex shaft bottom end (flush with the pinion toe, a flat facing X)");

        reportFeatureInfo(context, id,
                "Bevel: module " ~ toString(roundToPrecision(m / mm, 2)) ~ ", " ~ toString(definition.pinionTeeth) ~ "T / " ~
                toString(definition.gearTeeth) ~ "T, face " ~ toString(roundToPrecision(definition.faceWidth / mm, 1)) ~ " mm" ~
                "  |  Axle at " ~ toString(roundToPrecision(axleZ / mm, 1)) ~ " mm" ~
                "  |  Fork arms +/-" ~ toString(roundToPrecision(armOut / mm, 1)) ~ " mm" ~
                "  |  Fork top plate " ~ toString(roundToPrecision(forkTop0 / mm, 1)) ~ "-" ~ toString(roundToPrecision(forkTop1 / mm, 1)) ~ " mm" ~
                "  |  Pinion clears the rim by " ~ toString(roundToPrecision((rimInner - pinionCorner) / mm, 1)) ~ " mm" ~
                "  |  Spacer " ~ toString(roundToPrecision(2 * spacerNarrowR / mm, 2)) ~ " mm across between the treads; tread gap could be " ~
                toString(roundToPrecision(minTreadGap / mm, 2)) ~ " mm" ~
                "  |  Steering sweep radius " ~ toString(roundToPrecision(max(forkSweep,
                        max(sqrt(R * R + t1 * t1), sqrt(rimInner * rimInner + hubOut * hubOut))) / mm, 1)) ~ " mm (put this in the housing)" ~
                "  |  Lower 6003 sits at " ~ toString(roundToPrecision((forkTop1 + SHOULDER_HEIGHT) / mm, 1)) ~ " mm");
    });

/** Revolves a closed polygon (2D points in the plane's coordinates) a full turn and names the body. */
function revolvePolygon(context is Context, id is Id, sketchPlane is Plane, points is array, axis is Line, name is string) returns Query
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

/** A hexagonal prism starting at `start` and running `length` along `direction`. */
function hexPrism(context is Context, id is Id, start is Vector, direction is Vector, length is ValueWithUnits, acrossFlats is ValueWithUnits) returns Query
{
    const dir = normalize(direction);
    const sketchId = id + "sketch";
    const sketch = newSketchOnPlane(context, sketchId, { "sketchPlane" : plane(start, dir, perpendicularVector(dir)) });
    const cornerRadius = acrossFlats / sqrt(3);
    var points = [];
    for (var k = 0; k <= 6; k += 1)
    {
        const a = (k % 6) * PI / 3 * radian;
        points = append(points, vector(cornerRadius * cos(a), cornerRadius * sin(a)));
    }
    skPolyline(sketch, "hex", { "points" : points });
    skSolve(sketch);
    opExtrude(context, id + "extrude", {
            "entities" : qSketchRegion(sketchId),
            "direction" : dir,
            "endBound" : BoundingType.BLIND,
            "endDepth" : length
    });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(sketchId, EntityType.BODY) });
    return qCreatedBy(id + "extrude", EntityType.BODY);
}

/** A mate connector owned by a part: origin, X direction and Z direction (unitless vectors). The name is only for reading the code: FeatureScript can't name these. */
function addMate(context is Context, id is Id, origin is Vector, xAxis is Vector, zAxis is Vector, owner is Query, name is string)
{
    opMateConnector(context, id, { "coordSystem" : coordSystem(origin, xAxis, zAxis), "owner" : owner });
}

/**
 * Radius, on a bevel gear's heel plane, of the point a height h above the pitch circle on the
 * back cone (h < 0 for below), projected along the line to the apex.
 * r: pitch radius at the heel; a0: axial distance from the apex to the heel plane; delta: pitch cone angle.
 */
function bevelRadiusOnHeelPlane(r is ValueWithUnits, a0 is ValueWithUnits, h is ValueWithUnits, delta is ValueWithUnits) returns ValueWithUnits
{
    return (r + h * cos(delta)) * a0 / (a0 - h * sin(delta));
}

/**
 * A straight bevel gear: heel outline on the heel plane, the same outline scaled by toeFraction on
 * the toe plane, lofted. apex: where the cone axes meet; axisDir: from the apex towards the heel;
 * xDir: perpendicular to it, the direction of the first tooth's centre at phase 0. x: profile shift.
 */
function bevelGear(context is Context, id is Id, apex is Vector, axisDir is Vector, xDir is Vector, teeth is number,
    delta is ValueWithUnits, m is ValueWithUnits, x is number, toeFraction is number, phase is ValueWithUnits,
    backlash is ValueWithUnits) returns Query
{
    const pa = 20 * degree;
    const r = m * teeth / 2;
    const a0 = r / tan(delta);
    const cd = cos(delta);
    const zv = teeth / cd;                       // virtual spur gear on the back cone
    const rv = r / cd;
    const ha = m * (1 + x);
    const hf = m * (1.25 - x);
    const rbv = rv * cos(pa);
    const rav = rv + ha;
    const rfv = rv - hf;
    const rsv = max(rbv, rfv);
    const halfPitchAngle = ((PI / 2 + 2 * x * tan(pa)) / zv - backlash / (2 * rv)) * radian;
    const invP = tan(pa) - pa / radian;
    const n = 8;
    var pts = [];
    for (var k = 0; k < teeth; k += 1)
    {
        const tc = phase + k * 360 / teeth * degree;
        const psiS = bevelHalfAngle(rsv, rbv, halfPitchAngle, invP);
        const psiA = bevelHalfAngle(rav, rbv, halfPitchAngle, invP);
        if (rsv > rfv + 0.001 * millimeter)
            pts = append(pts, bevelHeelPoint(rfv - rv, -psiS, tc, r, a0, delta));
        for (var i = 0; i <= n; i += 1)
        {
            const rho = rsv + (rav - rsv) * i / n;
            pts = append(pts, bevelHeelPoint(rho - rv, -bevelHalfAngle(rho, rbv, halfPitchAngle, invP), tc, r, a0, delta));
        }
        for (var i = 1; i <= 2; i += 1)
            pts = append(pts, bevelHeelPoint(ha, -psiA + 2 * psiA * i / 3, tc, r, a0, delta));
        for (var i = n; i >= 0; i -= 1)
        {
            const rho = rsv + (rav - rsv) * i / n;
            pts = append(pts, bevelHeelPoint(rho - rv, bevelHalfAngle(rho, rbv, halfPitchAngle, invP), tc, r, a0, delta));
        }
        if (rsv > rfv + 0.001 * millimeter)
            pts = append(pts, bevelHeelPoint(rfv - rv, psiS, tc, r, a0, delta));
        const spanV = 360 / zv * degree;         // tooth-to-tooth on the virtual gear
        for (var i = 1; i <= 2; i += 1)
            pts = append(pts, bevelHeelPoint(rfv - rv, psiS + (spanV - 2 * psiS) * i / 3, tc, r, a0, delta));
    }
    pts = append(pts, pts[0]);
    var toePts = [];
    for (var p in pts)
        toePts = append(toePts, p * toeFraction);
    const heelId = id + "heel";
    const heel = newSketchOnPlane(context, heelId, { "sketchPlane" : plane(apex + axisDir * a0, axisDir, xDir) });
    skPolyline(heel, "teeth", { "points" : pts });
    skSolve(heel);
    const toeId = id + "toe";
    const toe = newSketchOnPlane(context, toeId, { "sketchPlane" : plane(apex + axisDir * (a0 * toeFraction), axisDir, xDir) });
    skPolyline(toe, "teeth", { "points" : toePts });
    skSolve(toe);
    opLoft(context, id + "loft", {
            "profileSubqueries" : [qSketchRegion(heelId), qSketchRegion(toeId)],
            "bodyType" : ToolBodyType.SOLID
    });
    opDeleteBodies(context, id + "deleteSketches", { "entities" : qUnion([qCreatedBy(heelId, EntityType.BODY), qCreatedBy(toeId, EntityType.BODY)]) });
    return qCreatedBy(id + "loft", EntityType.BODY);
}

/** Half the angular thickness (on the virtual spur gear) of an involute tooth at radius rho. */
function bevelHalfAngle(rho is ValueWithUnits, rb is ValueWithUnits, halfPitchAngle is ValueWithUnits, invP is number) returns ValueWithUnits
{
    const alpha = acos(min(1, rb / rho));
    return halfPitchAngle + (invP - (tan(alpha) - alpha / radian)) * radian;
}

/** A point of the virtual gear (height h above its pitch circle, angle phiV from the tooth centre) on the heel plane. */
function bevelHeelPoint(h is ValueWithUnits, phiV is ValueWithUnits, toothCentre is ValueWithUnits, r is ValueWithUnits,
    a0 is ValueWithUnits, delta is ValueWithUnits) returns Vector
{
    const rho = bevelRadiusOnHeelPlane(r, a0, h, delta);
    const theta = toothCentre + phiV / cos(delta);
    return vector(rho * cos(theta), rho * sin(theta));
}
