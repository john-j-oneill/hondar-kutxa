FeatureScript 2491;
import(path : "onshape/std/common.fs", version : "2491.0");
// ^ Replace the two lines above with the two lines Onshape puts at the top of a
//   new Feature Studio, so the version numbers match your Onshape.

/*
 * Ball race: a printable angular-contact ball bearing for a swerve module's
 * steering axis, using loose bearing balls (e.g. 3/16" steel balls).
 *
 * Makes (around the Z axis, centred on the origin or on a chosen mate connector):
 *   - Inner race, lower and upper halves (split so both print groove-up)
 *   - Outer race base and outer race clamp ring, with an adjustment gap between
 *     them: tightening the clamp bolts closes the gap and preloads the balls
 *   - Optionally the balls themselves, for checking fits (exclude them from printing)
 *
 * Section, looking at the ring from the side (r = radius, z = height):
 *
 *        inner ring   gap   outer ring
 *   z ^  |  upper  |  ( )  |  clamp  |   <- each ball touches the inner ring at two
 *     |  |---------|  (o)  |~~gap~~~~|      points and the outer ring at two points,
 *     |  |  lower  |  ( )  |  base   |      at +/- the contact angle (gothic arch)
 *     +--------------------------------> r
 *
 * Assembly: put the inner halves together, stand them in the outer base, roll
 * the balls into the groove between them, then bolt the clamp ring on and
 * tighten until there's no play but it still turns freely.
 */

const BALL_BOUNDS = { (millimeter) : [1, 4.7625, 25] } as LengthBoundSpec;
const PITCH_BOUNDS = { (millimeter) : [10, 60, 500] } as LengthBoundSpec;
const HEIGHT_BOUNDS = { (millimeter) : [3, 12, 100] } as LengthBoundSpec;
const WALL_BOUNDS = { (millimeter) : [2, 8, 100] } as LengthBoundSpec;
const OUTER_WALL_BOUNDS = { (millimeter) : [2, 10, 100] } as LengthBoundSpec;
const GAP_BOUNDS = { (millimeter) : [0.1, 1.0, 5] } as LengthBoundSpec;
const ADJUST_BOUNDS = { (millimeter) : [0, 0.4, 3] } as LengthBoundSpec;
const HOLE_BOUNDS = { (millimeter) : [1, 3.4, 20] } as LengthBoundSpec;
const PILOT_BOUNDS = { (millimeter) : [0.5, 2.6, 20] } as LengthBoundSpec;
const CONTACT_BOUNDS = { (degree) : [15, 45, 60] } as AngleBoundSpec;
const CONFORMITY_BOUNDS = { (unitless) : [0.505, 0.53, 0.7] } as RealBoundSpec;
const OUTER_BOLT_BOUNDS = { (unitless) : [0, 6, 48] } as IntegerBoundSpec;
const INNER_BOLT_BOUNDS = { (unitless) : [0, 4, 48] } as IntegerBoundSpec;

annotation { "Feature Type Name" : "Ball race",
             "Feature Type Description" : "Printable split ball race for loose bearing balls" }
export const ballRace = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Ball diameter" }
        isLength(definition.ballDiameter, BALL_BOUNDS);

        annotation { "Name" : "Ball circle diameter (through ball centres)" }
        isLength(definition.pitchDiameter, PITCH_BOUNDS);

        annotation { "Name" : "Race height" }
        isLength(definition.height, HEIGHT_BOUNDS);

        annotation { "Name" : "Inner ring wall (radial)" }
        isLength(definition.innerWall, WALL_BOUNDS);

        annotation { "Name" : "Outer ring wall (radial)" }
        isLength(definition.outerWall, OUTER_WALL_BOUNDS);

        annotation { "Name" : "Contact angle" }
        isAngle(definition.contactAngle, CONTACT_BOUNDS);

        annotation { "Name" : "Groove conformity (groove radius / ball diameter)" }
        isReal(definition.conformity, CONFORMITY_BOUNDS);

        annotation { "Name" : "Gap between inner and outer rings" }
        isLength(definition.ringGap, GAP_BOUNDS);

        annotation { "Name" : "Adjustment gap between outer base and clamp ring" }
        isLength(definition.adjustGap, ADJUST_BOUNDS);

        annotation { "Name" : "Outer clamp bolts" }
        isInteger(definition.outerBolts, OUTER_BOLT_BOUNDS);

        annotation { "Name" : "Inner ring bolts" }
        isInteger(definition.innerBolts, INNER_BOLT_BOUNDS);

        annotation { "Name" : "Bolt clearance hole diameter (upper parts)" }
        isLength(definition.clearanceHole, HOLE_BOUNDS);

        annotation { "Name" : "Bolt pilot / insert hole diameter (lower parts)" }
        isLength(definition.pilotHole, PILOT_BOUNDS);

        annotation { "Name" : "Show balls", "Default" : true }
        definition.showBalls is boolean;

        annotation { "Name" : "Location (optional mate connector)",
                     "Filter" : BodyType.MATE_CONNECTOR, "MaxNumberOfPicks" : 1 }
        definition.location is Query;
    }
    {
        const d = definition.ballDiameter;
        const rb = d / 2;
        const rp = definition.pitchDiameter / 2;
        const rg = definition.conformity * d;          // groove arc radius
        const e = rg - rb;                             // offset of each groove arc's centre
        const a = definition.contactAngle;
        const h = definition.height / 2;
        const g = definition.ringGap / 2;
        const adj = definition.adjustGap / 2;

        const innerOut = rp - g;                       // inner ring outer radius
        const innerIn = innerOut - definition.innerWall;
        const outerIn = rp + g;                        // outer ring inner radius
        const outerOut = outerIn + definition.outerWall;

        // How deep the grooves cut into each ring, to check there's wall left for bolts.
        const grooveDepth = rb + e + 0.1 * millimeter;
        if (innerIn <= 0 * meter)
            throw regenError("The inner ring wall is wider than the race radius.", ["innerWall", "pitchDiameter"]);
        if (definition.innerWall < grooveDepth + 1.5 * millimeter)
            throw regenError("Inner ring wall too thin for the groove: make it at least " ~
                toString(roundToPrecision((grooveDepth + 1.5 * millimeter) / millimeter, 1)) ~ " mm.", ["innerWall"]);
        if (definition.outerWall < grooveDepth + 1.5 * millimeter)
            throw regenError("Outer ring wall too thin for the groove.", ["outerWall"]);
        if (definition.height < d + 2 * millimeter)
            throw regenError("Race height should be at least the ball diameter plus 2 mm.", ["height"]);
        if (adj >= rb * sin(a) * 0.8)
            throw regenError("Adjustment gap is too big for this ball size and contact angle.", ["adjustGap"]);

        const origin = vector(0, 0, 0) * meter;
        const zAxis = line(origin, vector(0, 0, 1));
        // Sketches are drawn in the radius/height plane: x = radius, y = height.
        const sectionPlane = plane(origin, vector(0, -1, 0), vector(1, 0, 0));

        // ---- Ring bodies: revolved rectangles ---------------------------------
        const rings = [
            ["innerLower", innerIn, innerOut, -h, 0 * meter, "Inner race, lower"],
            ["innerUpper", innerIn, innerOut, 0 * meter, h, "Inner race, upper"],
            ["outerBase", outerIn, outerOut, -h, -adj, "Outer race, base"],
            ["outerClamp", outerIn, outerOut, adj, h, "Outer race, clamp ring"]
        ];
        for (var ring in rings)
        {
            const sketchId = id + (ring[0] ~ "Sketch");
            const sketch = newSketchOnPlane(context, sketchId, { "sketchPlane" : sectionPlane });
            skRectangle(sketch, "rect", {
                    "firstCorner" : vector(ring[1], ring[3]),
                    "secondCorner" : vector(ring[2], ring[4])
            });
            skSolve(sketch);
            opRevolve(context, id + ring[0], {
                    "entities" : qSketchRegion(sketchId),
                    "axis" : zAxis,
                    "angleForward" : 2 * PI * radian
            });
            setProperty(context, {
                    "entities" : qCreatedBy(id + ring[0], EntityType.BODY),
                    "propertyType" : PropertyType.NAME,
                    "value" : ring[5]
            });
            opDeleteBodies(context, id + (ring[0] ~ "DeleteSketch"), { "entities" : qCreatedBy(sketchId, EntityType.BODY) });
        }
        const innerBodies = qUnion([qCreatedBy(id + "innerLower", EntityType.BODY), qCreatedBy(id + "innerUpper", EntityType.BODY)]);
        const outerBodies = qUnion([qCreatedBy(id + "outerBase", EntityType.BODY), qCreatedBy(id + "outerClamp", EntityType.BODY)]);

        // ---- Gothic-arch grooves ------------------------------------------------
        // Each ring's groove is two circles of radius rg, offset from the ball centre
        // so the ball touches each arc at +/- the contact angle.
        //   inner ring: contacts face inward, arc centres at (rp + e cos a, -/+ e sin a)
        //   outer ring: contacts face outward, arc centres at (rp - e cos a, -/+ e sin a)
        const grooves = [
            ["innerGrooveA", rp + e * cos(a), -e * sin(a), innerBodies],
            ["innerGrooveB", rp + e * cos(a), e * sin(a), innerBodies],
            ["outerGrooveA", rp - e * cos(a), -e * sin(a), outerBodies],
            ["outerGrooveB", rp - e * cos(a), e * sin(a), outerBodies]
        ];
        for (var groove in grooves)
        {
            const sketchId = id + (groove[0] ~ "Sketch");
            const sketch = newSketchOnPlane(context, sketchId, { "sketchPlane" : sectionPlane });
            skCircle(sketch, "circle", { "center" : vector(groove[1], groove[2]), "radius" : rg });
            skSolve(sketch);
            opRevolve(context, id + groove[0], {
                    "entities" : qSketchRegion(sketchId),
                    "axis" : zAxis,
                    "angleForward" : 2 * PI * radian
            });
            opDeleteBodies(context, id + (groove[0] ~ "DeleteSketch"), { "entities" : qCreatedBy(sketchId, EntityType.BODY) });
            opBoolean(context, id + (groove[0] ~ "Cut"), {
                    "tools" : qCreatedBy(id + groove[0], EntityType.BODY),
                    "targets" : groove[3],
                    "operationType" : BooleanOperationType.SUBTRACTION
            });
        }

        // ---- Bolt holes ------------------------------------------------------------
        // Clearance holes through the upper part, pilot (or heat-set insert) holes in
        // the lower part. Inner bolts are offset half a pitch from the outer ones.
        const innerBoltRadius = (innerIn + (innerOut - grooveDepth)) / 2;
        const outerBoltRadius = ((outerIn + grooveDepth) + outerOut) / 2;
        const bolts = [
            ["outer", definition.outerBolts, outerBoltRadius, 0,
                qCreatedBy(id + "outerClamp", EntityType.BODY), qCreatedBy(id + "outerBase", EntityType.BODY)],
            ["inner", definition.innerBolts, innerBoltRadius, 0.5,
                qCreatedBy(id + "innerUpper", EntityType.BODY), qCreatedBy(id + "innerLower", EntityType.BODY)]
        ];
        for (var boltSet in bolts)
        {
            const count = boltSet[1];
            for (var i = 0; i < count; i += 1)
            {
                const theta = 2 * PI * (i + boltSet[3]) / count * radian;
                const x = boltSet[2] * cos(theta);
                const y = boltSet[2] * sin(theta);
                const clearanceId = id + (boltSet[0] ~ "Clearance" ~ toString(i));
                const pilotId = id + (boltSet[0] ~ "Pilot" ~ toString(i));
                fCylinder(context, clearanceId, {
                        "bottomCenter" : vector(x, y, -1 * millimeter),
                        "topCenter" : vector(x, y, h + 1 * millimeter),
                        "radius" : definition.clearanceHole / 2
                });
                fCylinder(context, pilotId, {
                        "bottomCenter" : vector(x, y, -h - 1 * millimeter),
                        "topCenter" : vector(x, y, 1 * millimeter),
                        "radius" : definition.pilotHole / 2
                });
                opBoolean(context, id + (boltSet[0] ~ "ClearanceCut" ~ toString(i)), {
                        "tools" : qCreatedBy(clearanceId, EntityType.BODY),
                        "targets" : boltSet[4],
                        "operationType" : BooleanOperationType.SUBTRACTION
                });
                opBoolean(context, id + (boltSet[0] ~ "PilotCut" ~ toString(i)), {
                        "tools" : qCreatedBy(pilotId, EntityType.BODY),
                        "targets" : boltSet[5],
                        "operationType" : BooleanOperationType.SUBTRACTION
                });
            }
        }

        // ---- Balls ---------------------------------------------------------------------
        // A full ring of balls, less one so they don't jam against each other.
        const ballCount = floor(PI * definition.pitchDiameter / d) - 1;
        if (definition.showBalls)
        {
            // One ball: a half-disc in the section plane spun about a vertical
            // axis through the ball's centre...
            const ballSketchId = id + "ballSketch";
            const ballSketch = newSketchOnPlane(context, ballSketchId, { "sketchPlane" : sectionPlane });
            skArc(ballSketch, "arc", {
                    "start" : vector(rp, -rb),
                    "mid" : vector(rp + rb, 0 * meter),
                    "end" : vector(rp, rb)
            });
            skLineSegment(ballSketch, "line", { "start" : vector(rp, rb), "end" : vector(rp, -rb) });
            skSolve(ballSketch);
            opRevolve(context, id + "ball", {
                    "entities" : qSketchRegion(ballSketchId),
                    "axis" : line(vector(rp, 0 * meter, 0 * meter), vector(0, 0, 1)),
                    "angleForward" : 2 * PI * radian
            });
            opDeleteBodies(context, id + "ballDeleteSketch", { "entities" : qCreatedBy(ballSketchId, EntityType.BODY) });

            // ...then copied around the ring.
            var transforms = [];
            var names = [];
            for (var i = 1; i < ballCount; i += 1)
            {
                transforms = append(transforms, rotationAround(zAxis, 2 * PI * i / ballCount * radian));
                names = append(names, "ball" ~ toString(i));
            }
            if (size(transforms) > 0)
            {
                opPattern(context, id + "balls", {
                        "entities" : qCreatedBy(id + "ball", EntityType.BODY),
                        "transforms" : transforms,
                        "instanceNames" : names
                });
            }
            setProperty(context, {
                    "entities" : qUnion([qCreatedBy(id + "ball", EntityType.BODY), qCreatedBy(id + "balls", EntityType.BODY)]),
                    "propertyType" : PropertyType.NAME,
                    "value" : "Ball"
            });
        }

        // ---- Place it ------------------------------------------------------------------
        if (!isQueryEmpty(context, definition.location))
        {
            const cSys = evMateConnector(context, { "mateConnector" : definition.location });
            opTransform(context, id + "place", {
                    "bodies" : qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID),
                    "transform" : toWorld(cSys)
            });
        }

        reportFeatureInfo(context, id, "Balls: " ~ toString(ballCount) ~
                "  |  Inner race bore: " ~ toString(roundToPrecision(2 * innerIn / millimeter, 2)) ~ " mm" ~
                "  |  Outer race OD: " ~ toString(roundToPrecision(2 * outerOut / millimeter, 2)) ~ " mm");
    });
