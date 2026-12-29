FeatureScript 2491;
import(path : "onshape/std/common.fs", version : "2491.0");
// ^ Replace the two lines above with the two lines Onshape puts at the top of a
//   new Feature Studio, so the version numbers match your Onshape.

/*
 * Swervo module: one feature for a whole Swervo swerve module. It builds the
 * steering part (fork, wheel, bevel gears; see "Swervo fork" below) and then the
 * fixed part around it (plates, motor and servo mounts, pulleys, drive belt; see
 * "Swervo housing" below). The housing takes the lower 6003's height, the
 * steering sweep and the hex size from the fork, so nothing is copied by hand.
 *
 * Almost every number is a constant in FORK_FIXED or HOUSING_FIXED below: edit
 * them there, so changes show up in git. The feature dialog holds only the
 * printer fits.
 *
 * A second feature, "Swervo test coupons", prints small test pieces at stepped
 * sizes for setting those printer fits (see the README).
 *
 * A third, "Swervo basket", is the frame between two modules: a tub that hangs on
 * dovetails on the modules' corner pillars (four modules and four baskets make the robot).
 */

/*
 * Swervo fork (the steering part): the rotating part of a split-wheel swerve module.
 *
 * Coordinates: Z up with the floor at Z = 0, the steering axis is the Z axis,
 * and the wheel axle runs along Y. Everything is centred on the origin, so put
 * the feature in a Part Studio and position the parts from there.
 *
 *   - Fork top: a plate holding a 608 for the hex drive shaft just above the pinion,
 *     and the 17 mm swivel tube going up through the two 6003s (the housing adds the
 *     module pulley, printed onto the tube over the lower 6003).
 *   - Two bolt-on fork arms, each holding a 608 for its wheel half's journal. An arm's
 *     tongue slides into a slot under the plate (open outward, closed inward, so it
 *     sets the bevel mesh) and two M3s from the top of the plate hold it.
 *   - Two wheel halves, each with an 8 mm journal through its arm's 608, against a
 *     collar inside. The -Y half carries the axle tube across to just short of the
 *     +Y wheel, where three dog tabs carry the drive into the +Y half. One M3 bolt
 *     right through the axle, its head sunk in a printed cap in the +Y 608's bore and
 *     its end in an insert in a cap in the -Y one, clamps both bearings' inner rings
 *     and the two halves together. The journals stop short of the caps' barrels so
 *     the caps' flanges clamp the rings.
 *     Assembly: put the pinion part up into the fork top's 608; build each wheel half
 *     into its arm; slide the -Y arm and half in along the axle (the gear meshes as it
 *     comes in), screw it up; then the +Y arm and half (tabs into notches), screw it up.
 *   - Two TPU treads, rounded on the outside so the contact stays near the middle.
 *   - Straight bevel pinion and gear with real teeth (Tredgold's approximation: involute
 *     teeth of the equivalent spur gear on the back cone, lofted to the apex), with a
 *     profile shift so the 12-tooth pinion isn't undercut. The gear is part of the
 *     -Y wheel half; the pinion has the hex bore.
 *   - A pinion spacer carries the bevel's upward push on the pinion into the inner
 *     ring of the 608 in the fork top: wide on the pinion, thin (one or two nozzle
 *     lines outside the hex corners) where it passes between the treads, and a thin
 *     flange under the 608's inner ring. The tread gap is set by this spacer.
 *     The pinion, spacer and the fork-top 608's hex sleeve are one printed part.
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

/*
 * Swervo housing (the fixed part): the parts that don't turn with steering, plus placeholders for
 * the pulleys and the drive belt. Uses the same coordinates as the Swervo fork
 * feature (Z up from the floor, steering axis = Z), so with both at their
 * defaults they line up.
 *
 * Bottom to top along the steering axis:
 *   fork top -> lower 6003 (held in the lower plate; locating) -> steering pulley
 *   (its hub clamps the lower 6003's inner ring from above) -> upper 6003 (in the
 *   top plate's boss; a collar on the pulley stops it 0.3 mm under its inner ring) -> 608 for the hex shaft in the top of the plate -> drive
 *   pulley on the hex (its sleeve down in that 608, its clamp on top).
 *
 * The drive motor hangs upside down under the top plate (output up) beside the
 * module, and the servo hangs upside down in a bracket at 90 degrees to it that slides
 * in slots in the top plate to tension the steering belt. Their
 * distances from the axis come from the drive and steering belts, and
 * the feature checks they clear the circle the wheels sweep.
 *
 * Sizes marked (measure) in HOUSING_FIXED below are guesses: check them against your
 * parts and edit them there.
 */

const FIT_BOUNDS = { (millimeter) : [0, 0.08, 2] } as LengthBoundSpec;   // hex coupons (PETG, 0.4): 0.05 needed coaxing over 6 mm, 0.10 a little loose
const SEAT_BOUNDS = { (millimeter) : [-0.5, 0.15, 1] } as LengthBoundSpec;   // 0.1 pressed in snugly on a thin coupon ring; stiffer real seats grip harder
const SHIFT_BOUNDS = { (unitless) : [-0.6, 0.25, 0.6] } as RealBoundSpec;
const BEVEL_BACKLASH_BOUNDS = { (millimeter) : [0, 0.1, 1] } as LengthBoundSpec;
const GT2_ADJ_BOUNDS = { (millimeter) : [-0.3, 0.05, 0.5] } as LengthBoundSpec;

// Bearings and belts.
const B608_OD = 22 * millimeter;              // 608: 8 x 22 x 7 mm
const B608_W = 7 * millimeter;
const B608_BORE = 8 * millimeter;
const B608_INNER_RACE = 12 * millimeter;      // clearance hole for the rotating inner race
const B6003_OD = 35 * millimeter;             // 6003: 17 x 35 x 10 mm
const B6003_W = 10 * millimeter;
const B6003_INNER_RING_OD = 21 * millimeter;
const SHOULDER_HEIGHT = 1.0 * millimeter;     // raised ring on the fork top under the lower 6003's inner ring
const TUBE_D = 17 * millimeter;
const GT2_PITCH = 2 * millimeter;
// Shallowest slope (from horizontal) the printer handles without supports: used for the
// slopes under and over the module pulley's teeth.
const OVERHANG = 30 * degree;
// M3 socket head lengths the screw sizes are picked from: two common cheap kits (6 to 25 mm, and 30 to 50 mm).
// Past 50 screwSizeUp gives the exact length, so the build docs show it.
const M3_LENGTHS = [6, 8, 10, 12, 16, 18, 20, 25, 30, 35, 40, 45, 50];
// Keys on the servo bracket's top that slide in grooves in the top plate (clearance a side, as the dovetail
// coupons settled for a sliding fit).
// Split clamp hubs (the drive pulleys): slot half-width, and where the screw head sits (from the slot's middle),
// leaving plastic under the head.
const CLAMP = { "slotHalf" : 0.6 * millimeter, "seat" : 3.6 * millimeter };
// Lugs on a tread printed in the wheel's own plastic (no TPU): grooves straight across it, parallel to the axle,
// so they print as plain vertical slots with the wheel half on its side.
const HARD_TREAD_LUGS = { "count" : 24, "depth" : 1.5 * millimeter, "width" : 2.5 * millimeter };
const BRACKET_KEY = { "width" : 3 * millimeter, "height" : 1.5 * millimeter, "clearance" : 0.2 * millimeter };
// Slopes under the basket's insides (it prints upright, floor down): a bit steeper than OVERHANG, for margin.
const BASKET_SLOPE = 35 * degree;
const LAYER_BOUNDS = { (millimeter) : [0.04, 0.2, 0.6] } as LengthBoundSpec;

const FORK_FIXED = {
    // ---- Wheel
    "wheelDiameter" : 58 * millimeter,  // Wheel diameter
    "treadWidth" : 8 * millimeter,      // Width of each tread
    "treadGap" : 9.2 * millimeter,      // Gap between the treads (the hex shaft passes through)
    "treadThickness" : 4 * millimeter,  // TPU tread thickness
    "rimThickness" : 3 * millimeter,    // Rim thickness
    "hubExtra" : 3 * millimeter,        // Wheel side thickness (beyond the gears)
    "axleTubeRadius" : 7 * millimeter,  // Axle tube radius (between the wheels, under the pinion)
    "journalDiameter" : 8 * millimeter, // Journal diameter (into the 608s)
    "collarRadius" : 5.5 * millimeter,  // Collar radius (presses on the 608 inner ring)
    "insertHole" : 4.2 * millimeter,    // Heat-set insert hole diameter (fork arm tongues): 4.2 from the hole coupon (4.0 too tight)
    "insertDepth" : 7.0 * millimeter,   // Heat-set insert hole depth (M3 x 5.7 inserts, OD 4.6: 1 mm spare for the plastic they push down)
    "layerHeight" : 0.2 * millimeter,   // (replaced by the dialog's layer height when floating-hole layers are ticked)
    // ---- Bevel gears
    "bevelModule" : 1.25 * millimeter,  // Module
    "pinionTeeth" : 12,                 // Pinion teeth (on the hex shaft)
    "gearTeeth" : 24,                   // Gear teeth (on the axle)
    "faceWidth" : 6 * millimeter,       // Face width
    "gearBack" : 2 * millimeter,        // Back thickness behind the teeth
    // ---- Shafts and fits
    "hexAcrossFlats" : 5 * millimeter,  // Hex shaft across flats
    "hexRelief" : 0.8 * millimeter,     // Hex bore corner reliefs: holes this diameter on each corner (0 for none)
    "spacerWall" : 0.85 * millimeter,   // Pinion spacer wall outside the hex corner reliefs (2 lines of your nozzle)
    "spacerClearance" : 0.4 * millimeter, // Pinion spacer clearance to the treads
    "sleeveDiameter" : 8 * millimeter,  // Drive shaft sleeve outside diameter (608 bore)
    // ---- Fork
    "gap" : 1.5 * millimeter,           // Running clearance
    "wall" : 2.5 * millimeter,          // Wall around bearings
    "forkPlate" : 10 * millimeter,      // Top plate thickness
    "tubeDiameter" : 17 * millimeter,   // Swivel tube diameter (6003 bore)
    "tubeTop" : 115.25 * millimeter    // Swivel tube top height (above the floor); set from the housing's top plate
};

const HOUSING_FIXED = {
    // ---- Stack
    "topPlateZ" : 112.25 * millimeter,     // Top plate underside height: sets how high the hanging motor's encoder end is off the floor (10 mm at 112.25)
    "topPlateThickness" : 12 * millimeter, // Top plate thickness
    "lip" : 2 * millimeter,             // Bearing lip thickness
    "postRadius" : 30 * millimeter,     // Lower plate posts: distance from the axis. They stand above the fork, where only the tube
                                        // and the module pulley turn, so they can sit inside the wheels' sweep; 30 keeps the top
                                        // plate's outer sides inside it too
    "outerEdge" : 30 * millimeter,      // Top plate's two outer sides (away from the motor and the servo): distance from the steering axis
    "innerEdge" : 70 * millimeter,      // ... and its two inner sides (past the motor and the servo): 100 mm square with outerEdge
    "cornerPillar" : 14 * millimeter,   // Frame pillars (four, down to the bottom of the lower plate): the most they may be across
    "postAngles" : [35 * degree, 138 * degree, 225 * degree, 315 * degree], // ... and their directions (clear of the belt, motor and servo bracket;
                                        // the two outer sides, away from the motor and servo, only get the diagonal post)
    // ---- Drive (motor beside the module)
    "driveBelt" : 160 * millimeter,     // Drive belt (GT2, same as the steering belt): sets the motor's distance
    "drivePulleyTeeth" : 28,            // Drive pulleys, motor and hex shaft alike (1:1); 28T puts the motor just clear of the wheels
    "motorSlide" : 0.8 * millimeter,    // Motor slides this far each way in the top plate to tension the drive belt
    "outputSocketDepth" : 6 * millimeter, // Depth of the 5 mm hex socket in the gearbox output (measure); the hex stub goes in it
    "motorAngle" : 0 * degree,          // Motor direction from the axis
    "motorDiameter" : 37 * millimeter,  // Motor body diameter (measure)
    "motorBoss" : 22 * millimeter,      // Gearbox turning output disc diameter (measure)
    "motorBoltCircle" : 32 * millimeter, // Gearbox bolt circle (6 x M3)
    "outputRise" : 6 * millimeter,      // Output face height above the mounting face (measure; minus if sunk)
    "motorWeb" : 3 * millimeter,        // Top plate left over the gearbox, which sits up in a pocket from below
    "gearboxAcrossFlats" : 38 * millimeter, // The gearbox is a hexagon (its mounting bolts are on the flats): across its flats, for that pocket
    "gearboxLength" : 26.25 * millimeter, // Gearbox mounting face to the front of the motor can (32.25 measured from the top of the output, less outputRise)
    "capAllowance" : 3 * millimeter,    // Room kept below REV's encoder cap for a future cap / wire guide (not designed yet)
    "floorClearance" : 10 * millimeter, // Least gap under that room
    // ---- Steering (servo beside the module)
    "modulePulleyTeeth" : 36,           // Module pulley teeth (GT2)
    "servoPulleyTeeth" : 36,            // Servo pulley teeth (GT2): 1:1 steering on a 160 mm belt
    "maxServoPulleyTeeth" : 38,         // Servo bracket and posts leave room for servo pulleys up to (teeth): 38 allows 37T:37T on a 164 mm belt
    "beltWidth" : 6 * millimeter,       // Belt width
    "servoAngle" : 90 * degree,         // Servo direction from the axis (motor is at motorAngle; 90 apart keeps the wheel near a corner)
    "servoTowardMotor" : true,          // Servo body runs from its shaft toward the motor's side (false: away from it, onto an outer side)
    "servoDistance" : 44.5 * millimeter, // Servo shaft distance from the axis (sets the belt length: 161 mm here)
    "servoSlide" : 1.5 * millimeter,    // Servo bracket slide each way (belt tension: 158-164 mm), so it stays inside innerEdge
    "servoLength" : 40.7 * millimeter,  // Servo body length
    "servoWidth" : 19.7 * millimeter,   // Servo body width
    "servoShaftOffset" : 10.2 * millimeter, // Servo shaft distance from the body's end
    "servoTabSpacing" : 49.5 * millimeter, // Servo tab hole spacing (along the body)
    "servoTabAcross" : 10 * millimeter, // Servo tab hole spacing (across the body)
    "hornTopAboveTabs" : 19.1 * millimeter, // With the round horn on: top of the horn to the underside of the servo's tabs (measured)
    "hornDiameter" : 20.7 * millimeter, // Round servo horn diameter (measured)
    "hornThickness" : 2.4 * millimeter, // Horn disc thickness (measured)
    "hornBoltCircle" : 14.5 * millimeter, // Horn holes used for screws: bolt circle, centre to centre (measured)
    "hornScrews" : 4,                   // Horn screws (the small self-tappers from the servo kit)
    "hornScrewLength" : 11.5 * millimeter, // Horn screw length under the head (measured)
    "hornScrewHole" : 2.3 * millimeter, // Horn screw clearance hole (thread measured 2.03 mm)
    "hornScrewHeadD" : 5 * millimeter,  // Horn screw head diameter (measured)
    "hornScrewPoke" : 1 * millimeter,   // How far the horn screws come out under the horn, so their taper is past it
    "hornUnderGap" : 6.4 * millimeter,  // Gap between the underside of the horn and the servo's case (measured)
    "sensorHoleSpacing" : 16 * millimeter, // AS5600 board: 4 holes (3.6 mm) on a 16 mm square, board 23 x 23.5 mm (measured)
    "sensorBoard" : 1.6 * millimeter,   // AS5600 board thickness
    "sensorChip" : 1.5 * millimeter,    // AS5600 chip height above the board (SOIC-8)
    "magnetGap" : 1.0 * millimeter,     // Chip face to the top of the magnet's 0.6 mm skin (the AS5600 wants about 0.5 to 3 mm to the magnet;
                                        //   a small magnet wants the near end of that)
    "magnetDia" : 4 * millimeter,       // The AS5600's magnet: diametrically magnetized (the poles on the curved side, not the flat faces)
    "magnetThick" : 2 * millimeter,
    "sensorBoss" : 3 * millimeter,      // Bosses the board is screwed to, so its pins and solder clear the pad
    // ---- Fasteners
    "layerHeight" : 0.2 * millimeter,   // (replaced by the dialog's layer height when floating-hole layers are ticked)
    "clearanceHole" : 3.4 * millimeter, // M3 clearance hole
    "insertHole" : 4.2 * millimeter,   // M3 heat-set insert hole (M3 x 5.7, OD 4.6): 4.2 from the hole coupon (up to 4.1 too tight;
                                       // 4.2 still pushes a little plastic up round the mouth: the coupon now tries 4.0-4.4)
    "insertDepth" : 7.0 * millimeter   // ... and its depth where blind
};

/**
 * The frame joint, shared by the module (dovetail tails on its corner pillars) and the baskets
 * between modules (slots that drop over them). Coordinates are a module's: each tail stands on one
 * of the module's two inner faces (x = innerEdge or y = innerEdge), centred at u along that face.
 */
const FRAME = {
    "robotSize" : 400 * millimeter,     // Robot outline (square): modules in the corners, baskets between them
    "blockJut" : 6 * millimeter,        // Blocks on the module's pillars jut this far into the bay; the tails stand on them
    "tailNeck" : 6 * millimeter,        // Dovetail: width at the block
    "tailFlare" : 9 * millimeter,       // ... width at its tip
    "tailDepth" : 4 * millimeter,       // ... how far it stands out
    "tailLength" : 42 * millimeter,     // ... how tall (the basket drops down over it)
    "tailTopBelowPlate" : 3 * millimeter, // ... its top (at the neck) this far under the top of the top plate; the top slopes down
                                        // 45 degrees to the tip, the basket hangs on that slope and it pulls the basket in
    "outerTailU" : -21 * millimeter,    // Tail centre along the face, outer end (the block runs from the outer edge to -14); the
    "outerBlockEnd" : -14 * millimeter, //   inner end is the same mirrored about the basket strip's middle (block 34 to 50, tail at 41)
    "screwDrop" : 12 * millimeter,      // Frame screws (one into an insert in each tail) this far under the top plate's underside
    "basketBottom" : 15 * millimeter,   // Basket: top flush with the top plate, bottom this far off the floor (about 110 deep:
                                        //   a hub on edge fits under the rim; 5 mm above the motors' encoder ends)
    "basketWall" : 3 * millimeter,
    "basketFloor" : 3 * millimeter,
    "slotBacking" : 3 * millimeter,     // Basket wall left behind each slot (the bolts go through it)
    "tieSlotZs" : [8 * millimeter, 24 * millimeter],
    "innerHoleZs" : [50 * millimeter, 88.1 * millimeter],   // M3 hole rows through the inner walls (heights): 38.1 apart, for the Servo Hub
    "faceKeystoneZ" : 80 * millimeter,  // the face basket's keystone cut-out (its bottom), in the inner wall   // Zip-tie slot pairs in the baskets' inner walls: centres this far below the rim
    "tieSlotWidth" : 3.5 * millimeter,  // ... for ties up to 2.5 mm wide
    "tieSlotHeight" : 1.8 * millimeter, // ... and 1.2 thick
    "basketWidth" : 80 * millimeter,    // Basket tub's width in from the robot's side (hubs and battery stand on edge in it);
                                        // its end walls still reach across the module's face to the inner dovetail
    "accessoryPitch" : 16 * millimeter  // M3 holes along the basket's outer wall for bolting things on
};

/**
 * Where on the robot. Robot coordinates: origin at the middle of the robot on the floor, +Y to the
 * front, +X to the right, Z up. (Fore, aft, port and starboard were considered.)
 */
export enum ModulePosition
{
    annotation { "Name" : "At the origin (on its own)" }
    ORIGIN,
    annotation { "Name" : "Front left (FL)" }
    FL,
    annotation { "Name" : "Front right (FR)" }
    FR,
    annotation { "Name" : "Back left (BL)" }
    BL,
    annotation { "Name" : "Back right (BR)" }
    BR
}

export enum BasketPosition
{
    annotation { "Name" : "At the origin (next to a module at the origin)" }
    ORIGIN,
    annotation { "Name" : "Front" }
    FRONT,
    annotation { "Name" : "Left" }
    LEFT,
    annotation { "Name" : "Back" }
    BACK,
    annotation { "Name" : "Right" }
    RIGHT
}

/**
 * Where a module goes on the robot: turned about Z (a module's outer sides, -X and -Y as built,
 * face out at its corner) and moved so its steering axis is outerEdge in from both sides.
 */
function modulePlacement(pos is ModulePosition) returns Transform
{
    if (pos == ModulePosition.ORIGIN)
        return identityTransform();
    const c = FRAME.robotSize / 2 - HOUSING_FIXED.outerEdge;
    const zLine = line(vector(0, 0, 0) * millimeter, vector(0, 0, 1));
    const turn = pos == ModulePosition.BL ? 0 * degree : (pos == ModulePosition.BR ? 90 * degree :
            (pos == ModulePosition.FR ? 180 * degree : -90 * degree));
    const sx = (pos == ModulePosition.BL || pos == ModulePosition.FL) ? -1 : 1;
    const sy = (pos == ModulePosition.BL || pos == ModulePosition.BR) ? -1 : 1;
    return transform(vector(sx * c, sy * c, 0 * millimeter)) * rotationAround(zLine, turn);
}

/** The Front/Left/Back/Right checkboxes (for baskets and sleds). */
predicate basketCheckboxes(params is map)
{
    annotation { "Name" : "Front", "Default" : false }
    params.atFront is boolean;
    annotation { "Name" : "Left", "Default" : false }
    params.atLeft is boolean;
    annotation { "Name" : "Back", "Default" : false }
    params.atBack is boolean;
    annotation { "Name" : "Right", "Default" : false }
    params.atRight is boolean;
}

/** The placements the Front/Left/Back/Right checkboxes ask for. */
function basketPlacements(params is map) returns array
{
    var places = [];
    for (var pp in [[params.atFront, BasketPosition.FRONT], [params.atLeft, BasketPosition.LEFT], [params.atBack, BasketPosition.BACK],
            [params.atRight, BasketPosition.RIGHT]])
    {
        if (pp[0])
            places = append(places, basketPlacement(pp[1]));
    }
    return places;
}

/**
 * Moves everything a feature built to the first placement and copies it to the others (nothing
 * if there are none: it stays at the origin).
 */
function placeCopies(context is Context, id is Id, places is array)
{
    if (size(places) == 0)
        return;
    opTransform(context, id + "place", { "bodies" : qCreatedBy(id, EntityType.BODY), "transform" : places[0] });
    if (size(places) > 1)
    {
        var transforms = [];
        var names = [];
        for (var i = 1; i < size(places); i += 1)
        {
            transforms = append(transforms, places[i] * inverse(places[0]));
            names = append(names, "copy" ~ toString(i));
        }
        // Copy the parts only: copied mate connectors come out loose, not owned by their parts.
        opPattern(context, id + "copies", { "entities" : qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID),
                "transforms" : transforms, "instanceNames" : names });
    }
}

/**
 * Mate connectors from specs ({origin, x, z, inside, name}, as built at the origin), one set per
 * placement, each owned by the part (of this feature) that holds its "inside" point there.
 */
function keyMates(context is Context, id is Id, specs is array, places is array)
{
    const solids = qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID);
    for (var p = 0; p < size(places); p += 1)
    {
        const T = places[p];
        for (var i = 0; i < size(specs); i += 1)
        {
            const sp = specs[i];
            const owner = qContainsPoint(solids, T * sp.inside);
            if (size(evaluateQuery(context, owner)) == 0)
                continue;
            opMateConnector(context, id + ("key" ~ toString(p) ~ "_" ~ toString(i)), { "coordSystem" : coordSystem(T * sp.origin, T.linear * sp.x, T.linear * sp.z), "owner" : owner });
        }
    }
}

/** A basket (or sled) is built off its A module's +X face, so it goes where that module goes. */
function basketPlacement(pos is BasketPosition) returns Transform
{
    if (pos == BasketPosition.ORIGIN)
        return identityTransform();
    return modulePlacement(pos == BasketPosition.BACK ? ModulePosition.BL : (pos == BasketPosition.RIGHT ? ModulePosition.BR :
            (pos == BasketPosition.FRONT ? ModulePosition.FR : ModulePosition.FL)));
}

/**
 * The face: the front basket's outer wall with two eyes and the webcam, everything flush with the
 * wall so nothing sticks out of the frame. Each eye is a white disc in a hole through the wall, an
 * SG90 behind it turning it; an iris and pupil set off-centre on the disc swing round as it turns, so
 * the robot "looks" that way. Sizes marked (measure) are guesses.
 */
const FACE = {
    "recess" : 5 * millimeter,          // The face wall sits this far in from the robot's side (between the basket's ends), so the
                                        //   eyebrows can move on its surface and still be inside the frame
    "eyeGap" : 10 * millimeter,         // Wall left between the two eyes' holes (both cradles' inner ribs land on it)
    "eyeDrop" : 45 * millimeter,        // Eye centres below the rim
    "disc" : 74 * millimeter,           // Eye disc diameter (the hole is 1 mm bigger all round); as big as the face's width allows
    "gap" : 1 * millimeter,
    "discThick" : 3 * millimeter,       // = the wall, so the disc's face is flush with it
    "bossDia" : 10 * millimeter,        // Boss on the disc's back that the servo spline presses into
    "bossLen" : 5 * millimeter,
    "splineHole" : 4.3 * millimeter,    // SG90 spline, pressed in (the plastic grips it); M2 screw from the front
    "splineEngage" : 3.5 * millimeter,
    "irisDia" : 30 * millimeter,        // Iris (blue) and pupil (black), inlaid 0.6 mm (two layers) into the disc's face
    "pupilDia" : 15 * millimeter,
    "irisOffset" : 19 * millimeter,     // How far off the disc's centre: the pupil swings round this circle (the iris's edge
                                        //   stays 4 mm clear of the centre, where the M2 screw's head sits)
    "inlay" : 0.6 * millimeter,
    "sg90Width" : 12.2 * millimeter,    // SG90 body
    "sg90Length" : 22.8 * millimeter,
    "sg90Height" : 22.7 * millimeter,
    "sg90TabSpan" : 32.2 * millimeter,  // across its mounting tabs
    "sg90TabHoles" : 27.8 * millimeter, // tab holes, centre to centre (measure)
    "sg90TabThick" : 2.5 * millimeter,
    "sg90SplineToTab" : 10.6 * millimeter, // top of the spline to the tabs' top face (measure)
    "sg90SplineFromEnd" : 5.9 * millimeter, // spline centre from the nearer end of the body (measure)
    "camW" : 95 * millimeter,           // Webcam body without its clip (Logitech C920 assumed: 94 wide, about 29 x 29: measure)
    "camH" : 30 * millimeter,
    "camD" : 30 * millimeter,
    "camZ" : 38 * millimeter,           // its lens centre's height off the floor (lens assumed in the middle: measure)
    "camLens" : 12 * millimeter,        // the lens's glass (not its bezel) diameter (C920: measure)
    "camFov" : 78 * degree,             // the window is sized for this field of view; it's round, so the diagonal (C920: 78)
    // Eyebrows: each pivots at its outer end on an M3 through the wall; their inner ends ride on M3s through
    // slots in the wall into a bar behind it, which a third SG90 lifts and lowers (angry / neutral / surprised).
    "browDrop" : 10.5 * millimeter,     // the brows' inner screws, at rest, below the rim (the brows lie level)
    "browPivotOut" : 31 * millimeter,   // pivot outboard of the eye's centre
    "browInner" : 11.5 * millimeter,    // inner screw from the face's middle
    "browHeight" : 9 * millimeter,
    "browThick" : 3 * millimeter,       // + a 0.5 mm standoff ring round each screw: 1.5 mm inside the robot's side
    "browTravel" : 6 * millimeter,      // inner ends up or down from rest (the servo turns about 27 degrees each way)
    "browCrank" : 12 * millimeter,      // the bar's pin from the brow servo's spline, across
    "browScrewAbovePin" : 10 * millimeter, // the bar's brow screws above its pin (clear of the crank)
    "browBarThick" : 4.5 * millimeter
};

// Geared eyes (the Maurice's face): one MG90 in the middle turns a central gear twice the eye gears' size, so a
// 180 degree servo turns both eyes a full turn, the same way. Each eye disc has a shaft back through its old
// cradle plate (front bearing) to a carrier plate behind the gears (rear bearing), which also holds the MG90 and
// hangs from the face part's inner wall on ribs. The gears sit behind the eyebrow servo; the module comes out of
// the eye spacing.
const FACE_GEARS = { "eyeTeeth" : 20, "centralTeeth" : 40, "width" : 5 * millimeter, "gearN0" : 42 * millimeter,   // teeth' front face, in from the face
                     "backlash" : 0.15 * millimeter, "shaftDia" : 8 * millimeter, "hexAF" : 6 * millimeter, "hexFit" : 0.2 * millimeter,
                     "rearDia" : 5.5 * millimeter, "hubDia" : 11 * millimeter, "carrierBelow" : 14 * millimeter, "carrierAbove" : 26 * millimeter,
                     "ribXs" : [12 * millimeter, 26 * millimeter, 50 * millimeter] };   // ribs either side of the middle (clear of the keystone)

annotation { "Feature Type Name" : "Swervo module",
             "Feature Type Description" : "A whole Swervo swerve module: fork, wheel, bevel gears, plates, motor and servo mounts, pulleys and drive belt" }
export const swervoModule = defineFeature(function(context is Context, id is Id, params is map)
    precondition
    {
        annotation { "Group Name" : "Printer fits", "Collapsed By Default" : false }
        {
            annotation { "Name" : "Hex bore clearance (added to across flats)" }
            isLength(params.hexClearance, FIT_BOUNDS);
            annotation { "Name" : "Bearing seat oversize (diameter)" }
            isLength(params.seatOversize, SEAT_BOUNDS);
            annotation { "Name" : "Bevel backlash (tooth thinning)" }
            isLength(params.bevelBacklash, BEVEL_BACKLASH_BOUNDS);
            annotation { "Name" : "Pinion profile shift (gear gets the opposite; avoids undercut on a small pinion)" }
            isReal(params.profileShift, SHIFT_BOUNDS);
            annotation { "Name" : "GT2 groove oversize" }
            isLength(params.gt2Adjust, GT2_ADJ_BOUNDS);
            // Where a hole goes up through the ceiling of a bigger pocket (as printed), the parts get
            // "floating hole" layers: a slot as wide as the hole across the pocket, then a square, each
            // one layer thick. (Bambu Studio's "Bridge counterbore holes" tries the same, less reliably;
            // untick this to leave it to the slicer.)
            annotation { "Name" : "Model floating-hole bridge layers", "Default" : true }
            params.floatingHoleCuts is boolean;
            if (params.floatingHoleCuts)
            {
                annotation { "Name" : "Layer height" }
                isLength(params.layerHeight, LAYER_BOUNDS);
            }
        }
        annotation { "Name" : "Include COTS parts (bearings, screws, inserts, hex shaft; not in the print layout)", "Default" : true }
        params.includeCots is boolean;
        annotation { "Name" : "Custom wiring: connector block (2 x 2 Powerpoles + RJ45 keystone; see WIRING.md). Unticked: zip-tie slots round the open corner, for REV's own cables", "Default" : true }
        params.customWiring is boolean;
        annotation { "Name" : "TPU treads (separate parts). Unticked: treads in the hubs' plastic, with lugs for grip, one part per wheel half", "Default" : true }
        params.tpuTread is boolean;
        annotation { "Name" : "Axle cap with a short (3 to 5 mm) insert on a shoulder, if a full-length one pulls through", "Default" : false }
        params.shortAxleInsert is boolean;
        annotation { "Name" : "Lay out for printing (use a separate instance, not the one your assembly uses)", "Default" : false }
        params.printLayout is boolean;
        if (!params.printLayout)
        {
            annotation { "Group Name" : "Where on the robot (none ticked: at the origin)", "Collapsed By Default" : false }
            {
                annotation { "Name" : "Front left (FL)", "Default" : false }
                params.atFL is boolean;
                annotation { "Name" : "Front right (FR)", "Default" : false }
                params.atFR is boolean;
                annotation { "Name" : "Back left (BL)", "Default" : false }
                params.atBL is boolean;
                annotation { "Name" : "Back right (BR)", "Default" : false }
                params.atBR is boolean;
            }
        }
    }
    {
        // The swivel tube goes up through the upper 6003, which sits under the drive shaft's 608 in the top plate.
        const forkOut = swervoFork(context, id + "fork", mergeMaps(mergeMaps(FORK_FIXED, params),
                { "showShafts" : params.includeCots && !params.printLayout, "includeCots" : params.includeCots && !params.printLayout,
                  "tubeTop" : HOUSING_FIXED.topPlateZ + HOUSING_FIXED.topPlateThickness - B608_W - HOUSING_FIXED.lip }));
        const housingDefinition = mergeMaps(mergeMaps(HOUSING_FIXED, params), {
                "hexAcrossFlats" : FORK_FIXED.hexAcrossFlats,
                "hexRelief" : FORK_FIXED.hexRelief,
                "lowerBearingZ" : forkOut.lowerZ,
                "includeCots" : params.includeCots && !params.printLayout,
                "sweepRadius" : forkOut.sweep
        });
        const housingOut = swervoHousing(context, id + "housing", housingDefinition, forkOut);
        if (params.printLayout)
        {
            // Mate connectors mean nothing in the print layout: drop them, then lay the parts out.
            opDeleteBodies(context, id + "dropMates", { "entities" : qUnion([qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.MATE_CONNECTOR),
                    qCreatedBy(id + "housing" + "capSpace", EntityType.BODY)]) });
            layOutForPrinting(context, id + "layout", concatenateArrays([forkOut.print, housingOut.print]));
        }
        // Build numbers (screw lengths, belt, hex shaft, print pauses...) go into the Part Studio's
        // variable table as #swervo_..., to look up when you need them, rather than a popup.
        for (var entry in mergeMaps(forkOut.vars, housingOut.vars))
            setVariable(context, "swervo_" ~ entry.key, entry.value);
        if (housingOut.warning != "")
            reportFeatureWarning(context, id, housingOut.warning);
        if (!params.printLayout)
        {
            // Mate connectors: only the motor's and the servo's (to mate REV's models to), made after the
            // copies so each copy's belong to its own parts (no others are made: addMate does nothing now).
            var places = [];
            for (var pp in [[params.atFL, ModulePosition.FL], [params.atFR, ModulePosition.FR], [params.atBL, ModulePosition.BL], [params.atBR, ModulePosition.BR]])
            {
                if (pp[0])
                    places = append(places, modulePlacement(pp[1]));
            }
            placeCopies(context, id, places);
            keyMates(context, id, housingOut.keyMates, size(places) == 0 ? [identityTransform()] : places);
        }
    });

// =====================================================================================
// Test coupons: small prints for setting the "Printer fits" in the Swervo module dialog
// (and the hole constants), laid out in rows on one plate. Each coupon is engraved
// with its value; fits are in hundredths of a mm (15 = 0.15 mm), so no decimal point
// gets lost. Print them in the filament and nozzle the module will use.
// =====================================================================================

const COUPON_START_BOUNDS = { (millimeter) : [-0.5, 0, 1] } as LengthBoundSpec;
const COUPON_STEP_BOUNDS = { (millimeter) : [0.01, 0.05, 0.5] } as LengthBoundSpec;
const SEAT_STEP_BOUNDS = { (millimeter) : [0.01, 0.1, 0.5] } as LengthBoundSpec;
const COUPON_COUNT_BOUNDS = { (unitless) : [1, 5, 10] } as IntegerBoundSpec;
const SEAT_COUNT_BOUNDS = { (unitless) : [1, 4, 10] } as IntegerBoundSpec;
const ENGRAVE_DEPTH = 0.4 * millimeter;

annotation { "Feature Type Name" : "Swervo test coupons",
             "Feature Type Description" : "Small prints at stepped sizes for setting the Swervo module's printer fits and hole sizes" }
export const swervoCoupons = defineFeature(function(context is Context, id is Id, params is map)
    precondition
    {
        annotation { "Group Name" : "Hex bores (Hex bore clearance)", "Collapsed By Default" : false }
        {
            annotation { "Name" : "Hex bore coupons", "Default" : true }
            params.hexCoupons is boolean;
            if (params.hexCoupons)
            {
                annotation { "Name" : "First clearance" }
                isLength(params.hexStart, COUPON_START_BOUNDS);
                annotation { "Name" : "Clearance step" }
                isLength(params.hexStep, COUPON_STEP_BOUNDS);
                annotation { "Name" : "Number of coupons" }
                isInteger(params.hexCount, COUPON_COUNT_BOUNDS);
            }
        }
        annotation { "Group Name" : "Bearing seats (Bearing seat oversize)", "Collapsed By Default" : false }
        {
            annotation { "Name" : "608 and 6003 seat coupons", "Default" : true }
            params.seatCoupons is boolean;
            if (params.seatCoupons)
            {
                annotation { "Name" : "First oversize" }
                isLength(params.seatStart, COUPON_START_BOUNDS);
                annotation { "Name" : "Oversize step" }
                isLength(params.seatStep, SEAT_STEP_BOUNDS);
                annotation { "Name" : "Number of each" }
                isInteger(params.seatCount, SEAT_COUNT_BOUNDS);
            }
        }
        annotation { "Group Name" : "GT2 pulleys (GT2 groove oversize)", "Collapsed By Default" : false }
        {
            annotation { "Name" : "36T pulley coupons", "Default" : true }
            params.gt2Coupons is boolean;
            if (params.gt2Coupons)
            {
                annotation { "Name" : "First oversize" }
                isLength(params.gt2Start, COUPON_START_BOUNDS);
                annotation { "Name" : "Oversize step" }
                isLength(params.gt2Step, COUPON_STEP_BOUNDS);
                annotation { "Name" : "Number of coupons" }
                isInteger(params.gt2Count, SEAT_COUNT_BOUNDS);
            }
        }
        annotation { "Group Name" : "Other", "Collapsed By Default" : false }
        {
            annotation { "Name" : "Heat-set insert and M3 clearance hole bars", "Default" : true }
            params.holeCoupons is boolean;
            annotation { "Name" : "Overhang slopes (30, 35, 40, 45 degrees)", "Default" : true }
            params.overhangCoupons is boolean;
            annotation { "Name" : "Floating-hole bridge over a 608 seat", "Default" : true }
            params.bridgeCoupon is boolean;
            if (params.bridgeCoupon)
            {
                annotation { "Name" : "Layer height" }
                isLength(params.layerHeight, LAYER_BOUNDS);
            }
            annotation { "Name" : "Frame dovetail: a tail (with its insert hole) and slots at 0.1, 0.2, 0.3", "Default" : true }
            params.dovetailCoupons is boolean;
            annotation { "Name" : "Connector block: RJ45 keystone cut-outs (0.2 under, as set, 0.2 over) and the 2 x 2 Powerpole pocket", "Default" : true }
            params.connectorCoupons is boolean;
        }
    }
    {
        const mm = millimeter;
        var items = [];
        if (params.hexCoupons)
        {
            for (var i = 0; i < params.hexCount; i += 1)
                items = append(items, hexCoupon(context, id + ("hex" ~ toString(i)), params.hexStart + i * params.hexStep));
        }
        if (params.seatCoupons)
        {
            for (var b in [{ "name" : "608", "od" : B608_OD, "w" : B608_W, "lipR" : B608_INNER_RACE / 2 },
                           { "name" : "6003", "od" : B6003_OD, "w" : B6003_W, "lipR" : B6003_INNER_RING_OD / 2 + 0.5 * mm }])
            {
                for (var i = 0; i < params.seatCount; i += 1)
                    items = append(items, seatCoupon(context, id + ("seat" ~ b.name ~ "_" ~ toString(i)), b,
                            params.seatStart + i * params.seatStep));
            }
        }
        if (params.gt2Coupons)
        {
            for (var i = 0; i < params.gt2Count; i += 1)
                items = append(items, gt2Coupon(context, id + ("gt2" ~ toString(i)), params.gt2Start + i * params.gt2Step));
        }
        if (params.holeCoupons)
        {
            items = append(items, holeBar(context, id + "insertBar", HOUSING_FIXED.insertHole, FORK_FIXED.insertDepth, 8 * mm, "Insert holes"));
            items = append(items, holeBar(context, id + "clearanceBar", HOUSING_FIXED.clearanceHole, 0 * mm, 4 * mm, "M3 clearance holes"));
        }
        if (params.overhangCoupons)
        {
            for (var a in [30, 35, 40, 45])
                items = append(items, overhangCoupon(context, id + ("overhang" ~ toString(a)), a * degree));
        }
        if (params.bridgeCoupon)
            items = append(items, bridgeCoupon(context, id + "bridge", params.layerHeight));
        if (params.dovetailCoupons)
        {
            items = append(items, dovetailTailCoupon(context, id + "dtTail"));
            for (var i = 0; i < 3; i += 1)
                items = append(items, dovetailSlotCoupon(context, id + ("dtSlot" ~ toString(i)), (i + 1) * 0.1 * millimeter));
        }
        if (params.connectorCoupons)
        {
            // Both are holes through an upright wall, as in the module's connector block (which prints with the
            // top plate, upside down): the same bridge over the top of each hole.
            for (var i = 0; i < 3; i += 1)
            {
                const d = (i - 1) * 0.2 * mm;
                const kw = MODULE_PORT.keystoneW + d;
                items = append(items, wallHoleCoupon(context, id + ("keystone" ~ toString(i)), kw, MODULE_PORT.keystoneH + d, MODULE_PORT.wall,
                        toString(roundToPrecision(kw / mm, 1)), "Keystone cut-out " ~ toString(roundToPrecision(kw / mm, 1)) ~ " x " ~
                        toString(roundToPrecision((MODULE_PORT.keystoneH + d) / mm, 1))));
            }
            const pp = POWERPOLE_PAIR.long + 2 * MODULE_PORT.ppFit;
            items = append(items, wallHoleCoupon(context, id + "powerpole", pp, pp, 8 * mm, "PP " ~ hundredths(MODULE_PORT.ppFit),
                    "Powerpole 2 x 2 pocket, fit " ~ hundredths(MODULE_PORT.ppFit)));
        }
        if (size(items) == 0)
            throw regenError("Tick at least one kind of coupon.");
        layOutForPrinting(context, id + "layout", items);
    });

/** Hundredths of a mm as a label: 0.15 mm -> "15". */
function hundredths(x is ValueWithUnits) returns string
{
    return toString(roundToPrecision(x / millimeter * 100, 0));
}

/** A print-layout item: the part as built (already upright for printing). */
function couponItem(part is Query) returns map
{
    return { "part" : part, "rotation" : identityTransform() };
}

/** Hex bore coupon: a 20 mm disc, 6 mm thick, with the module's hex bore (corner reliefs and all) at this clearance. */
function hexCoupon(context is Context, id is Id, clearance is ValueWithUnits) returns map
{
    const mm = millimeter;
    const R = 10 * mm;
    const t = 6 * mm;
    const af = FORK_FIXED.hexAcrossFlats + clearance;
    const relief = FORK_FIXED.hexRelief;
    fCylinder(context, id + "disc", { "bottomCenter" : vector(0, 0, 0) * mm, "topCenter" : vector(0 * mm, 0 * mm, t), "radius" : R });
    const disc = qCreatedBy(id + "disc", EntityType.BODY);
    var tools = [housingHex(context, id + "bore", -1 * mm, t + 1 * mm, af, relief)];
    // label above the bore's top flat (the reliefs stick out past the corners, which sit on the flats' ends)
    const yIn = af / 2 + relief / 2 + 0.6 * mm;
    const yOut = R - 2 * mm;
    const label = couponLabel(context, id + "label", hundredths(clearance), vector(0 * mm, (yIn + yOut) / 2), 4.5 * mm, (yOut - yIn) / 2, t);
    tools = append(tools, label);
    opBoolean(context, id + "cut", { "tools" : qUnion(tools), "targets" : disc, "operationType" : BooleanOperationType.SUBTRACTION });
    setProperty(context, { "entities" : disc, "propertyType" : PropertyType.NAME, "value" : "Hex test " ~ hundredths(clearance) });
    return couponItem(disc);
}

/**
 * Bearing seat coupon: a ring with the seat the module uses (bearing pressed in from the top against
 * a lip) at this oversize, and a tab with the label.
 */
function seatCoupon(context is Context, id is Id, bearing is map, oversize is ValueWithUnits) returns map
{
    const mm = millimeter;
    const seatR = (bearing.od + oversize) / 2;
    const wall = FORK_FIXED.wall;
    const lip = HOUSING_FIXED.lip;
    const outerR = seatR + wall;
    const top = lip + bearing.w;
    const steerPlane = plane(vector(0, 0, 0) * mm, vector(0, -1, 0), vector(1, 0, 0));
    const ring = housingRevolve(context, id + "ring", steerPlane, [
            vector(bearing.lipR, 0 * mm), vector(outerR, 0 * mm), vector(outerR, top),
            vector(seatR, top), vector(seatR, lip), vector(bearing.lipR, lip)
    ], line(vector(0, 0, 0) * mm, vector(0, 0, 1)), "ring");
    const tabT = 2.4 * mm;
    fCuboid(context, id + "tab", { "corner1" : vector(outerR - 1 * mm, -5 * mm, 0 * mm), "corner2" : vector(outerR + 11 * mm, 5 * mm, tabT) });
    const part = qUnion([ring, qCreatedBy(id + "tab", EntityType.BODY)]);
    opBoolean(context, id + "join", { "tools" : part, "operationType" : BooleanOperationType.UNION });
    const label = couponLabel(context, id + "label", hundredths(oversize), vector(outerR + 5 * mm, 0 * mm), 4.5 * mm, 3.5 * mm, tabT);
    opBoolean(context, id + "engrave", { "tools" : label, "targets" : part, "operationType" : BooleanOperationType.SUBTRACTION });
    setProperty(context, { "entities" : part, "propertyType" : PropertyType.NAME, "value" : bearing.name ~ " seat test " ~ hundredths(oversize) });
    return couponItem(part);
}

/** GT2 coupon: a 36T pulley (the module pulley's teeth) on a flat flange, 7 mm of teeth, at this groove oversize. */
function gt2Coupon(context is Context, id is Id, adjust is ValueWithUnits) returns map
{
    const mm = millimeter;
    const teeth = HOUSING_FIXED.modulePulleyTeeth;
    const od = teeth * GT2_PITCH / PI - 0.508 * mm;
    const flR = od / 2 + 1.8 * mm;
    const boreR = 4 * mm;
    const flange = 1.5 * mm;
    const top = flange + 7 * mm;
    const steerPlane = plane(vector(0, 0, 0) * mm, vector(0, -1, 0), vector(1, 0, 0));
    const pulley = housingRevolve(context, id + "pulley", steerPlane, [
            vector(boreR, 0 * mm), vector(flR, 0 * mm), vector(flR, flange), vector(od / 2, flange),
            vector(od / 2, top), vector(boreR, top)
    ], line(vector(0, 0, 0) * mm, vector(0, 0, 1)), "pulley");
    var tools = gt2Grooves(context, id + "grooves", vector(0, 0) * mm, teeth, od, flange, top + 1 * mm, adjust);
    tools = append(tools, couponLabel(context, id + "label", hundredths(adjust), vector(0 * mm, 7 * mm), 4 * mm, 2.2 * mm, top));
    opBoolean(context, id + "cut", { "tools" : qUnion(tools), "targets" : pulley, "operationType" : BooleanOperationType.SUBTRACTION });
    setProperty(context, { "entities" : pulley, "propertyType" : PropertyType.NAME, "value" : "GT2 test " ~ hundredths(adjust) });
    return couponItem(pulley);
}

/**
 * A bar with five holes 0.1 mm apart, centred on `nominal`, each labelled with its diameter.
 * depth 0 means through holes (for M3 clearance), otherwise blind holes from the top (for inserts).
 */
function holeBar(context is Context, id is Id, nominal is ValueWithUnits, depth is ValueWithUnits, height is ValueWithUnits, name is string) returns map
{
    const mm = millimeter;
    const n = 5;
    const pitch = 10 * mm;
    fCuboid(context, id + "bar", { "corner1" : vector(0 * mm, 0 * mm, 0 * mm), "corner2" : vector(n * pitch, 16 * mm, height) });
    const bar = qCreatedBy(id + "bar", EntityType.BODY);
    var tools = [];
    for (var i = 0; i < n; i += 1)
    {
        const d = nominal + (i - 2) * 0.1 * mm;
        const x = (i + 0.5) * pitch;
        fCylinder(context, id + ("hole" ~ toString(i)), {
                "bottomCenter" : vector(x, 5 * mm, depth > 0 * mm ? height - depth : -1 * mm),
                "topCenter" : vector(x, 5 * mm, height + 1 * mm), "radius" : d / 2
        });
        tools = append(tools, qCreatedBy(id + ("hole" ~ toString(i)), EntityType.BODY));
        tools = append(tools, couponLabel(context, id + ("label" ~ toString(i)), toString(roundToPrecision(d / mm, 2)),
                vector(x, 12 * mm), 4.3 * mm, 2.5 * mm, height));
    }
    opBoolean(context, id + "cut", { "tools" : qUnion(tools), "targets" : bar, "operationType" : BooleanOperationType.SUBTRACTION });
    setProperty(context, { "entities" : bar, "propertyType" : PropertyType.NAME, "value" : name ~ " test" });
    return couponItem(bar);
}

/**
 * Overhang coupon: a post flaring out at `angle` from horizontal to a 24 mm cap, like the pulley
 * undersides. The post is 14 mm across so it stays stuck to the bed under the cap.
 */
function overhangCoupon(context is Context, id is Id, angle is ValueWithUnits) returns map
{
    const mm = millimeter;
    const r0 = 7 * mm;
    const r1 = 12 * mm;
    const z0 = 2 * mm;
    const z1 = z0 + (r1 - r0) * tan(angle);
    const top = z1 + 2 * mm;
    const steerPlane = plane(vector(0, 0, 0) * mm, vector(0, -1, 0), vector(1, 0, 0));
    const body = housingRevolve(context, id + "body", steerPlane, [
            vector(0 * mm, 0 * mm), vector(r0, 0 * mm), vector(r0, z0), vector(r1, z1), vector(r1, top), vector(0 * mm, top)
    ], line(vector(0, 0, 0) * mm, vector(0, 0, 1)), "overhang");
    const label = couponLabel(context, id + "label", toString(roundToPrecision(angle / degree, 0)), vector(0, 0) * mm, 6 * mm, 4 * mm, top);
    opBoolean(context, id + "engrave", { "tools" : label, "targets" : body, "operationType" : BooleanOperationType.SUBTRACTION });
    setProperty(context, { "entities" : body, "propertyType" : PropertyType.NAME,
            "value" : "Overhang test " ~ toString(roundToPrecision(angle / degree, 0)) ~ " deg" });
    return couponItem(body);
}

/**
 * Floating-hole coupon: a 608 seat opening onto the bed with an 8 mm hole above it and the same four
 * bridge layers as the fork top's seat, to check the bridging before printing the fork.
 */
/**
 * Frame dovetail tail, as on the module: a 20 mm tall block with the tail on one face (top 3 mm
 * under the block's top, sloping 45 degrees to the tip) and an insert hole in the tail at mid
 * height, to try pressing an insert into the tail's neck.
 */
function dovetailTailCoupon(context is Context, id is Id) returns map
{
    const mm = millimeter;
    fCuboid(context, id + "block", { "corner1" : vector(-12 * mm, -10 * mm, 0 * mm), "corner2" : vector(0 * mm, 10 * mm, 20 * mm) });
    const tail = dovetailSolid(context, id + "tail", vector(0, 0, 0) * mm, vector(1, 0, 0), 0 * mm, 0.5 * mm, 17 * mm);
    const part = qUnion([qCreatedBy(id + "block", EntityType.BODY), tail]);
    opBoolean(context, id + "join", { "tools" : part, "operationType" : BooleanOperationType.UNION });
    fCylinder(context, id + "insert", { "bottomCenter" : vector(FRAME.tailDepth + 1 * mm, 0 * mm, 9 * mm),
            "topCenter" : vector(FRAME.tailDepth - HOUSING_FIXED.insertDepth, 0 * mm, 9 * mm), "radius" : HOUSING_FIXED.insertHole / 2 });
    opBoolean(context, id + "hole", { "tools" : qCreatedBy(id + "insert", EntityType.BODY), "targets" : part,
            "operationType" : BooleanOperationType.SUBTRACTION });
    setProperty(context, { "entities" : part, "propertyType" : PropertyType.NAME, "value" : "Dovetail test tail" });
    return couponItem(part);
}

/**
 * Frame dovetail slot at this clearance (each side), as in a basket's end wall: open at the bottom,
 * the tail slides up into it until the slopes meet. A clearance hole lines up with the tail's insert.
 * Engraved with the clearance in hundredths.
 */
function dovetailSlotCoupon(context is Context, id is Id, clearance is ValueWithUnits) returns map
{
    const mm = millimeter;
    fCuboid(context, id + "block", { "corner1" : vector(0 * mm, -10 * mm, 0 * mm), "corner2" : vector(20 * mm, 10 * mm, 20 * mm) });
    const part = qCreatedBy(id + "block", EntityType.BODY);
    var tools = [dovetailSolid(context, id + "slot", vector(0 * mm, 0 * mm, -1 * mm), vector(1, 0, 0), clearance, 2 * mm, 17 * mm + clearance)];
    fCylinder(context, id + "screw", { "bottomCenter" : vector(-1 * mm, 0 * mm, 9 * mm), "topCenter" : vector(21 * mm, 0 * mm, 9 * mm),
            "radius" : HOUSING_FIXED.clearanceHole / 2 });
    tools = append(tools, qCreatedBy(id + "screw", EntityType.BODY));
    tools = append(tools, couponLabel(context, id + "label", hundredths(clearance), vector(14 * mm, 0 * mm), 5 * mm, 6 * mm, 20 * mm));
    opBoolean(context, id + "cut", { "tools" : qUnion(tools), "targets" : part, "operationType" : BooleanOperationType.SUBTRACTION });
    setProperty(context, { "entities" : part, "propertyType" : PropertyType.NAME, "value" : "Dovetail test slot " ~ hundredths(clearance) });
    return couponItem(part);
}

/**
 * A hole through an upright wall (thickness wallT) standing on a base, with a rib at each end: for the
 * connector block's keystone cut-out and Powerpole pocket. The label is engraved in the base.
 */
function wallHoleCoupon(context is Context, id is Id, holeW is ValueWithUnits, holeH is ValueWithUnits, wallT is ValueWithUnits,
    label is string, name is string) returns map
{
    const mm = millimeter;
    const w = holeW + 2 * 5 * mm;                            // 5 mm of wall each side of the hole
    const baseT = 3 * mm;
    const z0 = baseT + 3 * mm;                               // the hole's bottom
    const top = z0 + holeH + 4 * mm;
    var bits = [];
    for (var b in [["base", vector(0 * mm, 0 * mm, 0 * mm), vector(w, 14 * mm + wallT, baseT)],
                   ["wall", vector(0 * mm, 0 * mm, 0 * mm), vector(w, wallT, top)],
                   ["ribA", vector(0 * mm, 0 * mm, 0 * mm), vector(2 * mm, wallT + 8 * mm, top)],
                   ["ribB", vector(w - 2 * mm, 0 * mm, 0 * mm), vector(w, wallT + 8 * mm, top)]])
    {
        fCuboid(context, id + b[0], { "corner1" : b[1], "corner2" : b[2] });
        bits = append(bits, qCreatedBy(id + b[0], EntityType.BODY));
    }
    opBoolean(context, id + "join", { "tools" : qUnion(bits), "operationType" : BooleanOperationType.UNION });
    const part = bits[0];
    fCuboid(context, id + "hole", { "corner1" : vector(w / 2 - holeW / 2, -1 * mm, z0), "corner2" : vector(w / 2 + holeW / 2, wallT + 1 * mm, z0 + holeH) });
    const tools = [qCreatedBy(id + "hole", EntityType.BODY),
                   couponLabel(context, id + "label", label, vector(w / 2, wallT + 8 * mm), w / 2 - 4 * mm, 3.5 * mm, baseT)];
    opBoolean(context, id + "cut", { "tools" : qUnion(tools), "targets" : part, "operationType" : BooleanOperationType.SUBTRACTION });
    setProperty(context, { "entities" : part, "propertyType" : PropertyType.NAME, "value" : name });
    return couponItem(part);
}

function bridgeCoupon(context is Context, id is Id, layerHeight is ValueWithUnits) returns map
{
    const mm = millimeter;
    const seatR = (B608_OD + 0.1 * mm) / 2;
    const raceR = B608_INNER_RACE / 2;
    const boreR = 4 * mm;
    const seatTop = B608_W;
    const top = seatTop + 4 * layerHeight + 3 * mm;
    fCuboid(context, id + "block", { "corner1" : vector(-15 * mm, -15 * mm, 0 * mm), "corner2" : vector(15 * mm, 15 * mm, top) });
    const block = qCreatedBy(id + "block", EntityType.BODY);
    fCylinder(context, id + "seat", { "bottomCenter" : vector(0 * mm, 0 * mm, -1 * mm), "topCenter" : vector(0 * mm, 0 * mm, seatTop), "radius" : seatR });
    fCylinder(context, id + "bore", { "bottomCenter" : vector(0 * mm, 0 * mm, seatTop), "topCenter" : vector(0 * mm, 0 * mm, top + 1 * mm), "radius" : boreR });
    const c = vector(0 * mm, 0 * mm, seatTop);
    const up = vector(0, 0, 1);
    const lh = vector(0 * mm, 0 * mm, layerHeight);
    const tools = [qCreatedBy(id + "seat", EntityType.BODY), qCreatedBy(id + "bore", EntityType.BODY),
            floatingHoleLayer(context, id + "layer1", c, up, vector(1, 0, 0), seatR, raceR, layerHeight),
            floatingHoleLayer(context, id + "layer2", c + lh, up, vector(1, 0, 0), raceR, raceR, layerHeight),
            floatingHoleLayer(context, id + "layer3", c + 2 * lh, up, vector(0, 1, 0), raceR, boreR, layerHeight),
            floatingHoleLayer(context, id + "layer4", c + 3 * lh, up, vector(0, 1, 0), boreR, boreR, layerHeight)];
    opBoolean(context, id + "cut", { "tools" : qUnion(tools), "targets" : block, "operationType" : BooleanOperationType.SUBTRACTION });
    setProperty(context, { "entities" : block, "propertyType" : PropertyType.NAME, "value" : "Floating-hole bridge test" });
    return couponItem(block);
}

/**
 * Engraving tool bodies for one line of text on a face at height topZ, fitted inside the box
 * centre +- (halfW, halfH). skText scales text to its box height and lets it run over sideways,
 * so a probe sketch measures it first and the box is shrunk to fit. Returns no bodies (rather than
 * failing the coupon) if the text can't be made.
 */
function couponLabel(context is Context, id is Id, text is string, centre is Vector, halfW is ValueWithUnits,
    halfH is ValueWithUnits, topZ is ValueWithUnits) returns Query
{
    var result = qNothing();
    try silent
    {
        const topPlane = plane(vector(0 * millimeter, 0 * millimeter, topZ), vector(0, 0, 1), vector(1, 0, 0));
        const probe = newSketchOnPlane(context, id + "probe", { "sketchPlane" : topPlane });
        skText(probe, "text", { "text" : text, "fontName" : "OpenSans-Bold.ttf",
                "firstCorner" : centre - vector(halfW, halfH), "secondCorner" : centre + vector(halfW, halfH) });
        skSolve(probe);
        const pb = evBox3d(context, { "topology" : qCreatedBy(id + "probe", EntityType.BODY) });
        const pw = pb.maxCorner[0] - pb.minCorner[0];
        const ph = pb.maxCorner[1] - pb.minCorner[1];
        opDeleteBodies(context, id + "deleteProbe", { "entities" : qCreatedBy(id + "probe", EntityType.BODY) });
        const fit = min(min(1, 2 * halfW / pw), 2 * halfH / ph);
        const h = halfH * fit;

        const sk = newSketchOnPlane(context, id + "sketch", { "sketchPlane" : topPlane });
        skText(sk, "text", { "text" : text, "fontName" : "OpenSans-Bold.ttf",
                "firstCorner" : centre - vector(halfW, h), "secondCorner" : centre + vector(halfW, h) });
        skSolve(sk);
        opExtrude(context, id + "extrude", { "entities" : qSketchRegion(id + "sketch", true), "direction" : vector(0, 0, -1),
                "endBound" : BoundingType.BLIND, "endDepth" : ENGRAVE_DEPTH });
        opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(id + "sketch", EntityType.BODY) });
        const bodies = qCreatedBy(id + "extrude", EntityType.BODY);
        const bb = evBox3d(context, { "topology" : bodies });
        const mid = (bb.minCorner + bb.maxCorner) / 2;
        opTransform(context, id + "centre", { "bodies" : bodies,
                "transform" : transform(vector(centre[0] - mid[0], centre[1] - mid[1], 0 * millimeter)) });
        result = bodies;
    }
    return result;
}

// =====================================================================================
// Swervo basket: the frame between two modules. Four of these and four modules make the
// robot (FRAME.robotSize square). Each is a U-section tub as long as the gap between two
// modules and basketWidth wide (its end walls reach on across the module's face to the
// inner dovetail), top flush with their top plates, hanging on the modules' dovetails: lowered
// from above, its end walls' slots drop over the tails until it hangs on their 45 degree
// tops. Three M3s at each end (two bolts through the inner tail, one screw into an insert in
// the outer tail) keep it snug and stop it twisting; the dovetails carry the load.
//
// Built in module A's coordinates (A at the origin, the basket off its +X face). Module B
// sits at (wheelbase, 0), turned 90 degrees so its +Y face looks back at A. All four
// baskets are the same part; the A end and the B end differ (their bolt heights), so a
// basket goes in either way round. Inside, small vertical rails on both long walls take the
// sleds (Swervo sled) that hold what goes in it. Prints as built, floor down, no supports.
// =====================================================================================

const DOVETAIL_FIT_BOUNDS = { (millimeter) : [0, 0.2, 1] } as LengthBoundSpec;

annotation { "Feature Type Name" : "Swervo basket",
             "Feature Type Description" : "The frame between two Swervo modules: a tub hanging on their dovetails" }
export const swervoBasket = defineFeature(function(context is Context, id is Id, params is map)
    precondition
    {
        annotation { "Name" : "Dovetail clearance (each side)" }
        isLength(params.dovetailFit, DOVETAIL_FIT_BOUNDS);
        annotation { "Name" : "Include COTS parts (the frame screws)", "Default" : true }
        params.includeCots is boolean;
        annotation { "Name" : "Face (eyes and webcam) on the front basket", "Default" : false }
        params.face is boolean;
        annotation { "Group Name" : "Where on the robot (none ticked: at the origin)", "Collapsed By Default" : false }
        {
            basketCheckboxes(params);
        }
    }
    {
        // The face goes on the front basket only: with Face and Front ticked, the front one is built
        // with the face and the other ticked spots get plain baskets.
        if (params.face)
        {
            if (params.atFront || !(params.atLeft || params.atBack || params.atRight))
            {
                const faceMates = basketBody(context, id + "face", params, true);
                const facePlaces = params.atFront ? [basketPlacement(BasketPosition.FRONT)] : [];
                placeCopies(context, id + "face", facePlaces);
                // Mate connectors for the SG90s and the webcam, which go in in the assembly.
                keyMates(context, id + "face", faceMates, size(facePlaces) == 0 ? [identityTransform()] : facePlaces);
            }
            const others = basketPlacements(mergeMaps(params, { "atFront" : false }));
            if (size(others) > 0)
            {
                basketBody(context, id + "plain", params, false);
                placeCopies(context, id + "plain", others);
            }
        }
        else
        {
            basketBody(context, id, params, false);
            placeCopies(context, id, basketPlacements(params));
        }
    });

/** Builds one basket at the origin (see Swervo basket), with or without the face. Returns, for the face, mate
 * connector specs (see keyMates) for the SG90s and the webcam. */
function basketBody(context is Context, id is Id, params is map, face is boolean) returns array
{
        const mm = millimeter;
        var faceMates = [];          // mate connectors for what goes in in the assembly (face only)
        const iE = HOUSING_FIXED.innerEdge;
        const oE = HOUSING_FIXED.outerEdge;
        const pillarLen = HOUSING_FIXED.cornerPillar;
        const topZ = HOUSING_FIXED.topPlateZ;
        const plateTop = topZ + HOUSING_FIXED.topPlateThickness;
        // The face can stand taller than the modules (params.faceRaise, the Maurice's): the rim, eyes and brows go up with it.
        const top = plateTop + ((face && params.faceRaise is ValueWithUnits) ? params.faceRaise : 0 * mm);
        // The Maurice's face part can start higher (params.faceBottom) and leave the webcam out (params.webcam false).
        const bottom = (face && params.faceBottom is ValueWithUnits) ? params.faceBottom : FRAME.basketBottom;
        const webcam = !(face && params.webcam == false);
        if (bottom > plateTop - FRAME.tailLength - FRAME.tailTopBelowPlate - 5 * mm)
            throw regenError("The basket must reach below the dovetails.", []);
        const wall = FRAME.basketWall;
        const wheelbase = FRAME.robotSize - 2 * oE;
        const xA = iE + FRAME.blockJut;                      // the basket's end faces, against the modules' blocks
        const xB = wheelbase - iE - FRAME.blockJut;
        const xMid = (xA + xB) / 2;
        const yOut = -oE;                                    // flush with the robot's side
        const yIn = yOut + FRAME.basketWidth;               // the tub's inner wall
        const uMid = (yOut + yIn) / 2;
        const tailTop = plateTop - FRAME.tailTopBelowPlate;
        const c = params.dovetailFit;
        const endThick = FRAME.tailDepth + c + FRAME.slotBacking;   // end wall where the slots are
        const boss = FRAME.tailFlare / 2 + c + 2.5 * mm;            // half-width of the thick part round each slot
        const uInner = 2 * (-oE + FRAME.basketWidth / 2) - FRAME.outerTailU;
        // inner, outer; none when params.tailSlots is false (the Maurice cuts its own, where the basket sits in it)
        const uSpots = params.tailSlots == false ? [] : [uInner, FRAME.outerTailU];
        if (xB - xA < 2 * endThick + 50 * mm)
            throw regenError("The robot is too small for these baskets: raise robotSize.", []);
        if (yIn > iE)
            throw regenError("The basket is wider than the module.", []);

        // ---- Shell: outer solid less the cavity ----
        fCuboid(context, id + "body", { "corner1" : vector(xA, yOut, bottom), "corner2" : vector(xB, yIn, top) });
        var solids = [qCreatedBy(id + "body", EntityType.BODY)];
        var basket = qUnion(solids);
        fCuboid(context, id + "cavity", { "corner1" : vector(xA + wall, yOut + wall, bottom + FRAME.basketFloor),
                "corner2" : vector(xB - wall, yIn - wall, top + 1 * mm) });
        opBoolean(context, id + "hollow", { "tools" : qCreatedBy(id + "cavity", EntityType.BODY),
                "targets" : basket, "operationType" : BooleanOperationType.SUBTRACTION });

        // ---- Sled rails: small vertical dovetails up the inside of both long walls (see Swervo sled) ----
        const g = basketGeometry();
        var rails = [];
        for (var k = 0; k < size(g.railXs); k += 1)
        {
            for (var side in (face ? [1] : [0, 1]))
            {
                const base = side == 0 ? vector(g.railXs[k], yOut + wall, bottom + FRAME.basketFloor - 0.01 * mm) : vector(g.railXs[k], yIn - wall, bottom + FRAME.basketFloor - 0.01 * mm);
                rails = append(rails, dovetailSolidSized(context, id + ("rail" ~ toString(side) ~ "_" ~ toString(k)), base,
                        side == 0 ? vector(0, 1, 0) : vector(0, -1, 0), 0 * mm, 0.5 * mm, top, SLED.railNeck, SLED.railFlare, SLED.railDepth));
            }
        }

        // ---- Thick end walls round each slot, at both ends ----
        var bosses = [];
        for (var u in uSpots)
        {
            for (var e in [0, 1])
            {
                const bid = id + ("boss" ~ toString(e) ~ "_" ~ toString(size(bosses)));
                const x0 = e == 0 ? xA : xB - endThick;
                fCuboid(context, bid, { "corner1" : vector(x0, max(yOut, u - boss), bottom), "corner2" : vector(x0 + endThick, min(yIn, u + boss), top) });
                bosses = append(bosses, qCreatedBy(bid, EntityType.BODY));
            }
        }
        // ---- The face: servo cradles behind the eyes, a bay for the webcam (inside the outer wall) ----
        var faceParts = [];
        var faceCuts = [];
        const eyeZ = top - FACE.eyeDrop;
        const holeR = FACE.disc / 2 + FACE.gap;
        const eyeXs = [xMid - FACE.eyeGap / 2 - holeR, xMid + FACE.eyeGap / 2 + holeR];
        const splineTopN = FACE.discThick + FACE.bossLen - FACE.splineEngage;   // in from the face
        const tabN = splineTopN + FACE.sg90SplineToTab;                         // the tabs' top face
        const bodyZOff = FACE.sg90Length / 2 - FACE.sg90SplineFromEnd;           // servo body centre above the spline (body up, out of the webcam's way)
        const cradleT = 3 * mm;
        const faceY = face ? yOut + FACE.recess : yOut;   // the face's outside
        const geared = face && params.gearedEyes == true;
        if (face)
        {
            // Set the outer wall back by FACE.recess between the end walls' thick parts: cut the front away
            // and put a new wall there.
            const fx0 = xA + endThick;
            const fx1 = xB - endThick;
            fCuboid(context, id + "recessCut", { "corner1" : vector(fx0, yOut - 1 * mm, bottom - 1 * mm), "corner2" : vector(fx1, faceY, top + 1 * mm) });
            opBoolean(context, id + "recess", { "tools" : qCreatedBy(id + "recessCut", EntityType.BODY), "targets" : qUnion(solids),
                    "operationType" : BooleanOperationType.SUBTRACTION });
            fCuboid(context, id + "faceWall", { "corner1" : vector(fx0 - 0.01 * mm, faceY, bottom), "corner2" : vector(fx1 + 0.01 * mm, faceY + wall, top) });
            faceParts = append(faceParts, qCreatedBy(id + "faceWall", EntityType.BODY));
            if (eyeXs[0] - holeR - 2 * mm - cradleT < fx0 || eyeZ + holeR > top - 3 * mm)
                throw regenError("The eyes don't fit on the face: make FACE.disc smaller.", []);
            // Eyebrow layout, in from the face (n): wall 0-3, the lift bar, the crank, the brow servo's plate.
            const browZ = top - FACE.browDrop;                        // the brows' inner screws at rest
            const zs = browZ - FACE.browScrewAbovePin;                // the brow servo's spline
            const innerXs = [xMid - FACE.browInner, xMid + FACE.browInner];
            const pivotXs = [eyeXs[0] - FACE.browPivotOut, eyeXs[1] + FACE.browPivotOut];
            const barN0 = wall + 0.3 * mm;
            const barN1 = barN0 + FACE.browBarThick;
            const crankN0 = barN1 + 0.3 * mm;
            const crankN1 = crankN0 + 5 * mm;
            const bTabN = crankN1 - FACE.splineEngage + FACE.sg90SplineToTab;   // the brow servo's tabs' top face
            const bBodyZ = zs + FACE.sg90SplineFromEnd - FACE.sg90Length / 2;  // its body hangs down from the spline
            const capTop = zs - 14.5 * mm;      // below the crank's sweep: nothing fixed above this...
            const capHalf = 20 * mm;            // ... this far either side of the middle (but the eyebrow servo's plate)
            const halfZ = FACE.sg90TabSpan / 2 + 3 * mm;
            for (var ei = 0; ei < 2; ei += 1)
            {
                const ex = eyeXs[ei];
                const bz = eyeZ + bodyZOff;
                const ribU = holeR + 2 * mm;                 // ribs land on the wall outside the eye's hole
                // The plate, behind the eye (it prints upright with the basket, so nothing under it is flat):
                //   - a rib at its outer end, from the floor up, on the wall outside the eye's hole;
                //   - a column under the servo's outer side, from the floor (outside the webcam bay);
                //   - between rib and column the plate's underside peaks at BASKET_SLOPE; past the column, toward
                //     the middle, it rises at BASKET_SLOPE to the plate's inner end, 3 mm past the servo's body
                //     (nothing further in: the eyebrow mechanism has its own fin).
                // t runs from the plate's outer end toward the middle.
                const sIn = ei == 0 ? 1 : -1;
                const xOut = ex - sIn * (ribU + cradleT);              // the plate's outer end
                const xOf = function(t) { return xOut + sIn * t; };
                const slopeK = tan(BASKET_SLOPE);
                const zTop = bz + halfZ;
                const tR = cradleT;                                    // the rib's inside
                // column: 8 mm wide, ending 1 mm outboard of the servo's centre or 1 mm outside the webcam bay;
                // its top low enough that the rising underside reaches bz - halfZ under the servo
                const bayOut = FACE.camW / 2 + 0.5 * mm + 4 * mm;
                const colIn = ei == 0 ? min(ex - 1 * mm, xMid - bayOut - 1 * mm) : max(ex + 1 * mm, xMid + bayOut + 1 * mm);
                const tC1 = abs(colIn - xOut);
                const tC0 = tC1 - 8 * mm;
                const zb0 = bz - halfZ - abs(ex - colIn) * tan(BASKET_SLOPE);   // the column's top
                const tIn = abs(ex - xOut) + FACE.sg90Width / 2 + 0.3 * mm + 3 * mm;   // the plate's inner end
                if (tIn > abs(xMid - sIn * capHalf - xOut))
                    throw regenError("The eye servo cradles run into the eyebrow mechanism: check the face.", []);
                const zIn = zb0 + (tIn - tC1) * slopeK;
                if (zb0 + (abs(ex - xOut) + FACE.sg90Width / 2 + 0.3 * mm - tC1) * slopeK > bz - FACE.sg90Length / 2 - 0.3 * mm - 2 * mm)
                    throw regenError("The eye servo cradles' undersides come up into the servos: check the face.", []);
                var pts = [vector(xOf(0 * mm), zb0), vector(xOf(tR), zb0), vector(xOf((tR + tC0) / 2), zb0 + (tC0 - tR) / 2 * slopeK),
                        vector(xOf(tC0), zb0), vector(xOf(tC1), zb0), vector(xOf(tIn), zIn), vector(xOf(tIn), zTop)];
                pts = concatenateArrays([pts, [vector(xOf(0 * mm), zTop), vector(xOf(0 * mm), zb0)]]);
                faceParts = append(faceParts, prismXZ(context, id + ("cradle" ~ toString(ei)), faceY + tabN - cradleT, faceY + tabN, pts));
                faceParts = append(faceParts, faceBox(context, id + ("rib" ~ toString(ei)), faceY, min(xOf(0 * mm), xOf(tR)), max(xOf(0 * mm), xOf(tR)),
                        wall - 0.5 * mm, tabN, bottom + FRAME.basketFloor - 0.01 * mm, zTop));
                faceParts = append(faceParts, faceBox(context, id + ("column" ~ toString(ei)), faceY, min(xOf(tC0), xOf(tC1)), max(xOf(tC0), xOf(tC1)),
                        tabN - 6 * mm, tabN, bottom + FRAME.basketFloor - 0.01 * mm, zb0 + 0.01 * mm));
                if (webcam && zb0 + 1 * mm * tan(BASKET_SLOPE) < FACE.camZ + FACE.camH / 2 + 3 * mm)
                    throw regenError("The eye servo cradles come down into the webcam bay: lower FACE.camZ or make the webcam smaller.", []);
                if (geared)
                {
                    // the eye's shaft runs through the plate (its front bearing)
                    fCylinder(context, id + ("shaftHole" ~ toString(ei)), { "bottomCenter" : vector(ex, faceY + tabN - cradleT - 1 * mm, eyeZ),
                            "topCenter" : vector(ex, faceY + tabN + 1 * mm, eyeZ), "radius" : FACE_GEARS.shaftDia / 2 + 0.2 * mm });
                    faceCuts = append(faceCuts, qCreatedBy(id + ("shaftHole" ~ toString(ei)), EntityType.BODY));
                }
                // the servo's body passes through the plate; its tabs screw to the plate's back (M2 self-tappers)
                if (!geared)
                    faceCuts = append(faceCuts, faceBox(context, id + ("servoCut" ~ toString(ei)), faceY, ex - FACE.sg90Width / 2 - 0.3 * mm, ex + FACE.sg90Width / 2 + 0.3 * mm,
                            tabN - cradleT - 1 * mm, tabN + 1 * mm, bz - FACE.sg90Length / 2 - 0.3 * mm, bz + FACE.sg90Length / 2 + 0.3 * mm));
                for (var sgn in (geared ? [] : [-1, 1]))
                {
                    fCylinder(context, id + ("tabHole" ~ toString(ei) ~ (sgn > 0 ? "P" : "N")), { "bottomCenter" : vector(ex, faceY + tabN - cradleT - 1 * mm, bz + sgn * FACE.sg90TabHoles / 2),
                            "topCenter" : vector(ex, faceY + tabN + 1 * mm, bz + sgn * FACE.sg90TabHoles / 2), "radius" : 0.8 * mm });
                    faceCuts = append(faceCuts, qCreatedBy(id + ("tabHole" ~ toString(ei) ~ (sgn > 0 ? "P" : "N")), EntityType.BODY));
                }
                // the eye's hole through the wall
                // (pointed at the top so the wall above it prints without support; flat 2 mm under the rim)
                faceCuts = append(faceCuts, prismXZ(context, id + ("eyeHole" ~ toString(ei)), faceY - 1 * mm, faceY + wall + 0.5 * mm,
                        teardropPoints(ex, eyeZ, holeR, top - 2 * mm)));
            }
            const camTopZ = FACE.camZ + FACE.camH / 2 + 2 * mm;
            if (eyeZ - holeR < bottom + FRAME.basketFloor + 1 * mm)
                throw regenError("The eyes come down below the face part's floor: raise the face.", []);
            if (webcam)
            {
            // Webcam bay, low in the middle, behind the eyes' lower halves (1 mm behind the discs). The webcam goes in
            // from behind: lower it in behind the brow servo, slide it forward onto two posts up from the floor,
            // between side walls, against lips on the wall below the eyes; a strap across its back screws into
            // inserts in the side walls' backs. The lens looks out through a window that opens for its field of view.
            const cw = FACE.camW / 2 + 0.5 * mm;
            const cz0 = FACE.camZ - FACE.camH / 2 - 0.3 * mm;
            const cz1 = FACE.camZ + FACE.camH / 2 + 2 * mm;
            const cf = wall + 1 * mm;                       // the webcam's front, in from the face
            const cd = cf + FACE.camD + 0.5 * mm;           // its back: the strap goes on here
            const sideZ0 = max(cz0 - 3 * mm, bottom + FRAME.basketFloor - 0.01 * mm);
            const sideT = 4 * mm;
            for (var sgn in [-1, 1])
            {
                const tag = sgn > 0 ? "P" : "N";
                const uIn = xMid + sgn * cw;                // the side wall's inside face
                faceParts = append(faceParts, faceBox(context, id + ("camSide" ~ tag), faceY, min(uIn, uIn + sgn * sideT), max(uIn, uIn + sgn * sideT), cf - 0.01 * mm, cd,
                        sideZ0, cz1));
                // front lip: on the wall, 6 mm in from the side wall, stopping 1 mm below the eye's hole
                const lu0 = min(uIn - sgn * 6 * mm, uIn + sgn * sideT);
                const lu1 = max(uIn - sgn * 6 * mm, uIn + sgn * sideT);
                const eyeX = eyeXs[sgn > 0 ? 1 : 0];
                const lipDx = (eyeX >= lu0 && eyeX <= lu1) ? 0 * mm : min(abs(lu0 - eyeX), abs(lu1 - eyeX));
                const lipTop = lipDx >= holeR ? cz1 : min(cz1, eyeZ - sqrt(holeR * holeR - lipDx * lipDx) - 1 * mm);
                if (lipTop < cz0 + 5 * mm)
                    throw regenError("The eyes come down too far for the webcam's lips: lower FACE.camZ or raise the eyes.", []);
                faceParts = append(faceParts, faceBox(context, id + ("camLip" ~ tag), faceY, lu0, lu1, wall - 0.5 * mm, cf, sideZ0, lipTop));
                // post: floor to the webcam's underside
                if (cz0 > bottom + FRAME.basketFloor + 0.5 * mm)
                    faceParts = append(faceParts, faceBox(context, id + ("camPost" ~ tag), faceY, min(uIn - sgn * 8 * mm, uIn + sgn * sideT),
                            max(uIn - sgn * 8 * mm, uIn + sgn * sideT), wall - 0.5 * mm, cd, bottom + FRAME.basketFloor - 0.01 * mm, cz0));
                // boss at the side wall's back for the strap's insert
                faceParts = append(faceParts, faceBox(context, id + ("camBoss" ~ tag), faceY, min(uIn, uIn + sgn * 7 * mm), max(uIn, uIn + sgn * 7 * mm),
                        cd - 8 * mm, cd, bottom + FRAME.basketFloor - 0.01 * mm, FACE.camZ + 4 * mm));
                fCylinder(context, id + ("camInsert" ~ tag), { "bottomCenter" : vector(uIn + sgn * 3.5 * mm, faceY + cd + 0.1 * mm, FACE.camZ),
                        "topCenter" : vector(uIn + sgn * 3.5 * mm, faceY + cd - HOUSING_FIXED.insertDepth, FACE.camZ), "radius" : HOUSING_FIXED.insertHole / 2 });
                faceCuts = append(faceCuts, qCreatedBy(id + ("camInsert" ~ tag), EntityType.BODY));
            }
            const windowR = FACE.camLens / 2 + cf * tan(FACE.camFov / 2) + 0.5 * mm;
            faceCuts = append(faceCuts, prismXZ(context, id + "camWindow", faceY - 1 * mm, faceY + wall + 1 * mm, teardropPoints(xMid, FACE.camZ, windowR, top)));
            if (cz0 < bottom + FRAME.basketFloor)
                throw regenError("The webcam sits too low in the face.", []);
            if (cz1 + 1 * mm > eyeZ + bodyZOff - halfZ)
                reportFeatureWarning(context, id, "The webcam bay runs into the eyes' servo cradles: lower FACE.camZ or the eyes.");
            if (norm(vector(eyeXs[1] - xMid, eyeZ - FACE.camZ)) < holeR + windowR + 1.5 * mm)
                reportFeatureWarning(context, id, "The webcam's window runs into the eyes' holes: lower FACE.camZ or the eyes.");
            if (!geared && bTabN - 4 * mm + FACE.sg90Height + FACE.camD + 1 * mm > FRAME.basketWidth - FACE.recess - wall)
                reportFeatureWarning(context, id, "There's no room to lower the webcam in behind the eyebrow servo.");
            }

            // ---- Eyebrow mechanism (fixed parts) ----
            // A key up the wall's back that the lift bar slides on (keeps it level, so both brows move together).
            const keyU = xMid - 6 * mm;
            const kz = zs - FACE.browTravel - 5.5 * mm;
            const sk = tan(BASKET_SLOPE);
            faceParts = append(faceParts, prismYZ(context, id + "browKey", keyU - 1 * mm, keyU + 1 * mm,
                    [vector(faceY + wall - 0.5 * mm, kz), vector(faceY + wall + 1.8 * mm, kz + 2.3 * mm * sk), vector(faceY + wall + 1.8 * mm, top),
                     vector(faceY + wall - 0.5 * mm, top), vector(faceY + wall - 0.5 * mm, kz)]));
            // The brow servo's plate (body through it, spline toward the face, tabs screwed to its back), two
            // ribs behind it, and a block under it tying it to the eye cradles.
            const bp0 = xMid - FACE.sg90Width / 2 - 3 * mm;
            const bp1 = xMid + FACE.sg90Width / 2 + 3 * mm;
            const bpz0 = bBodyZ - halfZ;
            const bpz1 = bBodyZ + halfZ;
            // All of it stands on a fin up the middle of the wall (between the eyes, above the webcam), its
            // underside rising from the wall at BASKET_SLOPE; the plate's and block's undersides rise from the
            // fin's sides at BASKET_SLOPE too, and so do the ribs' from the plate's back.
            const finHalf = 3 * mm;
            const finTop = bBodyZ - FACE.sg90Length / 2 - 0.5 * mm;     // under the servo's body
            const finZw = webcam ? camTopZ + 2 * mm : bottom + FRAME.basketFloor - 0.01 * mm;   // its underside at the wall: above the webcam
            const finBackZ = finZw + (bTabN - (wall - 0.5 * mm)) * sk;
            if (finBackZ > bpz0 || finTop > capTop || finTop < bpz0 + 4.5 * mm)
                throw regenError("The fin under the eyebrow servo doesn't fit between the webcam and the servo: check the face.", []);
            faceParts = append(faceParts, prismYZ(context, id + "browFin", xMid - finHalf, xMid + finHalf,
                    [vector(faceY + wall - 0.5 * mm, finZw), vector(faceY + bTabN, finBackZ), vector(faceY + bTabN, finTop),
                     vector(faceY + wall - 0.5 * mm, finTop), vector(faceY + wall - 0.5 * mm, finZw)]));
            const underAt = function(x) { return bpz0 + max(0 * mm, abs(x - xMid) - finHalf) * sk; };
            faceParts = append(faceParts, prismXZ(context, id + "browPlate", faceY + bTabN - cradleT, faceY + bTabN,
                    [vector(bp0, underAt(bp0)), vector(xMid - finHalf, bpz0), vector(xMid + finHalf, bpz0), vector(bp1, underAt(bp1)),
                     vector(bp1, bpz1), vector(bp0, bpz1), vector(bp0, underAt(bp0))]));
            for (var sgn in [-1, 1])
            {
                const rx0 = sgn < 0 ? bp0 : bp1 - 2 * mm;
                const rz = underAt(sgn < 0 ? bp0 : bp1);
                faceParts = append(faceParts, prismYZ(context, id + ("browRib" ~ (sgn > 0 ? "P" : "N")), rx0, rx0 + 2 * mm,
                        [vector(faceY + bTabN - 0.01 * mm, rz), vector(faceY + bTabN + 6 * mm, rz + 6 * mm * sk), vector(faceY + bTabN + 6 * mm, bpz1),
                         vector(faceY + bTabN - 0.01 * mm, bpz1), vector(faceY + bTabN - 0.01 * mm, rz)]));
            }
            // (in front of the plate only: behind it is the servo's lower tab; and its top clear of the lower tab
            // hole's top, which a top flush with it would just touch)
            if (underAt(bp0) > bpz0 + 4.5 * mm - 0.2 * mm)
                throw regenError("The eyebrow servo's block is too thin at its ends: check the face.", []);
            faceParts = append(faceParts, prismXZ(context, id + "browBlock", faceY + tabN - 1 * mm, faceY + bTabN - cradleT + 0.01 * mm,
                    [vector(bp0, underAt(bp0)), vector(xMid - finHalf, bpz0), vector(xMid + finHalf, bpz0), vector(bp1, underAt(bp1)),
                     vector(bp1, bpz0 + 4.5 * mm), vector(bp0, bpz0 + 4.5 * mm), vector(bp0, underAt(bp0))]));
            if (bpz0 + 4.5 * mm > bBodyZ - FACE.sg90Length / 2 - 1 * mm || bpz0 + 1 * mm > capTop)
                throw regenError("The eyebrow servo's plate doesn't meet the eye cradles: check the face.", []);
            faceCuts = append(faceCuts, faceBox(context, id + "browServoCut", faceY, xMid - FACE.sg90Width / 2 - 0.3 * mm, xMid + FACE.sg90Width / 2 + 0.3 * mm,
                    bTabN - cradleT - 1 * mm, bTabN + 1 * mm, bBodyZ - FACE.sg90Length / 2 - 0.3 * mm, bBodyZ + FACE.sg90Length / 2 + 0.3 * mm));
            for (var sgn in [-1, 1])
            {
                fCylinder(context, id + ("browTabHole" ~ (sgn > 0 ? "P" : "N")), { "bottomCenter" : vector(xMid, faceY + bTabN - cradleT - 1 * mm, bBodyZ + sgn * FACE.sg90TabHoles / 2),
                        "topCenter" : vector(xMid, faceY + bTabN + 1 * mm, bBodyZ + sgn * FACE.sg90TabHoles / 2), "radius" : 0.8 * mm });
                faceCuts = append(faceCuts, qCreatedBy(id + ("browTabHole" ~ (sgn > 0 ? "P" : "N")), EntityType.BODY));
            }
            // Through the wall: the pivots' holes, and slots for the inner screws.
            for (var ei = 0; ei < 2; ei += 1)
            {
                fCylinder(context, id + ("browPivot" ~ toString(ei)), { "bottomCenter" : vector(pivotXs[ei], faceY - 1 * mm, browZ),
                        "topCenter" : vector(pivotXs[ei], faceY + wall + 1 * mm, browZ), "radius" : HOUSING_FIXED.clearanceHole / 2 });
                faceCuts = append(faceCuts, qCreatedBy(id + ("browPivot" ~ toString(ei)), EntityType.BODY));
                faceCuts = append(faceCuts, faceBox(context, id + ("browSlot" ~ toString(ei)), faceY, innerXs[ei] - 2.2 * mm, innerXs[ei] + 2.2 * mm, -1 * mm, wall + 1 * mm,
                        browZ - FACE.browTravel - 2 * mm, browZ + FACE.browTravel + 2 * mm));
                // wall left round the slot: above, to the rim; below, to the eye's hole
                const sdx = abs(innerXs[ei] - eyeXs[ei]) - 2.2 * mm;
                const holeTop = sdx >= holeR ? eyeZ : eyeZ + sqrt(holeR * holeR - sdx * sdx);
                if (top - (browZ + FACE.browTravel + 2 * mm) < 1.5 * mm || browZ - FACE.browTravel - 2 * mm - holeTop < 1.5 * mm)
                    throw regenError("The eyebrows' wall slots run into the rim or the eyes: check FACE.browDrop and FACE.browInner.", []);
                const pdx = abs(pivotXs[ei] - eyeXs[ei]);
                if (pdx < holeR + 3.5 * mm && browZ - 3.5 * mm < eyeZ + sqrt(holeR * holeR - min(pdx, holeR) * min(pdx, holeR)))
                    throw regenError("The eyebrows' pivots run into the eyes: check FACE.browPivotOut.", []);
            }
        }
        if (geared)
        {
            // ---- Geared eyes: the carrier behind the gears, hanging from the inner wall; the MG90 on its back ----
            const G = FACE_GEARS;
            const browZg = top - FACE.browDrop;
            const bTabNg = wall + 0.3 * mm + FACE.browBarThick + 0.3 * mm + 5 * mm - FACE.splineEngage + FACE.sg90SplineToTab;
            if (G.gearN0 < bTabNg + 18 * mm)
                throw regenError("The eye gears would hit the eyebrow servo: move FACE_GEARS.gearN0 back.", []);
            const splineN = G.gearN0 + G.width - FACE.splineEngage;       // the MG90's spline top
            const cN1 = splineN + FACE.sg90SplineToTab;                    // its tabs, on the carrier's back
            const cN0 = cN1 - cradleT;
            const dN = yIn - wall - faceY;                                 // the inner wall's face side
            if (cN1 + 16 * mm > dN)
                throw regenError("The eye servo doesn't fit between the gears and the inner wall.", []);
            const sz = eyeZ + bodyZOff;                                    // the MG90's body centre (body up)
            const cz0g = eyeZ - G.carrierBelow;
            const cz1g = eyeZ + G.carrierAbove;
            const halfW = (eyeXs[1] - eyeXs[0]) / 2 + G.rearDia / 2 + 5 * mm;
            faceParts = append(faceParts, faceBox(context, id + "carrier", faceY, xMid - halfW, xMid + halfW, cN0, cN1, cz0g, cz1g));
            const zR = cz0g - (dN - cN1) * tan(BASKET_SLOPE);              // the ribs' undersides, at the inner wall
            const camTop = FACE.camZ + FACE.camH / 2 + 2 * mm;
            if (zR < (webcam ? camTop + 3 * mm : bottom + FRAME.basketFloor))
                throw regenError("The geared eyes' carrier comes down into the webcam's way in: raise the face.", []);
            var ribXs = [];
            for (var rx in G.ribXs)
                ribXs = concatenateArrays([ribXs, [xMid - rx, xMid + rx]]);
            for (var ri = 0; ri < size(ribXs); ri += 1)
                faceParts = append(faceParts, prismYZ(context, id + ("carrierRib" ~ toString(ri)), ribXs[ri] - 1 * mm, ribXs[ri] + 1 * mm,
                        [vector(faceY + cN1 - 0.01 * mm, cz0g), vector(faceY + dN + 0.01 * mm, zR), vector(faceY + dN + 0.01 * mm, cz1g),
                         vector(faceY + cN1 - 0.01 * mm, cz1g), vector(faceY + cN1 - 0.01 * mm, cz0g)]));
            // the MG90 through the carrier (spline toward the face), and the shafts' rear bearings
            faceCuts = append(faceCuts, faceBox(context, id + "eyeServoCut", faceY, xMid - FACE.sg90Width / 2 - 0.3 * mm, xMid + FACE.sg90Width / 2 + 0.3 * mm,
                    cN0 - 1 * mm, cN1 + 1 * mm, sz - FACE.sg90Length / 2 - 0.3 * mm, sz + FACE.sg90Length / 2 + 0.3 * mm));
            for (var sgn in [-1, 1])
            {
                const tg = sgn > 0 ? "P" : "N";
                fCylinder(context, id + ("eyeServoTab" ~ tg), { "bottomCenter" : vector(xMid, faceY + cN0 - 1 * mm, sz + sgn * FACE.sg90TabHoles / 2),
                        "topCenter" : vector(xMid, faceY + cN1 + 1 * mm, sz + sgn * FACE.sg90TabHoles / 2), "radius" : 0.8 * mm });
                fCylinder(context, id + ("rearBearing" ~ tg), { "bottomCenter" : vector(eyeXs[sgn > 0 ? 1 : 0], faceY + cN0 - 1 * mm, eyeZ),
                        "topCenter" : vector(eyeXs[sgn > 0 ? 1 : 0], faceY + cN1 + 1 * mm, eyeZ), "radius" : G.rearDia / 2 + 0.25 * mm });
                faceCuts = concatenateArrays([faceCuts, [qCreatedBy(id + ("eyeServoTab" ~ tg), EntityType.BODY), qCreatedBy(id + ("rearBearing" ~ tg), EntityType.BODY)]]);
            }
            // the webcam now goes in from the robot's middle, through the inner wall, under the carrier; wide enough
            // for a hex key straight back to the strap's screws (outboard of the webcam)
            const cwg = FACE.camW / 2 + 0.5 * mm + 7 * mm + 3 * mm;
            if (webcam)
                faceCuts = append(faceCuts, faceBox(context, id + "camWayIn", faceY, xMid - cwg, xMid + cwg, dN - SLED.railDepth - 0.5 * mm, dN + wall + 1 * mm,
                    FACE.camZ - FACE.camH / 2 - 1.5 * mm, camTop + 1 * mm));
        }
        basket = qUnion(concatenateArrays([solids, bosses, rails, faceParts]));
        opBoolean(context, id + "bossesOn", { "tools" : basket, "operationType" : BooleanOperationType.UNION });

        // ---- Cuts: dovetail slots, frame bolts, wire openings, accessory holes ----
        var cuts = [];
        var mates = [];
        for (var e in [0, 1])
        {
            const n = e == 0 ? vector(1, 0, 0) : vector(-1, 0, 0);   // the way the tails point, into the basket
            const face = e == 0 ? xA : xB;
            for (var k = 0; k < size(uSpots); k += 1)
            {
                cuts = append(cuts, dovetailSolid(context, id + ("slot" ~ toString(e) ~ toString(k)), vector(face, uSpots[k], bottom - 1 * mm), n,
                        c, 2 * mm, tailTop + c));
                // Lead-in: the bottom 5 mm of the slot 1 mm wider a side, so the tails find their slots as a
                // basket is lowered onto two modules at once.
                cuts = append(cuts, dovetailSolid(context, id + ("leadIn" ~ toString(e) ~ toString(k)), vector(face, uSpots[k], bottom - 1 * mm), n,
                        c + 1 * mm, 2 * mm, bottom + 5 * mm));
            }
            // A screw through each slot's backing into the insert in its tail.
            var boltSpots = [];
            for (var u in uSpots)
                boltSpots = append(boltSpots, { "u" : u, "z" : topZ - FRAME.screwDrop, "meet" : FRAME.tailDepth });
            for (var d = 0; d < size(boltSpots); d += 1)
            {
                const bs = boltSpots[d];
                const bid = id + ("bolt" ~ toString(e) ~ toString(d));
                fCylinder(context, bid, { "bottomCenter" : vector(face - n[0] * 1 * mm, bs.u, bs.z),
                        "topCenter" : vector(face + n[0] * (endThick + 1 * mm), bs.u, bs.z), "radius" : HOUSING_FIXED.clearanceHole / 2 });
                cuts = append(cuts, qCreatedBy(bid, EntityType.BODY));
                mates = append(mates, { "at" : vector(face + n[0] * bs.meet, bs.u, bs.z), "z" : -n });
            }
            // Wire opening through the thin end wall between the two bosses.
            const oid = id + ("wires" ~ toString(e));
            const xw0 = e == 0 ? xA - 1 * mm : xB - wall - 1 * mm;
            // (its top a gable at BASKET_SLOPE, so it prints without support)
            const wy0 = FRAME.outerTailU + boss + 2 * mm;
            const wy1 = min(uInner - boss, yIn - wall) - 2 * mm;
            const wz0 = plateTop - 50 * mm;
            const wz1 = plateTop - 8 * mm;
            const wzr = max(wz0 + 5 * mm, wz1 - (wy1 - wy0) / 2 * tan(BASKET_SLOPE));
            cuts = append(cuts, prismYZ(context, oid, xw0, xw0 + wall + 2 * mm, [vector(wy0, wz0), vector(wy1, wz0), vector(wy1, wzr),
                    vector((wy0 + wy1) / 2, wz1), vector(wy0, wzr), vector(wy0, wz0)]));
        }
        // Zip-tie slots through the inner wall, between the rails, near the rim: a small tie through a pair
        // (one above the other) holds a cable bundle running along the basket against the wall, above
        // whatever sits in it (see WIRING.md).
        for (var ti = 0; ti < size(g.accessoryXs); ti += 1)
        {
            for (var tz in FRAME.tieSlotZs)
            {
                const tid = id + ("tie" ~ toString(ti) ~ "_" ~ toString(roundToPrecision(tz / mm, 0)));
                fCuboid(context, tid, { "corner1" : vector(g.accessoryXs[ti] - FRAME.tieSlotWidth / 2, yIn - wall - 1 * mm, plateTop - tz - FRAME.tieSlotHeight / 2),
                        "corner2" : vector(g.accessoryXs[ti] + FRAME.tieSlotWidth / 2, yIn + 1 * mm, plateTop - tz + FRAME.tieSlotHeight / 2) });
                cuts = append(cuts, qCreatedBy(tid, EntityType.BODY));
            }
        }
        // M3 holes through the inner wall, between the rails, two rows 38.1 mm apart: for bolting things to
        // the wall's middle side, in the robot's open middle. The Servo Hub lies there on the rear basket
        // (its holes are 76.2 x 38.1: three rail pitches, to 0.6 mm, which its #10 holes take up), nylocks
        // inside the basket. On the face, the keystone takes one spot.
        const faceKeyI = 1;                                  // the face's keystone: between rails 2 and 3
        for (var hi = 0; hi < size(g.accessoryXs); hi += 1)
        {
            if (face && hi == faceKeyI)
                continue;
            for (var hz in FRAME.innerHoleZs)
            {
                const hid = id + ("inHole" ~ toString(hi) ~ "_" ~ toString(roundToPrecision(hz / mm, 0)));
                fCylinder(context, hid, { "bottomCenter" : vector(g.accessoryXs[hi], yIn - wall - 1 * mm, hz), "topCenter" : vector(g.accessoryXs[hi], yIn + 1 * mm, hz),
                        "radius" : HOUSING_FIXED.clearanceHole / 2 });
                cuts = append(cuts, qCreatedBy(hid, EntityType.BODY));
            }
        }
        if (face && !geared)
        {
            // The face's own patch cable (eyes and eyebrows: see WIRING.md) plugs into a keystone jack in the
            // inner wall, from the robot's middle; the wall is thinned to 2 mm round it, inside, for its latch.
            const kx = g.accessoryXs[faceKeyI];
            const kz0 = FRAME.faceKeystoneZ;
            const kz1 = kz0 + MODULE_PORT.keystoneH;
            fCuboid(context, id + "faceKeystone", { "corner1" : vector(kx - MODULE_PORT.keystoneW / 2, yIn - wall - 1 * mm, kz0),
                    "corner2" : vector(kx + MODULE_PORT.keystoneW / 2, yIn + 1 * mm, kz1) });
            fCuboid(context, id + "faceKeystoneThin", { "corner1" : vector(kx - 9.5 * mm, yIn - wall - 1 * mm, kz0 - 3 * mm),
                    "corner2" : vector(kx + 9.5 * mm, yIn - MODULE_PORT.wall, kz1 + 1 * mm) });
            cuts = concatenateArrays([cuts, [qCreatedBy(id + "faceKeystone", EntityType.BODY), qCreatedBy(id + "faceKeystoneThin", EntityType.BODY)]]);
        }
        // M3 holes along the outer wall, between the rails, two rows, for bolting accessories on: the bolt
        // goes on through a sled's outer flange (which has the same holes) to a nylock inside the sled.
        var ai = 0;
        for (var ax in (face ? [] : g.accessoryXs))
        {
            for (var z in g.accessoryZs)
            {
                const hid = id + ("acc" ~ toString(ai));
                fCylinder(context, hid, { "bottomCenter" : vector(ax, yOut - 1 * mm, z), "topCenter" : vector(ax, yOut + wall + 1 * mm, z),
                        "radius" : HOUSING_FIXED.clearanceHole / 2 });
                cuts = append(cuts, qCreatedBy(hid, EntityType.BODY));
                ai += 1;
            }
        }
        cuts = concatenateArrays([cuts, faceCuts]);
        opBoolean(context, id + "cuts", { "tools" : qUnion(cuts), "targets" : basket, "operationType" : BooleanOperationType.SUBTRACTION });
        setProperty(context, { "entities" : basket, "propertyType" : PropertyType.NAME, "value" : face ? "Swervo basket (face)" : "Swervo basket" });
        if (face)
        {
            for (var ei = 0; ei < 2; ei += 1)
                eyeDisc(context, id + ("eye" ~ toString(ei)), vector(eyeXs[ei], faceY, eyeZ), geared ? tabN : -1 * mm);
            if (geared)
                eyeGears(context, id + "eyeGears", faceY, xMid, eyeXs, eyeZ, tabN);
            browParts(context, id + "brows", faceY, xMid, top, eyeXs, params.includeCots);
            if (webcam)
            {
            // Webcam strap: across the webcam's back, an M3 x 8 into each side wall's insert.
            const sw = FACE.camW / 2 + 0.5 * mm + 7 * mm;
            const cd = wall + 1 * mm + FACE.camD + 0.5 * mm;
            const strap = faceBox(context, id + "camStrap", faceY, xMid - sw, xMid + sw, cd + 0.1 * mm, cd + 3.1 * mm, FACE.camZ - 5 * mm, FACE.camZ + 5 * mm);
            for (var sgn in [-1, 1])
            {
                const hu = xMid + sgn * (FACE.camW / 2 + 0.5 * mm + 3.5 * mm);
                fCylinder(context, id + ("strapHole" ~ (sgn > 0 ? "P" : "N")), { "bottomCenter" : vector(hu, faceY + cd, FACE.camZ),
                        "topCenter" : vector(hu, faceY + cd + 3.2 * mm, FACE.camZ), "radius" : HOUSING_FIXED.clearanceHole / 2 });
                opBoolean(context, id + ("strapCut" ~ (sgn > 0 ? "P" : "N")), { "tools" : qCreatedBy(id + ("strapHole" ~ (sgn > 0 ? "P" : "N")), EntityType.BODY),
                        "targets" : strap, "operationType" : BooleanOperationType.SUBTRACTION });
                if (params.includeCots)
                {
                    cotsInsert(context, id + ("strapInsert" ~ (sgn > 0 ? "P" : "N")), vector(hu, faceY + cd, FACE.camZ), vector(0, -1, 0));
                    cotsScrew(context, id + ("strapScrew" ~ (sgn > 0 ? "P" : "N")), vector(hu, faceY + cd + 3.1 * mm, FACE.camZ), vector(0, -1, 0), 8 * mm);
                }
            }
            setProperty(context, { "entities" : strap, "propertyType" : PropertyType.NAME, "value" : "Webcam strap" });
            }
            // The SG90s and the webcam aren't modelled here: they go in in the assembly, on these.
            const cwM = FACE.camW / 2 + 0.5 * mm;
            const browSpline = top - FACE.browDrop - FACE.browScrewAbovePin;
            const browSplineN = wall + 0.3 * mm + FACE.browBarThick + 0.3 * mm + 5 * mm - FACE.splineEngage;
            const browTabN = browSplineN + FACE.sg90SplineToTab;
            const browBodyZ = browSpline + FACE.sg90SplineFromEnd - FACE.sg90Length / 2;
            if (geared)
            {
                const splineN = FACE_GEARS.gearN0 + FACE_GEARS.width - FACE.splineEngage;
                faceMates = append(faceMates, { "origin" : vector(xMid, faceY + splineN, eyeZ), "x" : vector(0, 0, 1), "z" : vector(0, -1, 0),
                        "inside" : vector(xMid + 20 * mm, faceY + splineN + FACE.sg90SplineToTab - 1.5 * mm, eyeZ), "name" : "MG90 spline top (both eyes)" });
            }
            else
            {
                for (var ei = 0; ei < 2; ei += 1)
                    faceMates = append(faceMates, { "origin" : vector(eyeXs[ei], faceY + splineTopN, eyeZ), "x" : vector(0, 0, 1), "z" : vector(0, -1, 0),
                            "inside" : vector(eyeXs[ei], faceY + tabN - 1.5 * mm, eyeZ + bodyZOff + FACE.sg90TabSpan / 2 + 2 * mm),
                            "name" : "SG90 spline top (eye)" });
            }
            faceMates = append(faceMates, { "origin" : vector(xMid, faceY + browSplineN, browSpline), "x" : vector(0, 0, -1), "z" : vector(0, -1, 0),
                    "inside" : vector(xMid, faceY + browTabN - 1.5 * mm, browBodyZ + FACE.sg90TabSpan / 2 + 2 * mm), "name" : "SG90 spline top (eyebrows)" });
            if (webcam)
                faceMates = append(faceMates, { "origin" : vector(xMid, faceY + wall + 1 * mm, FACE.camZ), "x" : vector(1, 0, 0), "z" : vector(0, -1, 0),
                    "inside" : vector(xMid - cwM - 2 * mm, faceY + wall + 6 * mm, FACE.camZ), "name" : "Webcam lens (front face)" });
        }

        // Mate connectors: at each frame bolt hole where it meets the dovetail's tip, matching the
        // modules' "Frame bolt hole" connectors (coincident = basket in place).
        for (var m = 0; m < size(mates); m += 1)
            addMate(context, id + ("mateBolt" ~ toString(m)), mates[m].at, vector(0, 0, 1), mates[m].z, basket,
                    m < 2 ? "Frame screw (A end; pairs with module A's insert)" : "Frame screw (B end; pairs with module B's insert)");
        // Frame screws: head against the end wall's inside, through it into the tail's insert.
        if (params.includeCots)
        {
            for (var mi = 0; mi < size(mates); mi += 1)
            {
                const into = mates[mi].z;                    // toward the module
                const head = mates[mi].at - into * (endThick - FRAME.tailDepth);
                cotsScrew(context, id + ("frameScrew" ~ toString(mi)), head, into, 10 * mm);
            }
        }
        return faceMates;
}


// =====================================================================================
// Swervo sleds: what goes in the baskets. A basket's long walls have small vertical
// dovetail rails every SLED.railPitch; a sled is a plate against one wall with matching
// slots, dropped in from the top at any rail and resting on the basket floor, and just
// enough to hold its part, so two can share a basket (one on each wall).
// Built in a basket's coordinates (as Swervo basket builds it), so the two line up; prints
// as built, upright, no supports. Part sizes from REV's STEP models.
// =====================================================================================

const SLED = {
    "railNeck" : 4 * millimeter,        // Basket rails: dovetail width at the wall
    "railFlare" : 6 * millimeter,       // ... at the tip
    "railDepth" : 2.5 * millimeter,     // ... how far they stand out
    "railPitch" : 25.6 * millimeter,    // ... and how far apart: the hubs' 128 mm hole spacing is 5 of these, so their bolts land midway
                                        //   between two slots (the Servo Hub's 76.2 is 3, to 0.6 mm, which its #10 holes take up)
    "flange" : 5 * millimeter,          // Sled plate against the wall (the slots go in it)
    "bracket" : 6 * millimeter,         // ... for a hub's brackets: room for a socket head sunk in its back
    "floor" : 3 * millimeter,           // Sled floor
    "wallGap" : 0.3 * millimeter,       // Sled flange to basket wall
    "endPad" : 5 * millimeter           // Sled runs this far past its end slots' centres
};

// REV parts, from their STEP models (mm).
const BATTERY = { "length" : 113.5 * millimeter, "height" : 90.5 * millimeter, "thick" : 23 * millimeter };   // REV-31-1302, lead out of one end at a corner
const BIOENNO_6AH = { "length" : 108 * millimeter, "thick" : 64 * millimeter, "height" : 69 * millimeter };  // Bioenno BLF-1206A LiFePO4 (their figures: measure)
/**
 * The module's connector block (see WIRING.md): everything electrical on a module comes to one block
 * in the L's cut-away inner corner, so a module unplugs with two pulls. Four Powerpoles (motor + and -,
 * servo 6 V and GND), bonded 2 x 2, and an RJ45 keystone jack above them (encoder, AS5600 and the
 * servo's PWM), both facing +x (along the motor's inner face, into the robot's open middle, beside
 * the end of that face's basket). Keystone sizes are the usual panel cut-out: print the coupon first.
 */
const MODULE_PORT = {
    "face" : 90 * millimeter,          // the block's face, x (module coordinates; the inner faces are at innerEdge)
    "wall" : 2 * millimeter,           // face wall (the keystone clips over it: 1.5-2.2 mm)
    "side" : 1.5 * millimeter,
    "basketGap" : 1 * millimeter,      // clear of the basket's inner wall (it drops in past the block)
    "keystoneW" : 14.8 * millimeter,   // keystone jack cut-out (measure)
    "keystoneH" : 16.2 * millimeter,
    "ppFit" : 0.2 * millimeter,        // Powerpole housings' pocket clearance (each side)
    "ppProud" : 2 * millimeter,        // housings stand this far out of the face
    "ledge" : 1.5 * millimeter         // behind the housings, with a hole for their wires
};

const POWERPOLE_PAIR = { "long" : 15.9 * millimeter, "short" : 7.9 * millimeter, "length" : 24.6 * millimeter };   // two bonded PP15/30/45 housings
const HUB = { "length" : 143 * millimeter, "height" : 103 * millimeter, "thick" : 29.5 * millimeter,          // REV-31-1595 / -1153 case
              "holeAlong" : 128 * millimeter, "holeAcross" : 88 * millimeter,                                // flange slots (3.4 wide)...
              "flange" : 9.6 * millimeter };                                                                 // ...through this much case
const SERVO_HUB = { "length" : 85.7 * millimeter, "height" : 47.6 * millimeter, "thick" : 14.5 * millimeter,  // REV-11-1855
                    "holeAlong" : 76.2 * millimeter, "holeAcross" : 38.1 * millimeter,                       // 3 x 1.5 in (REV's docs: check)...
                    "flange" : 6.35 * millimeter };                                                          // ...through this much case (measured)
const SWITCH = { "cutLong" : 26.0 * millimeter, "cutShort" : 10.5 * millimeter,   // REV-31-1387 rocker: snaps into this hole (body 25.8 x 10.3)...
                 "panel" : 3 * millimeter,                                          // ...in a panel this thick (as REV's bracket)
                 "bezelLong" : 30.2 * millimeter, "bezelShort" : 13.6 * millimeter, "bezelHeight" : 2 * millimeter,
                 "tabSpan" : 32.4 * millimeter,                                     // snap tabs, across their tips
                 "bodyDepth" : 28 * millimeter };                                   // body and leads below the panel

/** Where a basket is, and its rails and accessory holes (shared by Swervo basket and Swervo sled). */
function basketGeometry() returns map
{
    const mm = millimeter;
    const oE = HOUSING_FIXED.outerEdge;
    const iE = HOUSING_FIXED.innerEdge;
    const top = HOUSING_FIXED.topPlateZ + HOUSING_FIXED.topPlateThickness;
    const bottom = FRAME.basketBottom;
    const wheelbase = FRAME.robotSize - 2 * oE;
    const xA = iE + FRAME.blockJut;
    const xB = wheelbase - iE - FRAME.blockJut;
    const xMid = (xA + xB) / 2;
    const endRoom = FRAME.tailDepth + 1 * mm + FRAME.slotBacking + 1 * mm;   // the end walls' thick parts, and a bit
    const n = floor(((xB - xA) - 2 * endRoom - 2 * SLED.endPad) / SLED.railPitch + 1e-6) + 1;   // (+1e-6: 160 / 20 must come out 8)
    var railXs = [];
    for (var k = 0; k < n; k += 1)
        railXs = append(railXs, xMid + (k - (n - 1) / 2) * SLED.railPitch);
    var accessoryXs = [];
    for (var k = 0; k < n - 1; k += 1)
        accessoryXs = append(accessoryXs, railXs[k] + SLED.railPitch / 2);
    return { "xA" : xA, "xB" : xB, "xMid" : xMid, "yOut" : -oE, "yIn" : -oE + FRAME.basketWidth, "wall" : FRAME.basketWall,
             "top" : top, "bottom" : bottom, "floorTop" : bottom + FRAME.basketFloor, "railXs" : railXs,
             "accessoryXs" : accessoryXs, "accessoryZs" : [top - 12 * mm, bottom + 12 * mm], "endRoom" : endRoom };
}

export enum SledWall
{
    annotation { "Name" : "Outer (the robot's side)" }
    OUTER,
    annotation { "Name" : "Inner (toward the middle)" }
    INNER
}

export enum SledType
{
    annotation { "Name" : "Battery (REV)" }
    BATTERY,
    annotation { "Name" : "Battery (Bioenno 12 V 6 Ah, BLF-1206A)" }
    BIOENNO_6AH,
    annotation { "Name" : "Power switch" }
    SWITCH,
    annotation { "Name" : "Control or Expansion Hub" }
    HUB,
    annotation { "Name" : "Servo Hub" }
    SERVO_HUB
}

// =====================================================================================
// Swervo hub hat: sits on the Control Hub (standing in the rear basket on its sled, lid in) and takes
// the motor, encoder and servo 0-2 plugs all at once. A printed L-shaped carrier holds the plugs (JST-VH
// motor, JST-PH encoder, servo 0-2) over the hub's ports; above it, beside the lid, the hat's PCB (see
// INTERFACE_BOARD.md) with the five RJ45 jacks along its top edge, under the basket's rim. The hub's
// corner bolt nearest the motor ports gets a 7 mm M3 standoff instead of its nylock, and an M3 x 16
// through the carrier's tab holds the hat down on it. Positions are from REV's STEP model of the Control
// Hub (REV-31-1595).
// =====================================================================================

// The Control Hub's ports, in its own coordinates (x across its 103 mm width, + toward the servo edge;
// y up from its back, lid top at 29.6; z along its 143 mm length, + toward the motor/encoder end).
const CH_PORTS = {
    "ledgeY" : 13.7 * millimeter,       // the case's ledge round the lid
    "lidY" : 29.6 * millimeter,
    "lidEdgeZ" : 50.5 * millimeter,     // the lid's chamfered edge, toward the motor end...
    "lidEdgeX" : 37 * millimeter,       // ...and toward the servo edge
    "servoRimY" : 16.2 * millimeter,    // the raised rim round the servo strip
    "motorXs" : [-15.98 * millimeter, -1.98 * millimeter, 12.02 * millimeter, 26.02 * millimeter],   // JST-VH, motor 0-3
    "motorZ" : 63.95 * millimeter, "motorW" : 7.9 * millimeter, "motorL" : 8.5 * millimeter,
    "encXs" : [-9.45 * millimeter, 4.55 * millimeter, 18.55 * millimeter, 32.55 * millimeter],       // JST-PH 4, encoder 0-3
    "encZ" : 58 * millimeter, "encW" : 4.5 * millimeter, "encL" : 9.9 * millimeter,
    "servoX" : 43 * millimeter,         // the servo strip (0.1"): servo k's three pins (GND, 5 V, signal) centre on...
    "servoZs" : [39.46 * millimeter, 29.3 * millimeter, 19.14 * millimeter],                          // ...these, for servos 0-2
    "xt30" : [-34.1 * millimeter, -23.9 * millimeter, 54 * millimeter],  // battery XT30s: keep clear (x from, x to, z from)
    "cornerBolt" : [44 * millimeter, 64 * millimeter],               // the flange hole nearest the motor ports
    "flangeY" : 9.7 * millimeter
};

const HUB_HAT = {
    "fit" : 0.6 * millimeter,           // carrier pockets: this much bigger all round than the hub's headers (the plugs are set in place on the hub)
    "carrierY0" : 16.8 * millimeter,    // carrier underside, clear of the servo strip's rim
    "pcbY" : 30 * millimeter,           // PCB underside, just over the lid
    "pcbZ0" : -32 * millimeter,         // PCB outline (hub coordinates)
    "pcbZ1" : 53 * millimeter,         // short of the battery XT30s and the motor plugs, so the PCB is a plain rectangle
    "pcbX0" : -48 * millimeter,
    "pcbX1" : 48 * millimeter,
    "jackZs" : [-24 * millimeter, -8 * millimeter, 8 * millimeter, 24 * millimeter, 40 * millimeter]   // RJ45s J1-J4 (modules), J5 (face)
};

annotation { "Feature Type Name" : "Swervo hub hat",
             "Feature Type Description" : "Plug carrier and PCB outline that sit on the Control Hub in the rear basket and take its motor, encoder and servo 0-2 plugs at once" }
export const swervoHubHat = defineFeature(function(context is Context, id is Id, params is map)
    precondition
    {
        annotation { "Name" : "On the back basket (unticked: at the origin)", "Default" : true }
        params.placed is boolean;
        annotation { "Name" : "Show the PCB, its jacks and the standoff (not printed)", "Default" : true }
        params.showContents is boolean;
    }
    {
        const mm = millimeter;
        const g = basketGeometry();
        const P = CH_PORTS;
        const H = HUB_HAT;
        // The hub on its sled (Swervo sled, Control or Expansion Hub, outer wall, from rail 1): its back
        // on the brackets, USB edge up, lid in. Hub (x, y, z) -> basket (xc + z, wall face + gap + bracket + y, zc - x).
        const xc = (g.railXs[0] + g.railXs[size(g.railXs) - 1]) / 2;
        const zc = g.floorTop + 0.2 * mm + 3 * mm + HUB.height / 2;
        const y0 = g.yOut + g.wall + SLED.wallGap + SLED.bracket;
        const hubBox = function(id2, x0, x1, hy0, hy1, z0, z1)
        {
            fCuboid(context, id2, { "corner1" : vector(xc + z0, y0 + hy0, zc - x1), "corner2" : vector(xc + z1, y0 + hy1, zc - x0) });
            return qCreatedBy(id2, EntityType.BODY);
        };
        // ---- carrier: an L beside the lid, over the motor/encoder end and down the servo strip to servo 2 ----
        const cy0 = H.carrierY0;
        const cy1 = P.lidY;
        const zIn = P.lidEdgeZ + 1 * mm;                     // clear of the lid
        const xIn = P.lidEdgeX + 0.5 * mm;
        const zOut = 71 * mm;
        const xOut = 48 * mm;
        const xMot0 = P.motorXs[0] - P.motorW / 2 - H.fit - 2.4 * mm;
        if (xMot0 < P.xt30[1] + 0.5 * mm)
            throw regenError("The hub hat's carrier runs into the battery XT30s.", []);
        const zServo0 = P.servoZs[2] - 3 * 2.54 * mm / 2 - H.fit - 3 * mm;
        const cornerZ = P.cornerBolt[1] - 6 * mm;            // the corner bolt's nylock / standoff stays clear
        const so = P.cornerBolt;
        var parts = [hubBox(id + "armMotors", xMot0, xIn, cy0, cy1, zIn, zOut),
                     hubBox(id + "armServos", xIn - 0.01 * mm, xOut, cy0, cy1, zServo0, cornerZ),
                     hubBox(id + "tab", xIn - 0.01 * mm, so[0] + 5 * mm, cy0, cy1, cornerZ - 0.01 * mm, so[1] + 5 * mm)];
        opBoolean(context, id + "join", { "tools" : qUnion(parts), "operationType" : BooleanOperationType.UNION });
        const carrier = parts[0];
        var cuts = [];
        for (var i = 0; i < 4; i += 1)
        {
            cuts = append(cuts, hubBox(id + ("motor" ~ toString(i)), P.motorXs[i] - P.motorW / 2 - H.fit, P.motorXs[i] + P.motorW / 2 + H.fit, cy0 - 1 * mm, cy1 + 1 * mm,
                    P.motorZ - P.motorL / 2 - H.fit, P.motorZ + P.motorL / 2 + H.fit));
            cuts = append(cuts, hubBox(id + ("enc" ~ toString(i)), P.encXs[i] - P.encW / 2 - H.fit, P.encXs[i] + P.encW / 2 + H.fit, cy0 - 1 * mm, cy1 + 1 * mm,
                    P.encZ - P.encL / 2 - H.fit, P.encZ + P.encL / 2 + H.fit));
        }
        for (var k = 0; k < 3; k += 1)
            cuts = append(cuts, hubBox(id + ("servo" ~ toString(k)), P.servoX - 2.54 * mm / 2 - H.fit, P.servoX + 2.54 * mm / 2 + H.fit, cy0 - 1 * mm, cy1 + 1 * mm,
                    P.servoZs[k] - 3 * 2.54 * mm / 2 - H.fit, P.servoZs[k] + 3 * 2.54 * mm / 2 + H.fit));
        // the tab's hole, over the corner bolt's standoff
        fCylinder(context, id + "tabHole", { "bottomCenter" : vector(xc + so[1], y0 + cy0 - 1 * mm, zc - so[0]), "topCenter" : vector(xc + so[1], y0 + cy1 + 1 * mm, zc - so[0]),
                "radius" : HOUSING_FIXED.clearanceHole / 2 });
        cuts = append(cuts, qCreatedBy(id + "tabHole", EntityType.BODY));
        // (the carrier is glued to the PCB's underside, which also holds the encoder and servo plugs' short leads)
        opBoolean(context, id + "cuts", { "tools" : qUnion(cuts), "targets" : carrier, "operationType" : BooleanOperationType.SUBTRACTION });
        setProperty(context, { "entities" : carrier, "propertyType" : PropertyType.NAME, "value" : "Hub hat carrier (print top down)" });
        if (params.showContents)
        {
            // PCB outline: a plain rectangle (the carrier is the L-shaped part, printed)
            const pcb = hubBox(id + "pcb", H.pcbX0, H.pcbX1, H.pcbY, H.pcbY + 1.6 * mm, H.pcbZ0, H.pcbZ1);
            if (H.pcbZ1 > P.xt30[2] - 1 * mm)
                throw regenError("The hub hat's PCB reaches over the battery XT30s.", []);
            setProperty(context, { "entities" : pcb, "propertyType" : PropertyType.NAME, "value" : "Hub hat PCB (outline, not printed)" });
            setProperty(context, { "entities" : pcb, "propertyType" : PropertyType.APPEARANCE, "value" : color(0.1, 0.5, 0.2) });
            for (var j = 0; j < size(H.jackZs); j += 1)
            {
                const jack = hubBox(id + ("jack" ~ toString(j)), H.pcbX0, H.pcbX0 + 21 * mm, H.pcbY + 1.6 * mm, H.pcbY + 1.6 * mm + 13.5 * mm,
                        H.jackZs[j] - 8 * mm, H.jackZs[j] + 8 * mm);
                setProperty(context, { "entities" : jack, "propertyType" : PropertyType.NAME, "value" : "RJ45 J" ~ toString(j + 1) ~ " (placeholder)" });
            }
            fCylinder(context, id + "standoff", { "bottomCenter" : vector(xc + so[1], y0 + P.flangeY, zc - so[0]), "topCenter" : vector(xc + so[1], y0 + cy0, zc - so[0]),
                    "radius" : 2.75 * mm });
            setProperty(context, { "entities" : qCreatedBy(id + "standoff", EntityType.BODY), "propertyType" : PropertyType.NAME, "value" : "M3 standoff, 7 mm, on the hub's corner bolt (placeholder)" });
        }
        placeCopies(context, id, params.placed ? [basketPlacement(BasketPosition.BACK)] : []);
    });

/**
 * The Maurice (after Maurice Donatello Grassley, "Mo D Grass", the mothballed lawn-mowing robot it borrows
 * from): one printed tub in place of all four baskets, for an H2D-size bed. One basket to rule them all.
 * Its front is the face basket itself (built by basketBody, so the face is the same as ever), moved in by
 * faceInset so the whole part fits the bed, and joined to a plus-shaped tub: the middle square (inside the
 * modules' corners) with arms into the left and right bays out to size / 2 from the middle and into the back
 * bay out to backReach. It hangs on the INNER dovetail of every module face it meets (8 tails: the face
 * basket's own outer ones would be outside the part, so it gets none of its own). One rigid part holding two perpendicular faces of each module is
 * plenty.
 * It's a shallow tray (MAURICE.depth below the rim, just below the dovetails); the face part keeps its full depth.
 * The sides reach no further than the back, and the side walls bow in a little (MAURICE.bow).
 *   - Front left (under the lid): the REV battery lying flat in a pocket, reached through a door in the bowed
 *     left wall: printed in place, on a vertical hinge, with a snap latch. Quick swaps, and the lid stays on.
 *   - Back (under the lid): the Control Hub lying flat, plugs up, USB edge toward the front, bolted down.
 *   - Front right (under the lid): the Servo Hub lying flat, plugs up, bolted down.
 *   - Right arm: the REV switch in a small panel at the rim.
 *   - Every dovetail has its M3, and keyRoom clear in front of its head (and open above) for a hex key.
 *   - Front wall: a hole for the face's patch cable into the face basket's keystone.
 * Needs the modules with Custom wiring unticked (their connector blocks would sit inside it). Breaks P2 (a
 * 256 mm bed) on purpose. Prints floor down as built. "Rim band only" prints just the top 15 mm, to check all
 * six slots line up before the big print; "Shrink compensation" scales the whole part.
 */
// Sized for an H2D in single-nozzle mode (325 x 320 mm): 310 across, and 140.5 + (200 - 20) = 320.5 front to back.
// (faceInset can't go past about 20: the face basket's inner wall would reach the middle square.)
const MAURICE = { "size" : 281 * millimeter, "backReach" : 140.5 * millimeter,   // across (X; the sides reach as far as the back); the back arm's reach
                  "faceInset" : 20 * millimeter,                                  // the face basket, moved in from the robot's front edge
                  "wall" : 3 * millimeter, "floor" : 4 * millimeter, "cornerGap" : 2 * millimeter,
                  "stopHeight" : 30 * millimeter, "strapWidth" : 22 * millimeter, "strapSlot" : 4 * millimeter,   // the battery strap, and its floor slots across
                  "panelRibs" : [-6.5 * millimeter, 6.5 * millimeter], // the switch panel's two ribs (y): right under the hole's long edges
                  "ribThick" : 2 * millimeter,
                  "bow" : 20 * millimeter,             // the side walls bow in this much at their middles (a gentler shape than a box)
                  "bowBack" : 15 * millimeter,         // ... and the back wall (the Control Hub sits just in front of it)
                  "depth" : 65 * millimeter,           // a shallow tray: rim down to the underside of its floor (it reaches below the dovetails)
                  "pocketWall" : 15 * millimeter,      // the battery pocket's walls, above the floor
                  "doorGap" : 0.4 * millimeter,        // the battery door's print-in-place clearance (hinge, edges, latch)
                  "knuckle" : 3.5 * millimeter,        // ... its hinge knuckles' radius, and the pin's
                  "pin" : 1.6 * millimeter,
                  "faceGap" : 0.5 * millimeter,        // between the tray's front wall and the face (a part of its own)
                  "holdReach" : 10 * millimeter, "holdLength" : 15 * millimeter,   // tabs over the battery's far end (see below)
                  "floorNodeGap" : 45 * millimeter, "floorBar" : 3 * millimeter,   // the floor's a truss: outline nodes at least this apart, and its bars
                  "lidScrew" : 8 * millimeter,         // the lid's M3 countersunk screws (3 mm of lid, then into a 5.7 mm insert)...
                  "lidBlock" : 7 * millimeter,         // ...in blocks inside the rim this deep from the wall (9 mm wide, 45 degrees under)
                  "wireNotch" : 20 * millimeter,       // the notches for each module's wires (wide, and deep from the rim)...
                  "wireThroat" : 5 * millimeter,       // ...narrowing to this at the rim, so the cables stay in with the lid off
                  "lip" : 6 * millimeter, "lipThick" : 2 * millimeter, // a rib on the floor inside the door: the battery stays put if the door opens
                  "keyRoom" : 25 * millimeter };       // clear in front of each dovetail screw's head, for a hex key's short arm
const MAURICE_SHRINK_BOUNDS = { (unitless) : [-2, 0, 2] } as RealBoundSpec;
const FACE_RAISE_BOUNDS = { (millimeter) : [0, 30, 80] } as LengthBoundSpec;

/** A prism: a closed polygon of (x, y) points (absolute), from z0 up to z1. */
function prismXY(context is Context, id is Id, z0 is ValueWithUnits, z1 is ValueWithUnits, pts is array) returns Query
{
    const sketchId = id + "sketch";
    const sketch = newSketchOnPlane(context, sketchId, { "sketchPlane" : plane(vector(0 * meter, 0 * meter, z0), vector(0, 0, 1), vector(1, 0, 0)) });
    skPolyline(sketch, "outline", { "points" : pts });
    skSolve(sketch);
    opExtrude(context, id + "extrude", { "entities" : qSketchRegion(sketchId), "direction" : vector(0, 0, 1),
            "endBound" : BoundingType.BLIND, "endDepth" : z1 - z0 });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(sketchId, EntityType.BODY) });
    return qCreatedBy(id + "extrude", EntityType.BODY);
}

annotation { "Feature Type Name" : "Swervo Maurice",
             "Feature Type Description" : "One printed tub in place of all four baskets: the face, lead-acid batteries, Control Hub, Servo Hub, power panel (outreach only, H2D-size bed)" }
export const swervoMaurice = defineFeature(function(context is Context, id is Id, params is map)
    precondition
    {
        annotation { "Name" : "Dovetail clearance (each side)" }
        isLength(params.dovetailFit, DOVETAIL_FIT_BOUNDS);
        annotation { "Name" : "Include COTS parts (screws, the face's hardware)", "Default" : true }
        params.includeCots is boolean;
        annotation { "Name" : "Face raised above the modules (eyes, brows and the face part's rim go up with it)" }
        isLength(params.faceRaise, FACE_RAISE_BOUNDS);
        annotation { "Name" : "Geared eyes (one MG90 turns both eyes a full turn)", "Default" : true }
        params.gearedEyes is boolean;
        annotation { "Name" : "Lid over the middle (prints top down; branding in a second filament)", "Default" : true }
        params.lid is boolean;
        if (params.lid)
        {
            annotation { "Name" : "Branding on the lid, first line", "Default" : "Onervine" }
            params.brandLine1 is string;
            annotation { "Name" : "... second line", "Default" : "Ventures" }
            params.brandLine2 is string;
            annotation { "Name" : "Onervine logo (an I through a gear O) above it", "Default" : true }
            params.brandLogo is boolean;
        }
        annotation { "Name" : "Shrink compensation (%; scales the whole part)" }
        isReal(params.shrinkPercent, MAURICE_SHRINK_BOUNDS);
        annotation { "Name" : "Rim band only (the top 15 mm: a quick print to check the slots line up)", "Default" : false }
        params.rimBandOnly is boolean;
        annotation { "Name" : "Show what it holds (not printed)", "Default" : false }
        params.showContents is boolean;
    }
    {
        const mm = millimeter;
        const g = basketGeometry();
        const M = MAURICE;
        const R = BATTERY;                                                 // the REV battery
        const W = M.wall;
        const top = g.top;
        const bottom = top - M.depth;
        if (bottom > top - FRAME.tailTopBelowPlate - FRAME.tailLength - 3 * mm)
            throw regenError("MAURICE.depth is too shallow to reach below the dovetails.", []);
        const floorTop = bottom + M.floor;
        const E = M.size / 2;                                              // side arms' reach from the middle
        const Eb = M.backReach;                                            // the back arm's
        const a = g.xB - g.xMid;                                           // arms' half-width (between the modules' blocks)
        const cHalf = FRAME.robotSize / 2 - HOUSING_FIXED.outerEdge - HOUSING_FIXED.innerEdge - M.cornerGap;   // middle square
        const faceWall = FRAME.robotSize / 2 - FRAME.basketWidth - M.faceInset;     // the back of the face's inner wall
        const front = faceWall - M.faceGap;                                          // the tray's front, just behind it
        if (front < cHalf + 1 * mm)
            throw regenError("MAURICE.faceInset is too big: the face basket would reach into the middle square.", []);
        const innerTail = FRAME.robotSize / 2 - HOUSING_FIXED.outerEdge - (2 * (-HOUSING_FIXED.outerEdge + FRAME.basketWidth / 2) - FRAME.outerTailU);
        for (var reach in [E, Eb])
        {
            if (reach < innerTail + FRAME.tailFlare / 2 + 2.5 * mm + M.wall + 1 * mm || reach > FRAME.robotSize / 2 - 5 * mm)
                throw regenError("The Maurice's arms must reach past the inner dovetails and stay inside the robot.", []);
        }
        // The side and back walls bow in by M.bow (M.bowBack) at their middles, and run straight at the arms' ends,
        // where the dovetails are: through each dovetail screw's head and the key room in front of it, so the screw
        // goes in and a hex key turns it along its own axis. The bow meets the straight smoothly ((1 - t^2)^2).
        const flatFrom = a - (FRAME.tailDepth + params.dovetailFit + FRAME.slotBacking) - M.keyRoom;
        if (flatFrom < 30 * mm)
            throw regenError("MAURICE.keyRoom leaves too little of the walls to bow in.", []);
        const bump = function(t) { return abs(t) >= 1 ? 0 : (1 - t * t) * (1 - t * t); };
        const bowAt = function(y) { return M.bow * bump(y / flatFrom); };
        const bowBackAt = function(x) { return M.bowBack * bump(x / flatFrom); };
        const plus = function(d)
        {
            var right = [];
            var left = [];
            var back = [];
            for (var k = 0; k <= 24; k += 1)
            {
                const y = (a - d) * (k / 12 - 1);
                right = append(right, vector(E - d - bowAt(y), y));
                left = append(left, vector(-(E - d - bowAt(-y)), -y));
                back = append(back, vector(y, -(Eb - d - bowBackAt(y))));
            }
            return concatenateArrays([back, [vector(a - d, -cHalf + d), vector(cHalf - d, -cHalf + d),
                    vector(cHalf - d, -a + d)], right, [vector(cHalf - d, a - d),
                    vector(cHalf - d, cHalf - d), vector(a - d, cHalf - d), vector(a - d, front - d), vector(-a + d, front - d),
                    vector(-a + d, cHalf - d), vector(-cHalf + d, cHalf - d), vector(-cHalf + d, a - d)], left, [vector(-cHalf + d, -a + d),
                    vector(-cHalf + d, -cHalf + d), vector(-a + d, -cHalf + d), back[0]]]);
        };
        // The shell first (outer prism less the cavity), so the parts inside (dovetail bosses, stops, walls, the power
        // panel) are added to it afterwards and the cavity can't cut them away.
        const shell = prismXY(context, id + "body", bottom, top, plus(0 * mm));
        const cavity = prismXY(context, id + "cavity", floorTop, top + 1 * mm, plus(W));
        var adds = [];
        var cuts = [];
        var floorKeep = [];                                              // floor kept solid round these (the hubs' nylocks)

        // ---- The six dovetails: built as a basket's would be (in a bay's frame), then moved into place ----
        const c = params.dovetailFit;
        const endThick = FRAME.tailDepth + c + FRAME.slotBacking;
        const boss = FRAME.tailFlare / 2 + c + 2.5 * mm;
        const u = 2 * (-HOUSING_FIXED.outerEdge + FRAME.basketWidth / 2) - FRAME.outerTailU;   // the inner tails
        const tailTop = top - FRAME.tailTopBelowPlate;
        var slotTools = [];
        var bossTools = [];
        var frontSlots = [];
        var frontBosses = [];
        for (var pos in [BasketPosition.BACK, BasketPosition.LEFT, BasketPosition.RIGHT, BasketPosition.FRONT])
        {
            const T = basketPlacement(pos);
            const ptag = pos == BasketPosition.BACK ? "B" : (pos == BasketPosition.LEFT ? "L" : (pos == BasketPosition.RIGHT ? "R" : "F"));
            for (var e in [0, 1])
            {
                const tag = ptag ~ toString(e);
                const n = e == 0 ? vector(1, 0, 0) : vector(-1, 0, 0);
                const xf = e == 0 ? g.xA : g.xB;
                const x0 = e == 0 ? g.xA : g.xB - endThick;
                // (out to the outer wall, so there's no gap beside it; trimmed to the outline when it's all joined)
                // (not at the front: the face part fills that bay, and its end walls already reach the face)
                const reachOut = (FRAME.robotSize / 2 - HOUSING_FIXED.outerEdge) - (pos == BasketPosition.BACK ? Eb : E) - 1 * mm;   // just into the outer wall
                fCuboid(context, id + ("boss" ~ tag), { "corner1" : vector(x0, pos == BasketPosition.FRONT ? u - boss : reachOut, bottom),
                        "corner2" : vector(x0 + endThick, u + boss, top) });
                opTransform(context, id + ("bossMove" ~ tag), { "bodies" : qCreatedBy(id + ("boss" ~ tag), EntityType.BODY), "transform" : T });
                if (pos == BasketPosition.FRONT)                                   // (the front bay's are the face's)
                    frontBosses = append(frontBosses, qCreatedBy(id + ("boss" ~ tag), EntityType.BODY));
                else
                    bossTools = append(bossTools, qCreatedBy(id + ("boss" ~ tag), EntityType.BODY));
                var these = [dovetailSolid(context, id + ("slot" ~ tag), vector(xf, u, bottom - 1 * mm), n, c, 2 * mm, tailTop + c),
                        dovetailSolid(context, id + ("leadIn" ~ tag), vector(xf, u, bottom - 1 * mm), n, c + 1 * mm, 2 * mm, tailTop - FRAME.tailLength - 1 * mm)];
                fCylinder(context, id + ("bolt" ~ tag), { "bottomCenter" : vector(xf - n[0] * 1 * mm, u, HOUSING_FIXED.topPlateZ - FRAME.screwDrop),
                        "topCenter" : vector(xf + n[0] * (endThick + 1 * mm), u, HOUSING_FIXED.topPlateZ - FRAME.screwDrop), "radius" : HOUSING_FIXED.clearanceHole / 2 });
                these = append(these, qCreatedBy(id + ("bolt" ~ tag), EntityType.BODY));
                opTransform(context, id + ("slotMove" ~ tag), { "bodies" : qUnion(these), "transform" : T });
                if (pos == BasketPosition.FRONT)
                    frontSlots = concatenateArrays([frontSlots, these]);
                else
                    slotTools = concatenateArrays([slotTools, these]);
                // its M3 x 10: head on the boss's inside, through the backing into the tail's insert (as the baskets')
                if (params.includeCots && !params.rimBandOnly)
                {
                    cotsScrew(context, id + ("frameScrew" ~ tag), vector(xf + n[0] * endThick, u, HOUSING_FIXED.topPlateZ - FRAME.screwDrop), -n, 10 * mm);
                    opTransform(context, id + ("frameScrewMove" ~ tag), { "bodies" : qCreatedBy(id + ("frameScrew" ~ tag), EntityType.BODY), "transform" : T });
                }
            }
        }
        adds = concatenateArrays([adds, bossTools]);

        // ---- Control Hub: flat at the back of the middle (into the back arm, just in front of the back dovetails' bosses),
        // plugs up, USB edge toward the front; 4 M3s down through its mounting holes and the floor to nylocks underneath ----
        const hx0 = -HUB.length / 2;
        const hx1 = HUB.length / 2;
        const hy0 = max(-(FRAME.robotSize / 2 - HOUSING_FIXED.outerEdge - u) + boss + 0.5 * mm,   // in front of the back bosses...
                -(Eb - W - M.bowBack) + 1 * mm);                                                         // ...and the bowed back wall
        const hy1 = hy0 + HUB.height;
        if (hx1 > a - W - 1 * mm || floorTop + HUB.thick + 20 * mm > top)
            throw regenError("The Control Hub doesn't fit the middle.", []);
        for (var hx in [-HUB.holeAlong / 2, HUB.holeAlong / 2])
        {
            for (var hy in [(hy0 + hy1) / 2 - HUB.holeAcross / 2, (hy0 + hy1) / 2 + HUB.holeAcross / 2])
            {
                const hid = id + ("hubHole" ~ toString(size(cuts)));
                fCylinder(context, hid, { "bottomCenter" : vector(hx, hy, bottom - 1 * mm), "topCenter" : vector(hx, hy, floorTop + 1 * mm), "radius" : HOUSING_FIXED.clearanceHole / 2 });
                cuts = append(cuts, qCreatedBy(hid, EntityType.BODY));
                floorKeep = append(floorKeep, vector(hx, hy));
            }
        }
        setVariable(context, "swervo_mauriceHubScrew", screwSizeUp(HUB.flange + M.floor + 4 * mm + 0.5 * mm));

        // ---- The REV battery: flat in a pocket at the front left, long side along X, its far end at the bowed left wall,
        // where a door lets it slide out (see the door below); a finger scoop in the floor at the door ----
        const by0 = hy1 + W + 1 * mm;                                       // its pocket's back wall is just in front of the hub
        const by1 = by0 + R.height + 1 * mm;
        const xLip = -(E - W - M.bow);                                      // the lip inside the door: from the wall's inside where it bows in most
        const bx0 = xLip + M.lipThick + 0.5 * mm;                           // ... and the battery just inside the lip
        const bx1 = bx0 + R.length + 1 * mm;
        if (by1 + W > front - W - 1 * mm)
            throw regenError("The battery doesn't fit in front of the Control Hub.", []);
        const gD = M.doorGap;
        const xIn = function(y) { return -(E - W - bowAt(y)); };            // the left wall's inside face
        const xDoorIn = function(y) { return -(E - (W - gD) - bowAt(y)); }; // the door's inside face
        const keeperX = xDoorIn(by1 - 6 * mm);                              // the latch is at the door's free end (see below)
        const xBack = -(E - W / 2 - bowAt(by0 - W / 2));
        const pocketPts = [vector(xBack, by0 - W), vector(bx1 + W, by0 - W), vector(bx1 + W, by1 + W), vector(keeperX + 9 * mm, by1 + W),
                vector(keeperX + 9 * mm, by1), vector(bx1, by1), vector(bx1, by0), vector(xBack, by0), vector(xBack, by0 - W)];
        adds = append(adds, prismXY(context, id + "pocket", floorTop - 0.01 * mm, floorTop + M.pocketWall, pocketPts));
        const byc = (by0 + by1) / 2;
        // hold-downs: tabs reaching M.holdReach over the battery's top from the pocket's walls at its far end (back, front and
        // the end wall), so it can't bounce out. Undersides 1 mm over the battery at the wall, rising at OVERHANG (no
        // supports); only at the far end, so the door end still tips up over the lip to come out
        const hz0 = floorTop + R.thick + 1 * mm;
        const hzTip = hz0 + M.holdReach * tan(OVERHANG);
        const hzTop = hzTip + 2 * mm;
        const hzLow = floorTop + M.pocketWall - 1 * mm;
        const hL = M.holdReach;
        adds = append(adds, prismYZ(context, id + "holdBack", bx1 - M.holdLength, bx1, [vector(by0 - W, hzLow), vector(by0, hzLow), vector(by0, hz0),
                vector(by0 + hL, hzTip), vector(by0 + hL, hzTop), vector(by0 - W, hzTop), vector(by0 - W, hzLow)]));
        adds = append(adds, prismYZ(context, id + "holdFront", bx1 - M.holdLength, bx1, [vector(by1 + W, hzLow), vector(by1 + W, hzTop), vector(by1 - hL, hzTop),
                vector(by1 - hL, hzTip), vector(by1, hz0), vector(by1, hzLow), vector(by1 + W, hzLow)]));
        adds = append(adds, prismXZ(context, id + "holdEnd", byc - M.holdLength, byc + M.holdLength, [vector(bx1 + W, hzLow), vector(bx1 + W, hzTop),
                vector(bx1 - hL, hzTop), vector(bx1 - hL, hzTip), vector(bx1, hz0), vector(bx1, hzLow), vector(bx1 + W, hzLow)]));
        // a hook-and-loop cinch, just in case: across the battery, over its top and the pocket's walls, down through a floor
        // slot outside each long wall and round under the floor; toward the door, where the Control Hub isn't behind the pocket
        const sHalf = M.strapWidth / 2 + 1 * mm;
        const sxc = (bx0 + hx0) / 2;                                        // between the door end and the hub's end
        if (sxc - sHalf < bx0 + 5 * mm || sxc + sHalf > hx0 - 2 * mm)
            throw regenError("No room for the battery strap beside the Control Hub.", []);
        fCuboid(context, id + "strapSlotBack", { "corner1" : vector(sxc - sHalf, by0 - W - 0.5 * mm - M.strapSlot, bottom - 1 * mm),
                "corner2" : vector(sxc + sHalf, by0 - W - 0.5 * mm, floorTop + 1 * mm) });
        fCuboid(context, id + "strapSlotFront", { "corner1" : vector(sxc - sHalf, by1 + W + 0.5 * mm, bottom - 1 * mm),
                "corner2" : vector(sxc + sHalf, by1 + W + 0.5 * mm + M.strapSlot, floorTop + 1 * mm) });
        cuts = concatenateArrays([cuts, [qCreatedBy(id + "strapSlotBack", EntityType.BODY), qCreatedBy(id + "strapSlotFront", EntityType.BODY)]]);
        if (by1 + W + 0.5 * mm + M.strapSlot > front - W - 1 * mm)
            throw regenError("No room for the battery strap's front slot.", []);
        if (hzTop > top - 3 * mm)
            throw regenError("The battery's hold-downs reach the rim.", []);
        fCuboid(context, id + "scoop", { "corner1" : vector(xIn(byc) - 1 * mm, byc - 15 * mm, floorTop - 2.5 * mm), "corner2" : vector(xIn(byc) + 20 * mm, byc + 15 * mm, floorTop + 1 * mm) });
        cuts = append(cuts, qCreatedBy(id + "scoop", EntityType.BODY));
        // the lip: in two, with a gap for fingers over the scoop; it stops short of the latch keeper's swing at the front
        // (the hinge's clearance notches its back end)
        for (var li = 0; li < 2; li += 1)
        {
            const ly0 = li == 0 ? by0 : byc + 15 * mm;
            const ly1 = li == 0 ? byc - 15 * mm : by1 - 14 * mm;
            const lid = id + ("batteryLip" ~ toString(li));
            fCuboid(context, lid, { "corner1" : vector(xLip - W, ly0, floorTop - 0.01 * mm), "corner2" : vector(xLip + M.lipThick, ly1, floorTop + M.lip) });
            adds = append(adds, qCreatedBy(lid, EntityType.BODY));
        }

        // ---- Servo Hub: flat at the front right (under the lid), plugs up; 4 M3s down through the floor to nylocks ----
        const sx0 = bx1 + W + 25 * mm;                                       // clear of the battery pocket, with room for the hubs' wires
        const sx1 = sx0 + SERVO_HUB.height;
        const sy0 = by0;
        const sy1 = sy0 + SERVO_HUB.length;
        if (sx1 > cHalf - W - 1 * mm || sy1 > front - W - 1 * mm)
            throw regenError("The Servo Hub doesn't fit at the front right.", []);
        for (var hx in [(sx0 + sx1) / 2 - SERVO_HUB.holeAcross / 2, (sx0 + sx1) / 2 + SERVO_HUB.holeAcross / 2])
        {
            for (var hy in [(sy0 + sy1) / 2 - SERVO_HUB.holeAlong / 2, (sy0 + sy1) / 2 + SERVO_HUB.holeAlong / 2])
            {
                const hid = id + ("servoHubHole" ~ toString(size(cuts)));
                fCylinder(context, hid, { "bottomCenter" : vector(hx, hy, bottom - 1 * mm), "topCenter" : vector(hx, hy, floorTop + 1 * mm), "radius" : HOUSING_FIXED.clearanceHole / 2 });
                cuts = append(cuts, qCreatedBy(hid, EntityType.BODY));
                floorKeep = append(floorKeep, vector(hx, hy));
            }
        }
        setVariable(context, "swervo_mauriceServoHubScrew", screwSizeUp(SERVO_HUB.flange + M.floor + 4 * mm + 0.5 * mm));

        // ---- The REV switch: a small panel at the rim of the right arm, rocker up; it snaps into the panel. The panel's no wider
        // than its two ribs, which stand right under the hole's long edges (the body drops between them), so nothing sticks out
        // flat beside the hole: only the hole's ends are bridged, 11 mm between the ribs. No supports. ----
        const ribs = M.panelRibs;
        if (ribs[1] - M.ribThick / 2 < SWITCH.cutShort / 2 + 0.2 * mm || ribs[1] + M.ribThick / 2 < SWITCH.bezelShort / 2 + 0.5 * mm)
            throw regenError("The switch panel's ribs must stand just outside the hole, and the panel cover the bezel.", []);
        const px0 = min(cHalf - 3 * mm, E - W - M.bow + 0.5 * mm - SWITCH.cutLong - 6 * mm);   // (the lid rests on its inner end)
        const px1 = E - W - M.bow + 0.5 * mm;                               // into the bowed wall at its middle
        if (px1 - px0 < SWITCH.cutLong + 4 * mm)
            throw regenError("The switch panel is too short for the switch.", []);
        fCuboid(context, id + "panel", { "corner1" : vector(px0, ribs[0] - M.ribThick / 2, top - SWITCH.panel), "corner2" : vector(px1 + 5 * mm, ribs[1] + M.ribThick / 2, top) });
        adds = append(adds, qCreatedBy(id + "panel", EntityType.BODY));
        for (var ri = 0; ri < size(ribs); ri += 1)
        {
            const rid = id + ("rib" ~ toString(ri));
            fCuboid(context, rid, { "corner1" : vector(px0, ribs[ri] - M.ribThick / 2, floorTop - 0.01 * mm), "corner2" : vector(px1 + 5 * mm, ribs[ri] + M.ribThick / 2, top) });
            adds = append(adds, qCreatedBy(rid, EntityType.BODY));
            // a wire way through each rib, low down
            fCuboid(context, rid + "wires", { "corner1" : vector(px0 + 4 * mm, ribs[ri] - M.ribThick, floorTop + 3 * mm), "corner2" : vector(px1 - 4 * mm, ribs[ri] + M.ribThick, floorTop + 15 * mm) });
            cuts = append(cuts, qCreatedBy(rid + "wires", EntityType.BODY));
        }
        const pxc = (px0 + px1) / 2;
        fCuboid(context, id + "switchHole", { "corner1" : vector(pxc - SWITCH.cutLong / 2, -SWITCH.cutShort / 2, top - SWITCH.panel - 1 * mm),
                "corner2" : vector(pxc + SWITCH.cutLong / 2, SWITCH.cutShort / 2, top + 1 * mm) });
        cuts = append(cuts, qCreatedBy(id + "switchHole", EntityType.BODY));
        if (top - SWITCH.panel - SWITCH.bodyDepth < floorTop + 1 * mm)
            throw regenError("The switch's body doesn't fit under its panel.", []);

        // ---- Front wall: with geared eyes, the webcam's way in (from the middle, through the face part's inner
        // wall too); otherwise a hole for the face's patch cable in front of the face part's keystone ----
        const faceT = basketPlacement(BasketPosition.FRONT) * transform(vector(0 * mm, M.faceInset, 0 * mm));
        // (with geared eyes the webcam's way in, through the face part's inner wall, opens under this tray)
        if (!params.gearedEyes)
        {
            const kp = faceT * vector(g.accessoryXs[1], g.yIn, 0 * mm);
            fCuboid(context, id + "faceCable", { "corner1" : vector(kp[0] - 12 * mm, front - W - 1 * mm, FRAME.faceKeystoneZ - 4 * mm),
                    "corner2" : vector(kp[0] + 12 * mm, front + 1 * mm, FRAME.faceKeystoneZ + MODULE_PORT.keystoneH + 4 * mm) });
            cuts = append(cuts, qCreatedBy(id + "faceCable", EntityType.BODY));
        }

        // ---- Basic wiring: a notch from the rim in each side arm's end wall, next to the middle square's corner, for each
        // module's wires (the lid closes it over). Clear of the dovetail's boss further out. It narrows at 45 degrees to a throat
        // at the rim: press each cable in by its middle (the plugs needn't go through) and they stay put with the lid off ----
        const tailX = FRAME.robotSize / 2 - HOUSING_FIXED.outerEdge - u;   // the inner tails' line, across the side arms
        const nx0 = cHalf + 1 * mm;
        const nx1 = nx0 + M.wireNotch;
        if (nx1 > tailX - boss - 1 * mm)
            throw regenError("The module wire notches run into the dovetail bosses.", []);
        if (top - 4 * mm - (M.wireNotch - M.wireThroat) / 2 < top - M.wireNotch + 5 * mm)
            throw regenError("The module wire notches leave too little room under their throats.", []);
        for (var sx in [-1, 1])
        {
            for (var sy in [-1, 1])
            {
                const nid = id + ("wireNotch" ~ (sx > 0 ? "R" : "L") ~ (sy > 0 ? "F" : "B"));
                const xc = sx * (nx0 + nx1) / 2;
                const hw = M.wireNotch / 2;
                const ht = M.wireThroat / 2;
                const zSlope = top - 4 * mm - (hw - ht);                     // the throat's 4 mm deep; the slopes at 45 degrees below it
                const ny0 = sy > 0 ? a - W - 1 * mm : -(a + 1 * mm);
                cuts = append(cuts, prismXZ(context, nid, ny0, ny0 + W + 2 * mm, [vector(xc - hw, top - M.wireNotch), vector(xc + hw, top - M.wireNotch),
                        vector(xc + hw, zSlope), vector(xc + ht, zSlope + (hw - ht)), vector(xc + ht, top + 1 * mm), vector(xc - ht, top + 1 * mm),
                        vector(xc - ht, zSlope + (hw - ht)), vector(xc - hw, zSlope), vector(xc - hw, top - M.wireNotch)]));
            }
        }

        // ---- The lid's screws: M3 countersunk into heat-set inserts in blocks inside the rim (a blind joint: inserts, Loctite),
        // so lid and tray make a closed box, stiff against twisting. Two on the back wall, two on the right, one on the left
        // (the door's the rest of it), two on the front: clear of the door, the switch, the wire notches and the dovetail
        // screws' key room. Each block's underside slopes at 45 degrees into the wall (no supports) ----
        var lidScrews = [];                                                  // [the wall's inside, the way in, which wall]
        for (var sx in [-1, 1])
        {
            lidScrews = append(lidScrews, [vector(sx * 35 * mm, -(Eb - W - bowBackAt(sx * 35 * mm))), vector(0, 1), "B"]);
            lidScrews = append(lidScrews, [vector(sx * 65 * mm, front - W), vector(0, -1), "F"]);
            lidScrews = append(lidScrews, [vector(E - W - bowAt(sx * 35 * mm), sx * 35 * mm), vector(-1, 0), "R"]);
        }
        lidScrews = append(lidScrews, [vector(-(E - W - bowAt(-35 * mm)), -35 * mm), vector(1, 0), "L"]);
        if (-35 * mm + 4.5 * mm > by0 - 5 * mm)
            throw regenError("A lid screw block runs into the battery door.", []);
        const lbD = M.lidBlock;
        const lbH = 8 * mm;                                                  // its inner face's height under the rim: the slope stays 2 mm under
                                                                             // the insert's hole (touching it made a non-manifold cut)
        var lidHoles = [];
        for (var li = 0; li < size(lidScrews); li += 1)
        {
            const lc = lidScrews[li][0];
            const ln = lidScrews[li][1];
            const lw = lidScrews[li][2];
            const lbid = id + ("lidBlock" ~ toString(li));
            // in plan: from its straight inner edge back to the middle of the wall, following the wall's bow (so it neither pokes
            // out of the wall nor leaves a gap); then cut to a 45 degree underside
            const tan = vector(-ln[1], ln[0]);
            var plan = [];
            for (var k = 0; k <= 6; k += 1)
            {
                const q = lc + tan * (-4.5 + k * 1.5) * mm;                 // along the wall, then onto its middle
                plan = append(plan, lw == "B" ? vector(q[0], -(Eb - W / 2 - bowBackAt(q[0]))) :
                        (lw == "F" ? vector(q[0], front - W / 2) :
                        (lw == "R" ? vector(E - W / 2 - bowAt(q[1]), q[1]) : vector(-(E - W / 2 - bowAt(q[1])), q[1]))));
            }
            const inner = lc + vector(ln[0], ln[1]) * lbD;
            plan = concatenateArrays([plan, [inner + tan * 4.5 * mm, inner - tan * 4.5 * mm, plan[0]]]);
            const blockPlan = prismXY(context, lbid + "plan", top - lbH - lbD - 10 * mm, top, plan);   // (the slope cuts its bottom off)
            const lbOut = W + 5 * mm;
            var slope;
            if (ln[0] != 0)
            {
                const xi = lc[0] + ln[0] * (lbD + 1 * mm);
                const xo = lc[0] - ln[0] * lbOut;
                slope = prismXZ(context, lbid + "slope", lc[1] - 6 * mm, lc[1] + 6 * mm, [vector(xi, top + 1 * mm), vector(xo, top + 1 * mm),
                        vector(xo, top - lbH - lbD - lbOut), vector(xi, top - lbH + 1 * mm), vector(xi, top + 1 * mm)]);
            }
            else
            {
                const yi = lc[1] + ln[1] * (lbD + 1 * mm);
                const yo = lc[1] - ln[1] * lbOut;
                slope = prismYZ(context, lbid + "slope", lc[0] - 6 * mm, lc[0] + 6 * mm, [vector(yi, top + 1 * mm), vector(yo, top + 1 * mm),
                        vector(yo, top - lbH - lbD - lbOut), vector(yi, top - lbH + 1 * mm), vector(yi, top + 1 * mm)]);
            }
            opBoolean(context, lbid + "cut", { "tools" : qUnion([blockPlan, slope]), "operationType" : BooleanOperationType.INTERSECTION });
            adds = append(adds, qUnion([blockPlan, slope, qCreatedBy(lbid + "cut", EntityType.BODY)]));
            const hc = lc + vector(ln[0], ln[1]) * (lbD / 2 + 0.5 * mm);
            lidHoles = append(lidHoles, hc);
            fCylinder(context, id + ("lidInsert" ~ toString(li)), { "bottomCenter" : vector(hc[0], hc[1], top - HOUSING_FIXED.insertDepth),
                    "topCenter" : vector(hc[0], hc[1], top + 1 * mm), "radius" : HOUSING_FIXED.insertHole / 2 });
            cuts = append(cuts, qCreatedBy(id + ("lidInsert" ~ toString(li)), EntityType.BODY));
        }
        setVariable(context, "swervo_mauriceLidScrew", M.lidScrew);

        // ---- Put it together: hollow the shell, then add the parts inside, then the holes ----
        opBoolean(context, id + "hollow", { "tools" : cavity, "targets" : shell, "operationType" : BooleanOperationType.SUBTRACTION });
        adds = concatenateArrays([[shell], adds]);
        opBoolean(context, id + "join", { "tools" : qUnion(adds), "operationType" : BooleanOperationType.UNION });
        const maurice = qUnion(adds);
        const big = FRAME.robotSize;
        const outside = prismXY(context, id + "outside", bottom - 1 * mm, top + 1 * mm, [vector(-big, -big), vector(big, -big),
                vector(big, big), vector(-big, big), vector(-big, -big)]);
        const inside = prismXY(context, id + "outline", bottom - 2 * mm, top + 2 * mm, plus(0 * mm));
        opBoolean(context, id + "outsideOnly", { "tools" : inside, "targets" : outside, "operationType" : BooleanOperationType.SUBTRACTION });
        opBoolean(context, id + "trim", { "tools" : outside, "targets" : maurice, "operationType" : BooleanOperationType.SUBTRACTION });
        opBoolean(context, id + "cut", { "tools" : qUnion(cuts), "targets" : maurice,
                "operationType" : BooleanOperationType.SUBTRACTION });

        // ---- The battery door: a piece of the bowed left wall, printed in place in its opening, on a vertical hinge at the
        // back (knuckles on a pin, 0.4 mm clear) and a snap latch at the front: a post rising from the floor with a barb that
        // an arrow-headed keeper on the door's inside clicks past. It opens outward; the battery slides out through it. The
        // opening's top is a gable at OVERHANG (no bridge for the door to fuse to); the door and its knuckles stand on the bed.
        const yo0 = by0;
        const yo1 = by1;
        const zs = floorTop + M.lip + R.thick + 2 * mm;                     // the opening's straight sides: the battery lifts over the lip
        const ym = (yo0 + yo1) / 2;
        const apex = zs + (yo1 - yo0) / 2 * tan(OVERHANG);
        if (apex > top - 3 * mm)
            throw regenError("The battery door's gable reaches the rim.", []);
        const gable = function(inset, zLow)
        {
            const lift = inset / cos(OVERHANG);
            return [vector(yo0 + inset, zLow), vector(yo1 - inset, zLow), vector(yo1 - inset, zs - lift),
                    vector(ym, apex - lift), vector(yo0 + inset, zs - lift), vector(yo0 + inset, zLow)];
        };
        const xL0 = -E - 10 * mm;
        const xL1 = -(E - W - M.bow) + 10 * mm;
        // the opening, through the wall only (the floor and the pocket inside stay)
        const openProf = prismYZ(context, id + "openProfile", xL0, xL1, gable(0 * mm, bottom - 1 * mm));
        const openRing = prismXY(context, id + "openRing", bottom - 2 * mm, top + 2 * mm, plus(-2 * mm));
        opBoolean(context, id + "openRingHollow", { "tools" : prismXY(context, id + "openRingIn", bottom - 3 * mm, top + 3 * mm, plus(W)),
                "targets" : openRing, "operationType" : BooleanOperationType.SUBTRACTION });
        opBoolean(context, id + "openShape", { "tools" : qUnion([openProf, openRing]), "operationType" : BooleanOperationType.INTERSECTION });
        // (an intersection's result can come out under the boolean's own id: query all three)
        const opening = qUnion([openProf, openRing, qCreatedBy(id + "openShape", EntityType.BODY)]);
        // the door: the wall's outer part (gD clear of the floor inside), inside the opening less gD all round
        const doorProf = prismYZ(context, id + "doorProfile", xL0, xL1, gable(gD, bottom));
        const doorRing = prismXY(context, id + "doorRing", bottom, top, plus(0 * mm));
        opBoolean(context, id + "doorRingHollow", { "tools" : prismXY(context, id + "doorRingIn", bottom - 1 * mm, top + 1 * mm, plus(W - gD)),
                "targets" : doorRing, "operationType" : BooleanOperationType.SUBTRACTION });
        opBoolean(context, id + "doorShape", { "tools" : qUnion([doorProf, doorRing]), "operationType" : BooleanOperationType.INTERSECTION });
        const door = qUnion([doorProf, doorRing, qCreatedBy(id + "doorShape", EntityType.BODY)]);
        // hinge: axis in the middle of the wall at the opening's back edge; knuckles alternate frame, door, frame, door, frame
        const xa = -(E - W / 2 - bowAt(yo0));
        const kR = M.knuckle;
        const nK = 5;
        const kH = (zs - bottom) / nK;
        var frameKnuckles = [];
        var doorKnuckles = [];
        var frameClear = [];
        var doorClear = [];
        for (var k = 0; k < nK; k += 1)
        {
            const z0 = bottom + k * kH;
            const z1 = z0 + kH;
            const kid = id + ("knuckle" ~ toString(k));
            const cid = id + ("knuckleClear" ~ toString(k));
            if (k % 2 == 0)
            {
                fCylinder(context, kid, { "bottomCenter" : vector(xa, yo0, z0), "topCenter" : vector(xa, yo0, z1), "radius" : kR });
                frameKnuckles = append(frameKnuckles, qCreatedBy(kid, EntityType.BODY));
                fCylinder(context, cid, { "bottomCenter" : vector(xa, yo0, z0 - gD), "topCenter" : vector(xa, yo0, z1 + gD), "radius" : kR + gD });
                doorClear = append(doorClear, qCreatedBy(cid, EntityType.BODY));
            }
            else
            {
                fCylinder(context, kid, { "bottomCenter" : vector(xa, yo0, z0 + gD), "topCenter" : vector(xa, yo0, z1 - gD), "radius" : kR });
                doorKnuckles = append(doorKnuckles, qCreatedBy(kid, EntityType.BODY));
                fCylinder(context, cid, { "bottomCenter" : vector(xa, yo0, z0), "topCenter" : vector(xa, yo0, z1), "radius" : kR + gD });
                frameClear = append(frameClear, qCreatedBy(cid, EntityType.BODY));
            }
        }
        fCylinder(context, id + "pin", { "bottomCenter" : vector(xa, yo0, bottom), "topCenter" : vector(xa, yo0, zs), "radius" : M.pin });
        fCylinder(context, id + "pinBore", { "bottomCenter" : vector(xa, yo0, bottom - 1 * mm), "topCenter" : vector(xa, yo0, zs + 1 * mm), "radius" : M.pin + gD });
        // latch: the keeper on the door's inside near its free end (stands on the bed; the floor is notched round its swing),
        // an arrowhead in plan whose point clicks past the barb on the post
        const kx0 = xDoorIn(yo1 - 6 * mm) - 0.5 * mm;
        const keeper = prismXY(context, id + "keeper", bottom, floorTop + M.pocketWall - 1 * mm,
                [vector(kx0, yo1 - 12 * mm), vector(kx0 + 6 * mm, yo1 - 12 * mm), vector(kx0 + 6 * mm, yo1 - 4 * mm), vector(kx0 + 5 * mm, yo1 - 1 * mm - gD),
                 vector(kx0 + 4 * mm, yo1 - 4 * mm), vector(kx0 + 3 * mm, yo1 - 4 * mm), vector(kx0 + 3 * mm, yo1 - 9 * mm), vector(kx0, yo1 - 9 * mm),
                 vector(kx0, yo1 - 12 * mm)]);
        fCuboid(context, id + "keeperRoom", { "corner1" : vector(kx0 - 3 * mm, yo1 - 13 * mm, bottom - 1 * mm), "corner2" : vector(kx0 + 6 * mm + gD, yo1 - gD, floorTop + 1 * mm) });
        // the post: up from the floor just past the opening's front edge, thin across Y so it flexes; its barb reaches back
        // over the keeper's point, ramped both ways (in X, for the keeper's arrowhead, and under it at 45 degrees)
        const postX0 = kx0 + 0.5 * mm;
        const postX1 = kx0 + 2.6 * mm;
        const postY = yo1 + gD;
        const post = prismYZ(context, id + "latchPost", postX0, postX1,
                [vector(postY, floorTop - 0.01 * mm), vector(postY + 2 * mm, floorTop - 0.01 * mm), vector(postY + 2 * mm, floorTop + M.pocketWall),
                 vector(postY, floorTop + M.pocketWall), vector(yo1 - 3 * mm, floorTop + M.pocketWall - 3.4 * mm), vector(yo1 - 3 * mm, floorTop + 7 * mm),
                 vector(postY, floorTop + 3.6 * mm), vector(postY, floorTop - 0.01 * mm)]);
        // a grip on the door's outside at its free end
        const grip = prismXY(context, id + "doorGrip", bottom, zs - 2 * mm, [vector(-(E - bowAt(yo1 - 8 * mm)) + 0.5 * mm, yo1 - 10 * mm),
                vector(-(E - bowAt(yo1 - 8 * mm)) - 4 * mm, yo1 - 9 * mm), vector(-(E - bowAt(yo1 - 8 * mm)) - 4 * mm, yo1 - 7 * mm),
                vector(-(E - bowAt(yo1 - 8 * mm)) + 0.5 * mm, yo1 - 6 * mm), vector(-(E - bowAt(yo1 - 8 * mm)) + 0.5 * mm, yo1 - 10 * mm)]);
        // frame: the opening and the clearance round the door's knuckles and the keeper's swing out; then its knuckles, pin and post on
        opBoolean(context, id + "doorOpening", { "tools" : qUnion(concatenateArrays([[opening, qCreatedBy(id + "keeperRoom", EntityType.BODY)], frameClear])),
                "targets" : maurice, "operationType" : BooleanOperationType.SUBTRACTION });
        opBoolean(context, id + "hingeOn", { "tools" : qUnion(concatenateArrays([[maurice, qCreatedBy(id + "pin", EntityType.BODY), post], frameKnuckles])),
                "operationType" : BooleanOperationType.UNION });
        // door: its knuckles, keeper and grip on; the frame's knuckles and the pin cleared out of it
        opBoolean(context, id + "doorParts", { "tools" : qUnion(concatenateArrays([[door, keeper, grip], doorKnuckles])), "operationType" : BooleanOperationType.UNION });
        const doorAll = qUnion(concatenateArrays([[door, keeper, grip], doorKnuckles]));
        opBoolean(context, id + "doorClear", { "tools" : qUnion(concatenateArrays([[qCreatedBy(id + "pinBore", EntityType.BODY)], doorClear])),
                "targets" : doorAll, "operationType" : BooleanOperationType.SUBTRACTION });
        setProperty(context, { "entities" : doorAll, "propertyType" : PropertyType.NAME, "value" : "Maurice battery door (printed in place)" });

        // ---- The floor, lightened: it only has to carry the parts, so it's a truss of triangles between nodes at the hub
        // screws, the battery pocket's corners and round the outline (M.floorNodeGap apart; M.floorBar bars). Kept solid under everything that stands on it (found from the part itself, just above the floor, so nothing
        // needs listing), round each hub screw (its nylock) and round the strap's slots. Cables tie to the bars anywhere ----
        {
            const tray = qContainsPoint(qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID), vector(0 * mm, -(Eb - M.bowBack) + W / 2, (bottom + top) / 2));
            // the nodes: the hub screws (so they land where bars meet), the battery pocket's corners and middle (so bars cross
            // under the battery), then the floor's outline
            // (inside the walls), dropping any node nearer than M.floorNodeGap to one already taken
            var cand = floorKeep;
            for (var bc in [vector(bx0, by0), vector(bx1, by0), vector(bx1, by1), vector(bx0, by1), vector((bx0 + bx1) / 2, (by0 + by1) / 2)])
                cand = append(cand, bc);
            for (var op in plus(W))
                cand = append(cand, op);
            var nodes = [];
            for (var ci = 0; ci < size(cand); ci += 1)
            {
                var near = false;
                for (var nd in nodes)
                {
                    if (norm(cand[ci] - vector(nd[0] * mm, nd[1] * mm)) < (ci < size(floorKeep) + 5 ? 1 * mm : M.floorNodeGap))
                        near = true;
                }
                if (!near)
                    nodes = append(nodes, [cand[ci][0] / mm, cand[ci][1] / mm]);
            }
            const tris = delaunay2d(nodes);
            const span = FRAME.robotSize / 2;
            const tsId = id + "trussSketch";
            const ts = newSketchOnPlane(context, tsId, { "sketchPlane" : plane(vector(0 * mm, 0 * mm, bottom - 1 * mm), vector(0, 0, 1), vector(1, 0, 0)) });
            var nTri = 0;
            for (var t in tris)
            {
                // the hole: the triangle shrunk by half a bar all round (about its incentre); skip it if that leaves it tiny
                const va = vector(nodes[t[0]][0] * mm, nodes[t[0]][1] * mm);
                const vb = vector(nodes[t[1]][0] * mm, nodes[t[1]][1] * mm);
                const vc = vector(nodes[t[2]][0] * mm, nodes[t[2]][1] * mm);
                const la = norm(vb - vc);
                const lb = norm(vc - va);
                const lc = norm(va - vb);
                const per = la + lb + lc;
                const area = abs((vb[0] - va[0]) * (vc[1] - va[1]) - (vb[1] - va[1]) * (vc[0] - va[0])) / 2;
                const rIn = 2 * area / per;
                if (rIn < M.floorBar / 2 + 3 * mm)
                    continue;
                const ic = (va * la + vb * lb + vc * lc) / per;
                const k = (rIn - M.floorBar / 2) / rIn;
                skPolyline(ts, "t" ~ toString(nTri), { "points" : [ic + (va - ic) * k, ic + (vb - ic) * k, ic + (vc - ic) * k, ic + (va - ic) * k] });
                nTri += 1;
            }
            if (nTri == 0)
                throw regenError("The floor's truss came out with no holes.", []);
            skSolve(ts);
            opExtrude(context, id + "truss", { "entities" : qSketchRegion(tsId), "direction" : vector(0, 0, 1),
                    "endBound" : BoundingType.BLIND, "endDepth" : floorTop + 0.01 * mm - (bottom - 1 * mm) });
            opDeleteBodies(context, id + "trussSketchGone", { "entities" : qCreatedBy(tsId, EntityType.BODY) });
            const truss = qCreatedBy(id + "truss", EntityType.BODY);
            // what stands on the floor: a copy of the part, cut to a 1 mm slab just above the floor, then stacked down through it
            opPattern(context, id + "fpCopy", { "entities" : tray, "transforms" : [identityTransform()], "instanceNames" : ["fp"] });
            fCuboid(context, id + "fpSlab", { "corner1" : vector(-span, -span, floorTop + 0.05 * mm), "corner2" : vector(span, span, floorTop + 1.05 * mm) });
            opBoolean(context, id + "fpCut", { "tools" : qUnion([qCreatedBy(id + "fpCopy", EntityType.BODY), qCreatedBy(id + "fpSlab", EntityType.BODY)]),
                    "operationType" : BooleanOperationType.INTERSECTION });
            const fp = qUnion([qCreatedBy(id + "fpCopy", EntityType.BODY), qCreatedBy(id + "fpSlab", EntityType.BODY), qCreatedBy(id + "fpCut", EntityType.BODY)]);
            var downs = [];
            var downNames = [];
            for (var dz = 1; dz <= ceil((floorTop - bottom) / mm) + 2; dz += 1)
            {
                downs = append(downs, transform(vector(0 * mm, 0 * mm, -dz * mm)));
                downNames = append(downNames, "d" ~ toString(dz));
            }
            opPattern(context, id + "fpDown", { "entities" : fp, "transforms" : downs, "instanceNames" : downNames });
            var keeps = [fp, qCreatedBy(id + "fpDown", EntityType.BODY)];
            for (var ki = 0; ki < size(floorKeep); ki += 1)
            {
                fCylinder(context, id + ("keepNut" ~ toString(ki)), { "bottomCenter" : vector(floorKeep[ki][0], floorKeep[ki][1], bottom - 2 * mm),
                        "topCenter" : vector(floorKeep[ki][0], floorKeep[ki][1], floorTop + 1 * mm), "radius" : 5.5 * mm });
                keeps = append(keeps, qCreatedBy(id + ("keepNut" ~ toString(ki)), EntityType.BODY));
            }
            const rects = [[sxc - sHalf - 3 * mm, by0 - W - 0.5 * mm - M.strapSlot - 3 * mm, sxc + sHalf + 3 * mm, by0 - W],
                    [sxc - sHalf - 3 * mm, by1 + W, sxc + sHalf + 3 * mm, by1 + W + 0.5 * mm + M.strapSlot + 3 * mm]];
            for (var ri = 0; ri < size(rects); ri += 1)
            {
                fCuboid(context, id + ("keepRect" ~ toString(ri)), { "corner1" : vector(rects[ri][0], rects[ri][1], bottom - 2 * mm),
                        "corner2" : vector(rects[ri][2], rects[ri][3], floorTop + 1 * mm) });
                keeps = append(keeps, qCreatedBy(id + ("keepRect" ~ toString(ri)), EntityType.BODY));
            }
            opBoolean(context, id + "trussKeep", { "tools" : qUnion(keeps), "targets" : truss, "operationType" : BooleanOperationType.SUBTRACTION });
            opBoolean(context, id + "trussCut", { "tools" : truss, "targets" : tray, "operationType" : BooleanOperationType.SUBTRACTION });
        }

        // ---- The front: the face, a part of its own in the front bay (the tray only touched it along its front wall), hanging
        // on that bay's two inner dovetails with their M3s like any basket ----
        const faceMates = basketBody(context, id + "face", mergeMaps(params, { "tailSlots" : false, "faceBottom" : bottom, "webcam" : false }), true);
        opTransform(context, id + "faceMove", { "bodies" : qCreatedBy(id + "face", EntityType.BODY), "transform" : faceT });
        const faceSolids = qBodyType(qCreatedBy(id + "face", EntityType.BODY), BodyType.SOLID);
        const facePt = vector(0 * mm, (faceWall + FRAME.robotSize / 2 - M.faceInset) / 2, bottom + 1.5 * mm);   // in its floor
        const faceBasket = qContainsPoint(faceSolids, facePt);
        if (size(evaluateQuery(context, faceBasket)) != 1)
            throw regenError("Couldn't find the face basket.", []);
        opBoolean(context, id + "faceBosses", { "tools" : qUnion(concatenateArrays([[faceBasket], frontBosses])), "operationType" : BooleanOperationType.UNION });
        // (from here on, find each part by a point in it, whichever piece's identity it kept)
        const face = qContainsPoint(qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID), facePt);
        const wallPt = vector(0 * mm, -(Eb - M.bowBack) + W / 2, (bottom + top) / 2);
        const whole = qContainsPoint(qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID), wallPt);
        // the dovetail slots last: the front modules' run into the face's end walls
        if (params.gearedEyes)
        {
            // and a hole through the face's inner wall (and the tray's front wall) behind the eye servo, for the
            // end of its body and its wire
            const eyeZr = top + params.faceRaise - FACE.eyeDrop;
            const sz = eyeZr + FACE.sg90Length / 2 - FACE.sg90SplineFromEnd;
            fCuboid(context, id + "eyeServoBack", { "corner1" : vector(-FACE.sg90Width / 2 - 1.5 * mm, front - W - 1 * mm, sz - FACE.sg90Length / 2 - 1.5 * mm),
                    "corner2" : vector(FACE.sg90Width / 2 + 1.5 * mm, faceWall + 3.5 * mm, sz + FACE.sg90Length / 2 + 1.5 * mm) });
            opBoolean(context, id + "eyeServoBackCut", { "tools" : qCreatedBy(id + "eyeServoBack", EntityType.BODY), "targets" : qUnion([whole, face]),
                    "operationType" : BooleanOperationType.SUBTRACTION });
        }
        opBoolean(context, id + "slots", { "tools" : qUnion(slotTools), "targets" : whole, "operationType" : BooleanOperationType.SUBTRACTION });
        opBoolean(context, id + "faceSlots", { "tools" : qUnion(frontSlots), "targets" : face, "operationType" : BooleanOperationType.SUBTRACTION });
        if (params.rimBandOnly)
            opDeleteBodies(context, id + "dropFaceParts", { "entities" : qSubtraction(faceSolids, face) });
        else
            keyMates(context, id, faceMates, [faceT]);
        if (params.rimBandOnly)
        {
            fCuboid(context, id + "band", { "corner1" : vector(-E - 10 * mm, -E - 10 * mm, bottom - 10 * mm), "corner2" : vector(E + 10 * mm, FRAME.robotSize / 2 + 10 * mm, top - 15 * mm) });
            opBoolean(context, id + "bandCut", { "tools" : qCreatedBy(id + "band", EntityType.BODY), "targets" : qUnion([whole, face]),
                    "operationType" : BooleanOperationType.SUBTRACTION });
        }
        // ---- The lid: a plate over the middle and the back arm (the batteries), sitting on the rim, located by short
        // lips inside the walls; only the face stays open (the battery comes out by its door; the switch pokes up through a hole). Prints top face
        // down, so the lips stand up and the branding (inlaid 0.6 mm, its own part) goes down first in a second
        // filament. ----
        if (params.lid && !params.rimBandOnly)
        {
            const lt = 3 * mm;
            const lipT = 2 * mm;
            const lipD = 3.5 * mm;                                        // short: clear of the Control Hub's plugs
            const lf = faceWall - 0.3 * mm;                               // stops at the face's inner wall (it stands taller)
            var lidBack = [];
            for (var k = 0; k <= 24; k += 1)
            {
                const x = a * (k / 12 - 1);
                lidBack = append(lidBack, vector(x, -(Eb - bowBackAt(x))));
            }
            // over the side arms too, following the bowed walls
            var lidLeft = [];
            var lidRight = [];
            for (var k = 0; k <= 24; k += 1)
            {
                const y = a * (1 - k / 12);
                lidLeft = append(lidLeft, vector(-(E - bowAt(y)), y));
                lidRight = append(lidRight, vector(E - bowAt(-y), -y));
            }
            const lidPts = concatenateArrays([lidBack, [vector(a, -cHalf), vector(cHalf, -cHalf), vector(cHalf, -a)], lidRight, [vector(cHalf, a), vector(cHalf, cHalf), vector(a, cHalf),
                    vector(a, lf), vector(-a, lf), vector(-a, cHalf), vector(-cHalf, cHalf), vector(-cHalf, a)], lidLeft,
                    [vector(-cHalf, -a), vector(-cHalf, -cHalf), vector(-a, -cHalf), lidBack[0]]]);
            var lidParts = [prismXY(context, id + "lidPlate", top, top + lt, lidPts)];
            const lipY = -(Eb - W - bowBackAt(55 * mm)) + 0.3 * mm;             // back lips, inside the bowed wall
            const lipBoxes = [[vector(-75 * mm, lipY), vector(-55 * mm, lipY + lipT)], [vector(55 * mm, lipY), vector(75 * mm, lipY + lipT)],
                    [vector(-40 * mm, front - W - 0.3 * mm - lipT), vector(40 * mm, front - W - 0.3 * mm)],                   // front wall
                    [vector(a - W - 0.3 * mm - lipT, -120 * mm), vector(a - W - 0.3 * mm, -100 * mm)],                          // back arm's sides,
                    [vector(-(a - W - 0.3 * mm), -120 * mm), vector(-(a - W - 0.3 * mm - lipT), -100 * mm)]];                   // clear of the bosses
            for (var li = 0; li < size(lipBoxes); li += 1)
            {
                fCuboid(context, id + ("lidLip" ~ toString(li)), { "corner1" : vector(lipBoxes[li][0][0], lipBoxes[li][0][1], top - lipD),
                        "corner2" : vector(lipBoxes[li][1][0], lipBoxes[li][1][1], top + 0.01 * mm) });
                lidParts = append(lidParts, qCreatedBy(id + ("lidLip" ~ toString(li)), EntityType.BODY));
            }
            opBoolean(context, id + "lidJoin", { "tools" : qUnion(lidParts), "operationType" : BooleanOperationType.UNION });
            const lidBody = qUnion(lidParts);
            // its screw holes, countersunk at 45 degrees for the M3 flat heads (it prints top face down: the cones open onto the bed)
            var lidCuts = [];
            for (var hi = 0; hi < size(lidHoles); hi += 1)
            {
                const h = lidHoles[hi];
                fCylinder(context, id + ("lidHole" ~ toString(hi)), { "bottomCenter" : vector(h[0], h[1], top - 1 * mm), "topCenter" : vector(h[0], h[1], top + lt + 1 * mm),
                        "radius" : HOUSING_FIXED.clearanceHole / 2 });
                // (its narrow end inside the hole, not on its wall: edge-on-edge makes a non-manifold cut)
                fCone(context, id + ("lidSink" ~ toString(hi)), { "bottomCenter" : vector(h[0], h[1], top + lt - 2.11 * mm), "topCenter" : vector(h[0], h[1], top + lt + 0.01 * mm),
                        "bottomRadius" : 1.5 * mm, "topRadius" : 3.62 * mm });
                lidCuts = concatenateArrays([lidCuts, [qCreatedBy(id + ("lidHole" ~ toString(hi)), EntityType.BODY), qCreatedBy(id + ("lidSink" ~ toString(hi)), EntityType.BODY)]]);
                if (params.includeCots)
                    cotsFlatScrew(context, id + ("lidScrewCots" ~ toString(hi)), vector(h[0], h[1], top + lt), vector(0, 0, -1), M.lidScrew);
            }
            if (size(lidCuts) > 0)
                opBoolean(context, id + "lidHoles", { "tools" : qUnion(lidCuts), "targets" : lidBody, "operationType" : BooleanOperationType.SUBTRACTION });
            // the hole for the switch: round its bezel (which stands up into the lid), 1 mm clear, so the rocker's reachable
            const swX = (px0 + px1) / 2;
            const swHalfX = SWITCH.bezelLong / 2 + 1 * mm;
            fCuboid(context, id + "lidSwitchHole", { "corner1" : vector(swX - swHalfX, -SWITCH.bezelShort / 2 - 1 * mm, top - 1 * mm),
                    "corner2" : vector(swX + swHalfX, SWITCH.bezelShort / 2 + 1 * mm, top + lt + 1 * mm) });
            if (swX + swHalfX > E - bowAt(0 * mm) - 2 * mm)
                throw regenError("The lid's switch hole leaves too little lid at the right wall.", []);
            opBoolean(context, id + "lidSwitchCut", { "tools" : qCreatedBy(id + "lidSwitchHole", EntityType.BODY), "targets" : lidBody,
                    "operationType" : BooleanOperationType.SUBTRACTION });
            // two lines, each in a 22 mm tall box (the text is as tall as its box), centred behind the middle
            // the name over the Control Hub, the logo in front of it
            const lines = [[params.brandLine1, -24 * mm], [params.brandLine2, -52 * mm]];
            const brandX = 0 * mm;
            const brandHalf = a - 10 * mm;
            var brands = [];
            for (var bi = 0; bi < 2; bi += 1)
            {
                if (lines[bi][0] == "")
                    continue;
                const tid = id + ("brandSketch" ~ toString(bi));
                const ts = newSketchOnPlane(context, tid, { "sketchPlane" : plane(vector(0 * mm, 0 * mm, top + lt), vector(0, 0, 1), vector(1, 0, 0)) });
                skText(ts, "brand", { "text" : lines[bi][0], "fontName" : "OpenSans-Bold.ttf",
                        "firstCorner" : vector(brandX - brandHalf, lines[bi][1] - 22 * mm), "secondCorner" : vector(brandX + brandHalf, lines[bi][1]) });
                skSolve(ts);
                opExtrude(context, id + ("brand" ~ toString(bi)), { "entities" : qSketchRegion(tid, true), "direction" : vector(0, 0, -1),
                        "endBound" : BoundingType.BLIND, "endDepth" : FACE.inlay });
                opDeleteBodies(context, id + ("brandSketchGone" ~ toString(bi)), { "entities" : qCreatedBy(tid, EntityType.BODY) });
                brands = append(brands, qCreatedBy(id + ("brand" ~ toString(bi)), EntityType.BODY));
            }
            if (params.brandLogo)
            {
                // The Onervine logo: an I standing through an O that's a gear (12 teeth, 60 mm across).
                const lc = vector(0 * mm, 45 * mm);
                const lz0 = top + lt - FACE.inlay;
                const gTeeth = 12;
                const gm = 30 * mm / (gTeeth / 2 + 1);
                const gear = prismXY(context, id + "logoGear", lz0, top + lt, spurGearXZ(lc[0], lc[1], gTeeth, gm, 90 * degree, 0 * mm));
                fCylinder(context, id + "logoHole", { "bottomCenter" : vector(lc[0], lc[1], lz0 - 1 * mm), "topCenter" : vector(lc[0], lc[1], top + lt + 1 * mm),
                        "radius" : gm * gTeeth / 2 - 1.25 * gm - 6 * mm });
                opBoolean(context, id + "logoRing", { "tools" : qCreatedBy(id + "logoHole", EntityType.BODY), "targets" : gear,
                        "operationType" : BooleanOperationType.SUBTRACTION });
                const iHalf = 36 * mm;
                fCuboid(context, id + "logoStem", { "corner1" : vector(lc[0] - 4 * mm, lc[1] - iHalf, lz0), "corner2" : vector(lc[0] + 4 * mm, lc[1] + iHalf, top + lt) });
                fCuboid(context, id + "logoSerifTop", { "corner1" : vector(lc[0] - 11 * mm, lc[1] + iHalf - 6 * mm, lz0), "corner2" : vector(lc[0] + 11 * mm, lc[1] + iHalf, top + lt) });
                fCuboid(context, id + "logoSerifBottom", { "corner1" : vector(lc[0] - 11 * mm, lc[1] - iHalf, lz0), "corner2" : vector(lc[0] + 11 * mm, lc[1] - iHalf + 6 * mm, top + lt) });
                const logo = qUnion([gear, qCreatedBy(id + "logoStem", EntityType.BODY), qCreatedBy(id + "logoSerifTop", EntityType.BODY),
                        qCreatedBy(id + "logoSerifBottom", EntityType.BODY)]);
                opBoolean(context, id + "logoJoin", { "tools" : logo, "operationType" : BooleanOperationType.UNION });
                if (lc[1] + iHalf > lf - 3 * mm)
                    throw regenError("The Onervine logo doesn't fit on the lid.", []);
                brands = append(brands, logo);
            }
            if (size(brands) > 0)
            {
                const brand = qUnion(brands);
                opBoolean(context, id + "brandInlay", { "tools" : brand, "targets" : lidBody, "operationType" : BooleanOperationType.SUBTRACTION, "keepTools" : true });
                setProperty(context, { "entities" : brand, "propertyType" : PropertyType.NAME, "value" : "Lid branding (second filament)" });
                setProperty(context, { "entities" : brand, "propertyType" : PropertyType.APPEARANCE, "value" : color(0.96, 0.55, 0.1) });
            }
            setProperty(context, { "entities" : lidBody, "propertyType" : PropertyType.NAME, "value" : "Maurice lid (print top face down)" });
        }
        if (params.shrinkPercent != 0)
            opTransform(context, id + "shrink", { "bodies" : qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID), "transform" : scaleUniformly(1 + params.shrinkPercent / 100, vector(0 * mm, 0 * mm, bottom)) });
        const f = 1 + params.shrinkPercent / 100;
        const wallPtNow = params.rimBandOnly ? vector(0 * mm, (-(Eb - M.bowBack) + W / 2) * f, bottom + (top - 2 * mm - bottom) * f) :
                vector(0 * mm, wallPt[1] * f, bottom + (wallPt[2] - bottom) * f);
        setProperty(context, { "entities" : qContainsPoint(qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID), wallPtNow),
                "propertyType" : PropertyType.NAME,
                "value" : params.rimBandOnly ? "Maurice rim band (slot test)" : "Maurice (REV battery; outreach)" });
        setProperty(context, { "entities" : qContainsPoint(qBodyType(qCreatedBy(id, EntityType.BODY), BodyType.SOLID),
                vector(0 * mm, facePt[1] * f, bottom + (facePt[2] - bottom) * f)), "propertyType" : PropertyType.NAME,
                "value" : params.rimBandOnly ? "Maurice face rim band (slot test)" : "Maurice face (eyes)" });

        if (params.showContents)
        {
            var shows = [];
            fCuboid(context, id + "showBattery", { "corner1" : vector(bx0 + 0.5 * mm, by0 + 0.5 * mm, floorTop), "corner2" : vector(bx0 + 0.5 * mm + R.length, by0 + 0.5 * mm + R.height, floorTop + R.thick) });
            shows = append(shows, [qCreatedBy(id + "showBattery", EntityType.BODY), "REV battery (placeholder)"]);
            fCuboid(context, id + "showHub", { "corner1" : vector(hx0, hy0, floorTop), "corner2" : vector(hx1, hy1, floorTop + HUB.thick) });
            shows = append(shows, [qCreatedBy(id + "showHub", EntityType.BODY), "Control Hub (placeholder)"]);
            fCuboid(context, id + "showServoHub", { "corner1" : vector(sx0, sy0, floorTop), "corner2" : vector(sx1, sy1, floorTop + SERVO_HUB.thick) });
            shows = append(shows, [qCreatedBy(id + "showServoHub", EntityType.BODY), "Servo Hub (placeholder)"]);
            for (var sh in shows)
                setProperty(context, { "entities" : sh[0], "propertyType" : PropertyType.NAME, "value" : sh[1] });
        }
    });

annotation { "Feature Type Name" : "Swervo sled",
             "Feature Type Description" : "A sled for a Swervo basket: battery, power switch, a hub or the Servo Hub, on one wall's rails" }
export const swervoSled = defineFeature(function(context is Context, id is Id, params is map)
    precondition
    {
        annotation { "Name" : "Holds" }
        params.sledType is SledType;
        if (params.sledType == SledType.SWITCH)
        {
            annotation { "Name" : "Charge / shore power port beside it (Powerpole pair)", "Default" : true }
            params.chargePort is boolean;
        }
        annotation { "Group Name" : "In which baskets (none ticked: at the origin)", "Collapsed By Default" : false }
        {
            basketCheckboxes(params);
        }
        annotation { "Name" : "On which wall", "Default" : SledWall.OUTER }
        params.wall is SledWall;
        annotation { "Name" : "First rail (1 = the A end)" }
        isInteger(params.firstRail, { (unitless) : [1, 1, 20] } as IntegerBoundSpec);
        annotation { "Name" : "Dovetail clearance (each side)" }
        isLength(params.dovetailFit, DOVETAIL_FIT_BOUNDS);
        annotation { "Name" : "Show the part it holds (not printed)", "Default" : false }
        params.showContents is boolean;
        annotation { "Name" : "Include COTS parts (screws and nuts)", "Default" : true }
        params.includeCots is boolean;
    }
    {
        const mm = millimeter;
        const g = basketGeometry();
        const c = params.dovetailFit;
        // Rails each sled spans: a hub's bolts are then midway between the two rails of each end bracket.
        const withPort = params.sledType == SledType.SWITCH && params.chargePort;
        const nSlots = (params.sledType == SledType.BATTERY || params.sledType == SledType.BIOENNO_6AH) ? 5 : (params.sledType == SledType.HUB ? 7 :
                (params.sledType == SledType.SERVO_HUB || withPort ? 3 : 2));
        const f = params.firstRail - 1;
        if (f + nSlots > size(g.railXs))
            throw regenError("This sled needs " ~ toString(nSlots) ~ " rails and the basket has " ~ toString(size(g.railXs)) ~
                ": start it at rail " ~ toString(max(1, size(g.railXs) - nSlots + 1)) ~ " or lower.", ["firstRail"]);
        const x0 = g.railXs[f] - SLED.endPad;
        const x1 = g.railXs[f + nSlots - 1] + SLED.endPad;
        const xc = (x0 + x1) / 2;
        // Across the basket, measured from the wall the sled hangs on: wallY + nY * t is t in from that wall.
        const wallY = (params.wall == SledWall.INNER) ? g.yIn - g.wall : g.yOut + g.wall;
        const nY = (params.wall == SledWall.INNER) ? -1 : 1;
        const room = (g.yIn - g.wall) - (g.yOut + g.wall);
        const z0 = g.floorTop + 0.2 * mm;
        const zTop = g.top;
        const pl = (params.sledType == SledType.BATTERY || params.sledType == SledType.BIOENNO_6AH || params.sledType == SledType.SWITCH) ? SLED.flange : SLED.bracket;   // the plate against the wall
        // A box given as along-x, in-from-the-wall and z ranges.
        var parts = [];
        var cuts = [];
        var contents = [];

        // ---- The plate against the wall, slotted over its rails. For the battery, one plate the sled's
        // length; for a hub, two brackets, each on the pair of rails at one end, with the hub bridging
        // between them (its mounting holes land between each pair's slots). ----
        const plateTop = params.sledType == SledType.HUB ? max(zTop, z0 + 3 * mm + HUB.height) :
                (params.sledType == SledType.SERVO_HUB ? min(zTop, z0 + 3 * mm + SERVO_HUB.length + 3 * mm) : zTop);   // Servo Hub stands on end
        const spans = params.sledType == SledType.HUB ? [[f, f + 1], [f + nSlots - 2, f + nSlots - 1]] : [[f, f + nSlots - 1]];
        for (var si = 0; si < size(spans); si += 1)
        {
            const sx0 = g.railXs[spans[si][0]] - SLED.endPad;
            const sx1 = g.railXs[spans[si][1]] + SLED.endPad;
            // The switch's sled runs 6 mm further toward the A end (toward the battery beside it), so the switch,
            // lying along the basket, fits between ribs on the plate's ends.
            const ext = params.sledType == SledType.SWITCH ? 6 * mm : 0 * mm;
            parts = append(parts, sledBox(context, id + ("plate" ~ toString(si)), sx0 - ext, sx1, wallY, nY, SLED.wallGap, SLED.wallGap + pl, z0, plateTop));
            for (var k = spans[si][0]; k <= spans[si][1]; k += 1)
                cuts = append(cuts, dovetailSolidSized(context, id + ("slot" ~ toString(k)), vector(g.railXs[k], wallY, z0 - 1 * mm),
                        vector(0, nY, 0), c, 2 * mm, plateTop + 20 * mm, SLED.railNeck, SLED.railFlare, SLED.railDepth));
        }
        // The basket's accessory holes carry on through the plate when it's on the outer wall (nylock inside).
        if (!(params.wall == SledWall.INNER))
        {
            var ai = 0;
            for (var ax in g.accessoryXs)
            {
                var onPlate = false;
                for (var sp in spans)
                    onPlate = onPlate || (ax > g.railXs[sp[0]] && ax < g.railXs[sp[1]]);
                if (!onPlate)
                    continue;
                for (var z in g.accessoryZs)
                {
                    const hid = id + ("acc" ~ toString(ai));
                    fCylinder(context, hid, { "bottomCenter" : vector(ax, wallY - 1 * mm, z), "topCenter" : vector(ax, wallY + nY * (SLED.wallGap + pl + 1 * mm), z),
                            "radius" : HOUSING_FIXED.clearanceHole / 2 });
                    cuts = append(cuts, qCreatedBy(hid, EntityType.BODY));
                    ai += 1;
                }
            }
        }
        const face = SLED.wallGap + pl;                      // the plate's working face, in from the wall
        var name = "";
        var hubMates = [];
        var used = face;                                     // how far across the basket the sled reaches
        if (params.sledType == SledType.BATTERY)
        {
            // A sleeve round the battery (on edge against the plate, lead at the top of one end): a floor under
            // it, a wall along its far side and at both ends, 45 mm high (one end lower, for the lead), so it
            // lifts out with the sled. The sleeve may run a little past the plate's ends.
            const w = 2 * mm;
            const keep = 45 * mm;
            const bx0 = xc - BATTERY.length / 2 - 0.5 * mm;
            const bx1 = xc + BATTERY.length / 2 + 0.5 * mm;
            const bt = face + BATTERY.thick + 1 * mm;        // battery's far side
            parts = append(parts, sledBox(context, id + "sleeveFloor", bx0 - w, bx1 + w, wallY, nY, face - 0.5 * mm, bt + w, z0, z0 + SLED.floor));
            parts = append(parts, sledBox(context, id + "sleeveSide", bx0 - w, bx1 + w, wallY, nY, bt, bt + w, z0, z0 + keep));
            parts = append(parts, sledBox(context, id + "sleeveEnd0", bx0 - w, bx0, wallY, nY, face - 0.5 * mm, bt + w, z0, z0 + keep));
            parts = append(parts, sledBox(context, id + "sleeveEnd1", bx1, bx1 + w, wallY, nY, face - 0.5 * mm, bt + w, z0, z0 + keep - 15 * mm));
            contents = [[vector(bx0 + 0.5 * mm, min(wallY + nY * (face + 0.5 * mm), wallY + nY * (face + 0.5 * mm + BATTERY.thick)), z0 + SLED.floor),
                         vector(bx0 + 0.5 * mm + BATTERY.length, max(wallY + nY * (face + 0.5 * mm), wallY + nY * (face + 0.5 * mm + BATTERY.thick)), z0 + SLED.floor + BATTERY.height),
                         "Battery (placeholder)"]];
            used = bt + w;
            name = "Swervo sled: battery";
        }
        else if (params.sledType == SledType.BIOENNO_6AH)
        {
            // The Bioenno, on its side against the plate (64 mm across the basket), on a floor with low stops at
            // its ends; the rail tips on the basket's far wall keep it against the plate, so nothing wraps round
            // it. A 20 mm hook-and-loop strap holds it down: under the floor in a channel, up through a slot at
            // each end (between the battery and its stop) and over the top.
            const b = BIOENNO_6AH;
            const endGap = 2.5 * mm;                         // at each end: room for the strap
            const stopT = 2.5 * mm;
            const fl = 5 * mm;                               // floor, with a 2 mm channel under it for the strap
            const bx0 = xc - b.length / 2 - 0.5 * mm;
            const bx1 = xc + b.length / 2 + 0.5 * mm;
            const bt0 = face + 0.5 * mm;                     // the battery's near side
            const far = room - SLED.railDepth - 0.5 * mm;    // just short of the far wall's rail tips
            if (bt0 + b.thick > far)
                throw regenError("The Bioenno is too thick for the basket with this sled's plate: check BIOENNO_6AH.", []);
            const sx0 = bx0 - endGap - stopT;
            const sx1 = bx1 + endGap + stopT;
            parts = append(parts, sledBox(context, id + "bFloor", sx0, sx1, wallY, nY, face - 0.5 * mm, far, z0, z0 + fl));
            parts = append(parts, sledBox(context, id + "bStop0", sx0, sx0 + stopT, wallY, nY, face - 0.5 * mm, far, z0, z0 + fl + 20 * mm));
            parts = append(parts, sledBox(context, id + "bStop1", sx1 - stopT, sx1, wallY, nY, face - 0.5 * mm, far, z0, z0 + fl + 20 * mm));
            const tm = bt0 + b.thick / 2;                    // the strap's centre, across
            cuts = append(cuts, sledBox(context, id + "bChannel", sx0 - 1 * mm, sx1 + 1 * mm, wallY, nY, tm - 11 * mm, tm + 11 * mm, z0 - 1 * mm, z0 + 2 * mm));
            cuts = append(cuts, sledBox(context, id + "bSlot0", bx0 - endGap, bx0, wallY, nY, tm - 11 * mm, tm + 11 * mm, z0 + 1 * mm, z0 + fl + 1 * mm));
            cuts = append(cuts, sledBox(context, id + "bSlot1", bx1, bx1 + endGap, wallY, nY, tm - 11 * mm, tm + 11 * mm, z0 + 1 * mm, z0 + fl + 1 * mm));
            contents = [[vector(bx0 + 0.5 * mm, min(wallY + nY * bt0, wallY + nY * (bt0 + b.thick)), z0 + fl),
                         vector(bx1 - 0.5 * mm, max(wallY + nY * bt0, wallY + nY * (bt0 + b.thick)), z0 + fl + b.height),
                         "Bioenno 12 V 6 Ah battery (placeholder)"]];
            used = far;
            name = "Swervo sled: Bioenno 6 Ah battery";
        }
        else if (params.sledType == SledType.SWITCH)
        {
            // The power switch: a 3 mm panel at the rim, reaching across from the plate, two ribs under it.
            // The switch snaps down into a hole in it (rocker up, its bezel on the panel) and hangs below in
            // open air. Prints on its back.
            // The switch lies along the basket (its long side along x), so the panel reaches only a little
            // way across. The plate (and panel) run 6 mm further toward the A end than the rails need.
            const sh = SWITCH.panel;
            const deck = zTop;
            // (with the charge port, as far across as its pocket: the pair stands across the basket)
            const reach = withPort ? POWERPOLE_PAIR.long + 0.4 * mm + 1.5 * mm + 2 * mm : SWITCH.bezelShort + 4 * mm;
            const px0 = x0 - 6 * mm;
            const px1 = x1;
            parts = append(parts, sledBox(context, id + "shelf", px0, px1, wallY, nY, face - 0.5 * mm, face + reach, deck - sh, deck));
            for (var e in [0, 1])
            {
                // Rib: a triangle under each end of the panel, 45 degrees back down to the plate.
                const rx = e == 0 ? px0 : px1 - 3 * mm;
                const ribId = id + ("rib" ~ toString(e));
                const ribSketch = newSketchOnPlane(context, ribId + "sketch", { "sketchPlane" : plane(vector(rx, 0 * mm, 0 * mm), vector(1, 0, 0), vector(0, 1, 0)) });
                const yA = wallY + nY * (face - 0.5 * mm);
                const yB = wallY + nY * (face + reach);
                skPolyline(ribSketch, "rib", { "points" : [vector(yA, deck - sh), vector(yB, deck - sh), vector(yA, deck - sh - (reach + 0.5 * mm)), vector(yA, deck - sh)] });
                skSolve(ribSketch);
                opExtrude(context, ribId, { "entities" : qSketchRegion(ribId + "sketch"), "direction" : vector(1, 0, 0), "endBound" : BoundingType.BLIND, "endDepth" : 3 * mm });
                opDeleteBodies(context, ribId + "deleteSketch", { "entities" : qCreatedBy(ribId + "sketch", EntityType.BODY) });
                parts = append(parts, qCreatedBy(ribId, EntityType.BODY));
            }
            // With the charge port, the switch sits at the A end (between the A rib and the port's pocket) and the
            // Powerpole pair at the B end.
            const sx = withPort ? px0 + 3 * mm + 1 * mm + SWITCH.tabSpan / 2 : (px0 + px1) / 2;
            const sy = wallY + nY * (face + reach / 2);
            if (withPort)
            {
                // Charge / shore power port: a bonded Powerpole pair (red and black, 15.9 x 7.9) standing in a
                // pocket under the panel, the two housings one behind the other across the basket (so the port
                // takes only 12 mm along it), mating face flush with the panel's top. It drops in from above onto
                // a ledge at the pocket's bottom (the wires go on through). A drop of CA in the pocket keeps it
                // from pulling out with the charger's plug.
                const pp = POWERPOLE_PAIR;
                const ppx = px1 - 3 * mm - 1 * mm - pp.short / 2 - 2 * mm;
                const pz0 = deck - pp.length - 2 * mm;               // the ledge's underside
                if (ppx - pp.short / 2 - 2 * mm < sx + SWITCH.tabSpan / 2 + 0.5 * mm)
                    throw regenError("The charge port's pocket would hit the switch's snap tabs.", []);
                const hy0 = face + 1.5 * mm;                         // the hole, across
                const hy1 = hy0 + pp.long + 0.4 * mm;
                parts = append(parts, sledBox(context, id + "portPocket", ppx - pp.short / 2 - 2 * mm, ppx + pp.short / 2 + 2 * mm, wallY, nY,
                        face - 0.5 * mm, hy1 + 2 * mm, pz0, deck));
                cuts = append(cuts, sledBox(context, id + "portHole", ppx - pp.short / 2 - 0.2 * mm, ppx + pp.short / 2 + 0.2 * mm, wallY, nY, hy0, hy1,
                        pz0 + 2 * mm, deck + 1 * mm));
                cuts = append(cuts, sledBox(context, id + "portWires", ppx - pp.short / 2 + 1.5 * mm, ppx + pp.short / 2 - 1.5 * mm, wallY, nY, hy0 + 2 * mm, hy1 - 2 * mm,
                        pz0 - 1 * mm, pz0 + 2.5 * mm));
                contents = append(contents, [vector(ppx - pp.short / 2, min(wallY + nY * hy0, wallY + nY * hy1), deck - pp.length),
                        vector(ppx + pp.short / 2, max(wallY + nY * hy0, wallY + nY * hy1), deck), "Powerpole pair, charge port (placeholder)"]);
            }
            fCuboid(context, id + "switchCut", {
                    "corner1" : vector(sx - SWITCH.cutLong / 2, sy - SWITCH.cutShort / 2, deck - sh - 1 * mm),
                    "corner2" : vector(sx + SWITCH.cutLong / 2, sy + SWITCH.cutShort / 2, deck + 1 * mm) });
            cuts = append(cuts, qCreatedBy(id + "switchCut", EntityType.BODY));
            if (!withPort && (px1 - px0) / 2 - 3 * mm < SWITCH.tabSpan / 2 + 0.5 * mm)
                throw regenError("The switch's ribs would hit its snap tabs.", []);
            contents = concatenateArrays([contents, [[vector(sx - SWITCH.bezelLong / 2, sy - SWITCH.bezelShort / 2, deck), vector(sx + SWITCH.bezelLong / 2, sy + SWITCH.bezelShort / 2, deck + SWITCH.bezelHeight),
                         "Switch bezel and rocker (placeholder)"],
                        [vector(sx - SWITCH.cutLong / 2, sy - SWITCH.cutShort / 2, deck - SWITCH.bodyDepth), vector(sx + SWITCH.cutLong / 2, sy + SWITCH.cutShort / 2, deck - sh),
                         "Switch body (placeholder)"]]]);
            used = face + reach;
            name = withPort ? "Swervo sled: power switch and charge port" : "Swervo sled: power switch";
        }
        else
        {
            // A hub standing on edge, its back flat on the brackets. M3 socket heads sit in counterbores in the
            // brackets' backs, tightened with a hex key before the brackets go in (then the basket wall stops
            // them backing out); the screws go through the brackets, between the rail slots, and the hub's
            // own mounting holes to nylocks on the hub's flange. Its plugs are on the ledge round its raised
            // lid, so the lid is the furthest it reaches across.
            // The Servo Hub stands on end (its long side up) on a 3-rail plate that backs all of it, held by one
            // column of its holes (2 bolts) midway between the first two slots; its other column of holes
            // would land on the third slot, so it isn't used.
            const isHub = params.sledType == SledType.HUB;
            const part = isHub ? HUB : SERVO_HUB;
            const lenX = isHub ? HUB.length : SERVO_HUB.height;          // along the basket
            const hgt = isHub ? HUB.height : SERVO_HUB.length;           // up
            const hz0 = z0 + 3 * mm;
            const hzc = hz0 + hgt / 2;
            const boltCol = (g.railXs[f] + g.railXs[f + 1]) / 2;
            const hubCx = isHub ? xc : boltCol + SERVO_HUB.holeAcross / 2;
            var holes = [];
            if (isHub)
            {
                for (var sa in [-1, 1])
                    for (var sc in [-1, 1])
                        holes = append(holes, vector(xc + sa * HUB.holeAlong / 2, hzc + sc * HUB.holeAcross / 2));
            }
            else
                holes = [vector(boltCol, hzc - SERVO_HUB.holeAlong / 2), vector(boltCol, hzc + SERVO_HUB.holeAlong / 2)];

            const headR = 3 * mm;                         // M3 socket head (5.5) and a bit
            const headDepth = 3.2 * mm;
            var b = 0;
            for (var hp in holes)
            {
                {
                    const px = hp[0];
                    const pz = hp[1];
                    for (var k = f; k < f + nSlots; k += 1)
                    {
                        if (abs(px - g.railXs[k]) < SLED.railFlare / 2 + c + HOUSING_FIXED.clearanceHole / 2 + 0.6 * mm)
                            throw regenError("A mounting bolt lands on a rail slot.", ["firstRail"]);
                    }
                    fCylinder(context, id + ("bolt" ~ toString(b)), { "bottomCenter" : vector(px, wallY - 1 * mm, pz),
                            "topCenter" : vector(px, wallY + nY * (face + 1 * mm), pz), "radius" : HOUSING_FIXED.clearanceHole / 2 });
                    cuts = append(cuts, qCreatedBy(id + ("bolt" ~ toString(b)), EntityType.BODY));
                    fCylinder(context, id + ("head" ~ toString(b)), { "bottomCenter" : vector(px, wallY + nY * (SLED.wallGap - 0.5 * mm), pz),
                            "topCenter" : vector(px, wallY + nY * (SLED.wallGap + headDepth), pz), "radius" : headR });
                    cuts = append(cuts, qCreatedBy(id + ("head" ~ toString(b)), EntityType.BODY));
                    b += 1;
                }
            }
            // Screw: from the head (sunk in the plate) through the rest of the plate and the hub's case, a nylock
            // and a thread past it.
            const hubScrew = screwSizeUp(pl - headDepth + part.flange + 4 * mm + 0.5 * mm);
            setVariable(context, isHub ? "swervo_hubScrew" : "swervo_servoHubScrew", hubScrew);
            if (params.includeCots)
            {
                var ci = 0;
                for (var hp in holes)
                {
                    {
                        const px = hp[0];
                        const pz = hp[1];
                        // Head in the counterbore, through bracket and the hub's 9.6 mm flange, nylock on top.
                        cotsScrew(context, id + ("cotsHubScrew" ~ toString(ci)), vector(px, wallY + nY * (SLED.wallGap + headDepth), pz), vector(0, nY, 0), hubScrew);
                        cotsNut(context, id + ("cotsHubNut" ~ toString(ci)), vector(px, wallY + nY * (face + part.flange), pz), vector(0, nY, 0));
                        ci += 1;
                    }
                }
            }
            const h0 = face;
            const h1 = h0 + part.thick;
            hubMates = [{ "origin" : vector(hubCx, wallY + nY * h0, hzc), "x" : vector(1, 0, 0), "z" : vector(0, nY, 0),
                          "inside" : vector(g.railXs[f], wallY + nY * (SLED.wallGap + pl - 1 * mm), z0 + 10 * mm),
                          "name" : "Hub's back, centred (Z out through the hub, X along it)" }];
            contents = [[vector(hubCx - lenX / 2, min(wallY + nY * h0, wallY + nY * h1), hz0),
                         vector(hubCx + lenX / 2, max(wallY + nY * h0, wallY + nY * h1), hz0 + hgt),
                         (params.sledType == SledType.HUB ? "Hub" : "Servo Hub") ~ " (placeholder)"]];
            used = h1;
            name = params.sledType == SledType.HUB ? "Swervo sled: Control or Expansion Hub" : "Swervo sled: Servo Hub";
        }
        const sled = qUnion(parts);
        if (size(parts) > 1)                                 // (a union of one body is an error)
            opBoolean(context, id + "join", { "tools" : sled, "operationType" : BooleanOperationType.UNION });
        opBoolean(context, id + "cuts", { "tools" : qUnion(cuts), "targets" : sled, "operationType" : BooleanOperationType.SUBTRACTION });
        setProperty(context, { "entities" : sled, "propertyType" : PropertyType.NAME, "value" : name });
        if (used > room)
            reportFeatureWarning(context, id, "This sled (with room for its plugs) reaches " ~ toString(roundToPrecision(used / mm, 1)) ~
                " mm across a " ~ toString(roundToPrecision(room / mm, 1)) ~ " mm basket.");
        if (params.showContents)
        {
            for (var i = 0; i < size(contents); i += 1)
            {
                fCuboid(context, id + ("contents" ~ toString(i)), { "corner1" : contents[i][0], "corner2" : contents[i][1] });
                setProperty(context, { "entities" : qCreatedBy(id + ("contents" ~ toString(i)), EntityType.BODY), "propertyType" : PropertyType.NAME,
                        "value" : contents[i][2] ~ " (not printed)" });
            }
        }
        placeCopies(context, id, basketPlacements(params));
        if (size(hubMates) > 0)
        {
            const places = basketPlacements(params);
            keyMates(context, id, hubMates, size(places) == 0 ? [identityTransform()] : places);
        }
    });

/**
 * A box for a sled: x from x0 to x1, and across the basket from t0 to t1 in from the wall at wallY
 * (nY says which way "in" is), z from z0 to z1.
 */
function sledBox(context is Context, id is Id, x0 is ValueWithUnits, x1 is ValueWithUnits, wallY is ValueWithUnits, nY is number,
    t0 is ValueWithUnits, t1 is ValueWithUnits, z0 is ValueWithUnits, z1 is ValueWithUnits) returns Query
{
    fCuboid(context, id, { "corner1" : vector(x0, wallY + nY * t0, z0), "corner2" : vector(x1, wallY + nY * t1, z1) });
    return qCreatedBy(id, EntityType.BODY);
}

/** The steering part. Returns the fork query, the lower 6003's height, the steering sweep and an info string. */
function swervoFork(context is Context, id is Id, definition is map) returns map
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
        // Outermost point of the hex bore: its corner relief.
        const hexCorner = (definition.hexAcrossFlats + definition.hexClearance) / sqrt(3) + definition.hexRelief / 2;
        if (definition.axleTubeRadius > rg * (1 - definition.faceWidth / coneDist) - gap)
            throw regenError("The axle tube would hit the pinion: make it at most " ~
                toString(roundToPrecision((rg * (1 - definition.faceWidth / coneDist) - gap) / mm, 1)) ~ " mm in radius.", ["axleTubeRadius"]);
        if ((definition.journalDiameter - 3.4 * mm) / 2 < 1.25 * mm)
            throw regenError("Less than 1.25 mm of wall around the axle bolt: use a bigger journal.", ["journalDiameter"]);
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
        const forkTop0 = max(definition.wheelDiameter, pinionBackZ) + gap + 0.5 * mm;   // + room for the spacer's chamfered lip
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

        const hexTool = definition.hexAcrossFlats + definition.hexClearance;

        // ---- Fork top and bolt-on arms ----------------------------------------------------------
        // The fork top (plate, tube, raised ring; the housing adds the module pulley) prints upright.
        // Each arm is its own part: a wheel half goes into its arm first (608 pressed in from outside,
        // M3 and washer into the journal), then arm and half slide in together along the axle, the
        // arm's tongue running in a slot under the plate. The slot is open on the outside and closed
        // on the inside, so it sets where the arm stops (and so the bevel mesh). Two M3s from the top
        // of the plate, heads sunk, go into heat-set inserts in the tongue.
        const slotDepth = 2 * mm;
        const slotFit = 0.15 * mm;
        const tongueHalfX = armHalfX - 3 * mm;              // plate keeps 3 mm walls beside the slot
        const armScrewX = 6 * mm;
        const armScrewY = (armIn + armOut) / 2;
        const armHeadDepth = 3.2 * mm;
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
        const forkParts = [qCreatedBy(id + "forkPlate", EntityType.BODY), qCreatedBy(id + "tube", EntityType.BODY),
                qCreatedBy(id + "shoulder", EntityType.BODY)];
        opBoolean(context, id + "forkUnion", { "tools" : qUnion(forkParts), "operationType" : BooleanOperationType.UNION });
        // After the union, the query over all the pieces resolves to the merged fork top.
        const fork = qUnion(forkParts);

        var arms = {};
        var forkCuts = [];
        var armCuts = {};
        for (var s in [-1, 1])
        {
            const tag = s > 0 ? "Pos" : "Neg";
            const yIn = s * armIn;
            const yOut = s * armOut;
            fCuboid(context, id + ("arm" ~ tag), {
                    "corner1" : vector(-armHalfX, min(yIn, yOut), axleZ - armHalfX),
                    "corner2" : vector(armHalfX, max(yIn, yOut), forkTop0)
            });
            fCuboid(context, id + ("tongue" ~ tag), {
                    "corner1" : vector(-tongueHalfX, min(yIn, yOut), forkTop0 - 0.5 * mm),
                    "corner2" : vector(tongueHalfX, max(yIn, yOut), forkTop0 + slotDepth)
            });
            const arm = qUnion([qCreatedBy(id + ("arm" ~ tag), EntityType.BODY), qCreatedBy(id + ("tongue" ~ tag), EntityType.BODY)]);
            opBoolean(context, id + ("armUnion" ~ tag), { "tools" : arm, "operationType" : BooleanOperationType.UNION });
            arms[s] = arm;
            // The slot in the plate for this arm's tongue.
            fCuboid(context, id + ("slot" ~ tag), {
                    "corner1" : vector(-tongueHalfX - slotFit, s > 0 ? armIn - slotFit : -armOut - 1 * mm, forkTop0 - 1 * mm),
                    "corner2" : vector(tongueHalfX + slotFit, s > 0 ? armOut + 1 * mm : -armIn + slotFit, forkTop0 + slotDepth)
            });
            forkCuts = append(forkCuts, qCreatedBy(id + ("slot" ~ tag), EntityType.BODY));
            var thisArmCuts = [];
            for (var sx in [-1, 1])
            {
                const stag = tag ~ (sx > 0 ? "P" : "N");
                // Screw through the plate (head sunk), insert hole in the tongue.
                fCylinder(context, id + ("armScrew" ~ stag), {
                        "bottomCenter" : vector(sx * armScrewX, s * armScrewY, forkTop0), "topCenter" : vector(sx * armScrewX, s * armScrewY, forkTop1 + 1 * mm),
                        "radius" : 1.7 * mm
                });
                fCylinder(context, id + ("armHead" ~ stag), {
                        "bottomCenter" : vector(sx * armScrewX, s * armScrewY, forkTop1 - armHeadDepth), "topCenter" : vector(sx * armScrewX, s * armScrewY, forkTop1 + 1 * mm),
                        "radius" : 2.9 * mm
                });
                forkCuts = concatenateArrays([forkCuts, [qCreatedBy(id + ("armScrew" ~ stag), EntityType.BODY), qCreatedBy(id + ("armHead" ~ stag), EntityType.BODY)]]);
                fCylinder(context, id + ("armInsert" ~ stag), {
                        "bottomCenter" : vector(sx * armScrewX, s * armScrewY, forkTop0 + slotDepth - definition.insertDepth),
                        "topCenter" : vector(sx * armScrewX, s * armScrewY, forkTop0 + slotDepth + 1 * mm),
                        "radius" : definition.insertHole / 2
                });
                thisArmCuts = append(thisArmCuts, qCreatedBy(id + ("armInsert" ~ stag), EntityType.BODY));
            }
            // Axle bearing: pressed in from the outside against a lip on the inside. The lip's hole
            // clears the inner ring and the journal's collar.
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
            thisArmCuts = concatenateArrays([thisArmCuts, [qCreatedBy(id + ("seat" ~ tag), EntityType.BODY),
                    qCreatedBy(id + ("lipHole" ~ tag), EntityType.BODY)]]);
            armCuts[s] = thisArmCuts;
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
        forkCuts = concatenateArrays([forkCuts, [qCreatedBy(id + "hexSeat", EntityType.BODY), qCreatedBy(id + "hexBore", EntityType.BODY)]]);
        // Over the 608 seat (the fork top prints upright) the slicer bridges the two steps (to the inner
        // ring's relief, then the hex bore). With floating-hole layers ticked: a slot as wide as the inner ring,
        // then a square (which also leaves the inner ring room to spin), then a slot and a square as
        // wide as the hex bore. Without: a plain relief over the inner ring.
        if (!definition.floatingHoleCuts)
        {
            fCylinder(context, id + "hexRaceRelief", {
                    "bottomCenter" : vector(0 * mm, 0 * mm, forkTop0 + B608_W - 0.1 * mm),
                    "topCenter" : vector(0 * mm, 0 * mm, forkTop0 + B608_W + 0.6 * mm),
                    "radius" : B608_INNER_RACE / 2
            });
            forkCuts = append(forkCuts, qCreatedBy(id + "hexRaceRelief", EntityType.BODY));
        }
        const seatTop = vector(0 * mm, 0 * mm, forkTop0 + B608_W);
        const seatR = (B608_OD + definition.seatOversize) / 2;
        const raceR = B608_INNER_RACE / 2;
        const boreR = hexCorner + 0.4 * mm;
        forkCuts = concatenateArrays([forkCuts, [
                bridgeLayer(context, definition, id + "seatBridge1", seatTop, vector(0, 0, 1), vector(1, 0, 0), seatR, raceR, definition.layerHeight),
                bridgeLayer(context, definition, id + "seatBridge2", seatTop + vector(0 * mm, 0 * mm, definition.layerHeight), vector(0, 0, 1), vector(1, 0, 0), raceR, raceR, definition.layerHeight),
                bridgeLayer(context, definition, id + "seatBridge3", seatTop + vector(0 * mm, 0 * mm, 2 * definition.layerHeight), vector(0, 0, 1), vector(0, 1, 0), raceR, boreR, definition.layerHeight),
                bridgeLayer(context, definition, id + "seatBridge4", seatTop + vector(0 * mm, 0 * mm, 3 * definition.layerHeight), vector(0, 0, 1), vector(0, 1, 0), boreR, boreR, definition.layerHeight)]]);
        // Over each arm slot: a slot across the pocket through both screw holes, then a square at each.
        for (var s in [-1, 1])
        {
            const slotTop = vector(0 * mm, s * armScrewY, forkTop0 + slotDepth);
            forkCuts = append(forkCuts, bridgeLayer(context, definition, id + ("slotBridge" ~ (s > 0 ? "P" : "N")), slotTop, vector(0, 0, 1), vector(1, 0, 0),
                    tongueHalfX + slotFit, 1.7 * mm, definition.layerHeight));
            for (var sx in [-1, 1])
            {
                forkCuts = append(forkCuts, bridgeLayer(context, definition, id + ("slotBridgeSq" ~ (s > 0 ? "P" : "N") ~ (sx > 0 ? "P" : "N")),
                        slotTop + vector(sx * armScrewX, 0 * mm, definition.layerHeight), vector(0, 0, 1), vector(1, 0, 0), 1.7 * mm, 1.7 * mm, definition.layerHeight));
            }
        }
        opBoolean(context, id + "forkCuts", { "tools" : qUnion(forkCuts), "targets" : fork, "operationType" : BooleanOperationType.SUBTRACTION });
        for (var s in [-1, 1])
        {
            opBoolean(context, id + ("armCuts" ~ (s > 0 ? "Pos" : "Neg")), { "tools" : qUnion(armCuts[s]), "targets" : arms[s],
                    "operationType" : BooleanOperationType.SUBTRACTION });
        }
        // Round off the corners: trim the fork top and arms to a circle that still leaves 1.5 mm of
        // wall around the axle bearing seats, so they sweep less as the module steers.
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
                "targets" : qUnion([fork, arms[-1], arms[1]]), "operationType" : BooleanOperationType.SUBTRACTION });
        setProperty(context, { "entities" : fork, "propertyType" : PropertyType.NAME, "value" : "Fork top" });
        setProperty(context, { "entities" : arms[-1], "propertyType" : PropertyType.NAME, "value" : "Fork arm -Y (gear side)" });
        setProperty(context, { "entities" : arms[1], "propertyType" : PropertyType.NAME, "value" : "Fork arm +Y" });

        // ---- Wheel halves and treads -------------------------------------------------------
        // Two printed halves, each with its own journal in its own arm. The -Y half (with the gear) carries
        // the axle tube across, under the pinion, to just short of the +Y wheel's side, where its dog tabs
        // fit notches in the +Y half and carry the drive to the +Y wheel. One M3 bolt right through the
        // axle, with a large washer on each bearing's inner ring and a nylock on one end, clamps both
        // inner rings and pulls the halves together over the tabs.
        const halfGap = 0.1 * mm;                           // each half stops this far short of the joint
        // Axle caps: printed top hats, one in each axle 608's bore from outside. Each barrel goes into the bore
        // (so each journal stops short by the barrel's length) and each flange clamps its bearing's inner ring.
        // The axle bolt's head sits in a pocket in the +Y cap, its top flush with the cap's face; the bolt runs right through
        // the axle into a heat-set insert in the -Y cap (threadlocker), so it clamps both inner rings and pulls
        // the halves together. The bolt is the longest common length that stops 0.5 mm short of the -Y cap's
        // outer face.
        // Normally a standard M3 x 5.7 insert flush with the -Y cap's face. With shortAxleInsert, a short insert
        // goes in from the flange side down to a shoulder at the barrel's end: the bolt's pull then presses the
        // insert onto the shoulder rather than leaning on its knurls.
        const capFlange = 1.8 * mm;                         // thick enough that an M3 x 50 fits with its head flush
        const capFlangeR = 5.5 * mm;                        // inside the inner ring (12 mm across), clear of the seals
        const capBarrel = 5 * mm;
        const capShoulder = 1 * mm;
        const capHeadR = 3 * mm;                            // +Y cap: the head's pocket (an M3 head is 5.5 across)
        const capOuterY = armOut + capFlange;
        const capInnerY = armOut - capBarrel;
        const seatY = capOuterY - 3 * mm;                   // under the bolt's head (+Y): its 3 mm head flush with the face
        const longScrew = screwSize(seatY + capOuterY - 0.5 * mm);
        const boltTipY = longScrew - seatY;                 // distance of the tip out along -Y
        const shortInsert = definition.shortAxleInsert == true;
        const shoulderOutY = shortInsert ? capInnerY + capShoulder : capOuterY - 5.7 * mm;    // the insert's inner end
        const capEngage = shortInsert ? 2.5 * mm : 3 * mm;  // least thread in the insert
        if (boltTipY - shoulderOutY < capEngage - 0.01 * mm || shoulderOutY < capInnerY ||
                armOut - 0.3 * mm - capBarrel < armIn + definition.wall + 1.5 * mm)
            throw regenError("The axle bolt (" ~ toString(roundToPrecision(longScrew / mm, 0)) ~ " mm) doesn't suit the axle caps: the wheel's width falls between common bolt lengths.", []);
        const jointY = dishPos - 1 * mm;                    // where the halves meet
        const tabLen = 3 * mm;
        const tabRIn = 2.5 * mm;
        const tabROut = definition.axleTubeRadius - 1.5 * mm;
        var halves = {};
        var treads = {};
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
            const wheel = revolvePolygon(context, id + ("wheel" ~ tag), axlePlane, points, axleAxis, "Wheel half");
            // TPU tread with the outer edge rounded off (as a chamfer here; fillet it in Onshape if you like).
            const round = min(definition.treadWidth, definition.treadThickness) * 0.75;
            const treadPoints = [
                    vector(s * t0, rimOuter), vector(s * t1, rimOuter), vector(s * t1, R - round),
                    vector(s * (t1 - round), R), vector(s * t0, R)
            ];
            const tpu = definition.tpuTread != false;
            treads[s] = revolvePolygon(context, id + ("tread" ~ tag), axlePlane, treadPoints, axleAxis, tpu ? "Tread (TPU)" : "Tread");
            if (!tpu)
            {
                // Hard plastic slips: cut lugs into it (it joins the wheel half below).
                var grooves = [];
                for (var k = 0; k < HARD_TREAD_LUGS.count; k += 1)
                {
                    const gid = id + ("lugGroove" ~ tag ~ toString(k));
                    fCuboid(context, gid, {
                            "corner1" : vector(-HARD_TREAD_LUGS.width / 2, s * (t0 - 0.5 * mm), axleZ + R - HARD_TREAD_LUGS.depth),
                            "corner2" : vector(HARD_TREAD_LUGS.width / 2, s * (t1 + 0.5 * mm), axleZ + R + 1 * mm)
                    });
                    opTransform(context, id + ("lugTurn" ~ tag ~ toString(k)), { "bodies" : qCreatedBy(gid, EntityType.BODY),
                            "transform" : rotationAround(axleAxis, k * 360 * degree / HARD_TREAD_LUGS.count) });
                    grooves = append(grooves, qCreatedBy(gid, EntityType.BODY));
                }
                opBoolean(context, id + ("lugCut" ~ tag), { "tools" : qUnion(grooves), "targets" : treads[s],
                        "operationType" : BooleanOperationType.SUBTRACTION });
            }
            // This half of the axle tube (under the pinion), then a collar that presses on the 608's
            // inner ring and an 8 mm journal through it, bored for the axle bolt, whose washer clamps the
            // inner ring from outside. The journal stops 0.3 mm short of
            // the bearing's outer face, so the washer clamps the inner ring rather than the plastic.
            // The tube flares into the wheel's side with a 45 degree chamfer rather than a sharp corner.
            const flare = 1.5 * mm;
            const tr = definition.axleTubeRadius;
            var tubePts = [];
            if (s < 0)
            {
                // From the -Y wheel's side right across to the joint.
                tubePts = [vector(-hubOut, 0 * mm), vector(jointY - halfGap, 0 * mm), vector(jointY - halfGap, tr),
                        vector(-(dish - flare), tr), vector(-dish, tr + flare), vector(-hubOut, tr + flare)];
            }
            else
            {
                // A short stub from the joint into the +Y wheel's side, flaring as it goes.
                const y0 = jointY + halfGap;
                tubePts = [vector(y0, 0 * mm), vector(hubOut, 0 * mm), vector(hubOut, tr + flare), vector(dish, tr + flare),
                        vector(y0, max(tr, tr + flare - (dish - y0)))];
            }
            const tube = revolvePolygon(context, id + ("axleTube" ~ tag), axlePlane, tubePts, axleAxis, "Axle tube");
            const journalEnd = armOut - 0.3 * mm - capBarrel;
            const journal = revolvePolygon(context, id + ("journal" ~ tag), axlePlane, [
                    vector(s * (hubOut - 0.5 * mm), 0 * mm), vector(s * journalEnd, 0 * mm),
                    vector(s * journalEnd, definition.journalDiameter / 2),
                    vector(s * (armIn + definition.wall + 0.3 * mm), definition.journalDiameter / 2),
                    vector(s * (armIn + definition.wall), definition.journalDiameter / 2 + 0.3 * mm),   // under the ring's bore chamfer
                    vector(s * (armIn + definition.wall), definition.collarRadius),
                    vector(s * (hubOut + 1 * mm), definition.collarRadius),
                    vector(s * hubOut, definition.collarRadius + 1 * mm),       // 45 degree chamfer into the side
                    vector(s * (hubOut - 0.5 * mm), definition.collarRadius + 1 * mm)
            ], axleAxis, "Journal");
            const half = definition.tpuTread != false ? qUnion([wheel, tube, journal]) : qUnion([wheel, tube, journal, treads[s]]);
            opBoolean(context, id + ("halfUnion" ~ tag), { "tools" : half, "operationType" : BooleanOperationType.UNION });
            // A clearance hole right through for the axle bolt.
            fCylinder(context, id + ("pilot" ~ tag), {
                    "bottomCenter" : vector(0 * mm, s > 0 ? jointY - 1 * mm : -(armOut + 1 * mm), axleZ),
                    "topCenter" : vector(0 * mm, s > 0 ? armOut + 1 * mm : jointY + 1 * mm, axleZ),
                    "radius" : 1.7 * mm
            });
            opBoolean(context, id + ("pilotCut" ~ tag), { "tools" : qCreatedBy(id + ("pilot" ~ tag), EntityType.BODY), "targets" : half,
                    "operationType" : BooleanOperationType.SUBTRACTION });
            halves[s] = half;
        }
        // Dog tabs: three on the -Y half reaching into notches in the +Y half.
        var tabs = [];
        var notches = [];
        for (var i = 0; i < 3; i += 1)
        {
            const a0 = i * 120 * degree - 25 * degree;
            tabs = append(tabs, sectorPrism(context, id + ("tab" ~ toString(i)), axleZ, jointY - halfGap - 0.01 * mm, tabLen + halfGap,
                    tabRIn, tabROut, a0, a0 + 50 * degree));
            notches = append(notches, sectorPrism(context, id + ("notch" ~ toString(i)), axleZ, jointY, tabLen + 0.4 * mm,
                    tabRIn - 0.2 * mm, tabROut + 0.2 * mm, a0 - 4 * degree, a0 + 54 * degree));
        }
        // (A union joins everything in "tools"; it ignores "targets". After it, a query over all the
        // pieces finds the merged body, whichever piece's identity it kept.)
        halves[-1] = qUnion([halves[-1], qUnion(tabs)]);
        opBoolean(context, id + "tabsOn", { "tools" : halves[-1], "operationType" : BooleanOperationType.UNION });
        opBoolean(context, id + "notchesIn", { "tools" : qUnion(notches), "targets" : halves[1], "operationType" : BooleanOperationType.SUBTRACTION });

        // The axle caps (see capFlange): flange and barrel, a clearance hole right through; the -Y one has the
        // insert's pocket, the +Y one the head's.
        var axleCaps = {};
        for (var s in [-1, 1])
        {
            const tag = s > 0 ? "Pos" : "Neg";
            fCylinder(context, id + ("capBarrel" ~ tag), { "bottomCenter" : vector(0 * mm, s * capInnerY, axleZ), "topCenter" : vector(0 * mm, s * (armOut + 0.01 * mm), axleZ),
                    "radius" : definition.journalDiameter / 2 - 0.05 * mm });
            fCylinder(context, id + ("capFlange" ~ tag), { "bottomCenter" : vector(0 * mm, s * armOut, axleZ), "topCenter" : vector(0 * mm, s * capOuterY, axleZ), "radius" : capFlangeR });
            const cap = qUnion([qCreatedBy(id + ("capBarrel" ~ tag), EntityType.BODY), qCreatedBy(id + ("capFlange" ~ tag), EntityType.BODY)]);
            opBoolean(context, id + ("capJoin" ~ tag), { "tools" : cap, "operationType" : BooleanOperationType.UNION });
            fCylinder(context, id + ("capClear" ~ tag), { "bottomCenter" : vector(0 * mm, s * (capInnerY - 0.1 * mm), axleZ), "topCenter" : vector(0 * mm, s * (capOuterY + 0.1 * mm), axleZ),
                    "radius" : 1.7 * mm });
            const pocketR = s > 0 ? capHeadR : definition.insertHole / 2;
            const pocketY = s > 0 ? seatY : shoulderOutY;
            fCylinder(context, id + ("capPocket" ~ tag), { "bottomCenter" : vector(0 * mm, s * pocketY, axleZ), "topCenter" : vector(0 * mm, s * (capOuterY + 0.1 * mm), axleZ),
                    "radius" : pocketR });
            opBoolean(context, id + ("capCut" ~ tag), { "tools" : qUnion([qCreatedBy(id + ("capClear" ~ tag), EntityType.BODY), qCreatedBy(id + ("capPocket" ~ tag), EntityType.BODY)]),
                    "targets" : cap, "operationType" : BooleanOperationType.SUBTRACTION });
            setProperty(context, { "entities" : cap, "propertyType" : PropertyType.NAME,
                    "value" : s > 0 ? "Axle cap +Y (the axle bolt's head flush in it)" :
                    (shortInsert ? "Axle cap -Y (short M3 insert down to its shoulder)" : "Axle cap -Y (M3 insert flush with its face)") });
            axleCaps[s] = cap;
        }

        // ---- Bevel gears (straight teeth, Tredgold's approximation) -----------------------------
        // Each tooth outline is an involute spur tooth of the equivalent ("virtual") gear on the
        // back cone, laid on the heel plane and lofted towards the cone apex, so every line of
        // every tooth runs to the apex. The pinion has a tooth centred on the line where the two
        // pitch cones touch (towards -Y) and the gear a gap there, so they mesh as generated.
        const apex = vector(0 * mm, 0 * mm, axleZ);
        // Behind the heel, the gear's teeth carry straight on out to the wheel's side, so there's no
        // overhanging pocket behind them to print.
        const gearTeethBody = bevelGear(context, id + "gear", apex, vector(0, -1, 0), vector(0, 0, 1), definition.gearTeeth, gg,
                m, -xs, toeFraction, 180 * degree / definition.gearTeeth, definition.bevelBacklash, dishNeg - rp + 0.2 * mm);
        const gearBack = qCreatedBy(id + "gear" + "back", EntityType.BODY);
        // The gear is printed as part of the -Y wheel half (it overlaps that half's axle tube).
        // (No separate back disc: its edge would sit exactly on the extended teeth's roots and touch
        // them only along lines, which Onshape can't union.)
        halves[-1] = qUnion([halves[-1], gearTeethBody, gearBack]);
        opBoolean(context, id + "gearIntoWheel", { "tools" : halves[-1], "operationType" : BooleanOperationType.UNION });
        // The gear's back (its teeth carried out to the wheel's side) fills in round the axis: bore the axle
        // bolt's hole through again, now that the gear is on.
        fCylinder(context, id + "pilotAgain", { "bottomCenter" : vector(0 * mm, -(armOut + 1 * mm), axleZ), "topCenter" : vector(0 * mm, armOut + 1 * mm, axleZ),
                "radius" : 1.7 * mm });
        opBoolean(context, id + "pilotAgainCut", { "tools" : qCreatedBy(id + "pilotAgain", EntityType.BODY), "targets" : qUnion([halves[-1], halves[1]]),
                "operationType" : BooleanOperationType.SUBTRACTION });
        setProperty(context, { "entities" : halves[-1], "propertyType" : PropertyType.NAME,
                "value" : "Wheel half -Y (with the " ~ toString(definition.gearTeeth) ~ "T bevel gear and the dog tabs)" });
        setProperty(context, { "entities" : halves[1], "propertyType" : PropertyType.NAME, "value" : "Wheel half +Y" });

        // Pinion on the hex shaft: heel at axleZ + rg, toe nearer the apex, a back disc up to pinionBackZ.
        const pinionToeZ = axleZ + rg * toeFraction;
        const pinionTeethBody = bevelGear(context, id + "pinion", apex, vector(0, 0, 1), vector(0, -1, 0), definition.pinionTeeth, gp,
                m, xs, toeFraction, 0 * degree, definition.bevelBacklash, 0 * mm);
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
        // The lip under the 608's inner ring: chamfered underneath at OVERHANG so it prints without supports.
        const flangeR = B608_INNER_RACE / 2 - 1 * mm;
        const flangeT = 0.6 * mm;
        const wheelTop = definition.wheelDiameter;
        const flangeBottom = forkTop0 - flangeT;
        const flangeCone = flangeBottom - (flangeR - spacerNarrowR) * tan(OVERHANG);
        if (flangeCone - wheelTop < 0.4 * mm)
            throw regenError("No room for the spacer's lip between the wheels and the 608: increase the gap.", ["gap"]);
        const insideRim = rimInner - gap;
        var wideTop = pinionBackZ;
        if (insideRim > wideR)
            wideTop = max(pinionBackZ, min(flangeCone, axleZ + sqrt(insideRim * insideRim - wideR * wideR)));
        var spacerPoints = [vector(0 * mm, pinionBackZ)];
        if (wideTop > pinionBackZ)
            spacerPoints = concatenateArrays([spacerPoints, [vector(wideR, pinionBackZ), vector(wideR, wideTop)]]);
        spacerPoints = concatenateArrays([spacerPoints, [
                vector(spacerNarrowR, wideTop), vector(spacerNarrowR, flangeCone),
                vector(flangeR, flangeBottom), vector(flangeR, forkTop0), vector(0 * mm, forkTop0)]]);
        const spacer = revolvePolygon(context, id + "pinionSpacer", steerPlane, spacerPoints, zAxis, "Pinion spacer");

        // ---- Drive shaft sleeve (hex inside, 608 bore outside) ---------------------------------
        const shaftSleeve = revolvePolygon(context, id + "shaftSleeve", steerPlane, [
                vector(0 * mm, forkTop0), vector(definition.sleeveDiameter / 2, forkTop0),
                vector(definition.sleeveDiameter / 2, forkTop0 + B608_W), vector(0 * mm, forkTop0 + B608_W)
        ], zAxis, "Hex sleeve (drive shaft)");

        // ---- Hex bore through the pinion, the spacer and the sleeve ----------------------------------
        const shaftHex = hexPrism(context, id + "shaftHexTool", vector(0 * mm, 0 * mm, pinionToeZ - 5 * mm),
                vector(0, 0, 1), definition.tubeTop - pinionToeZ + 10 * mm, hexTool, definition.hexRelief);
        opBoolean(context, id + "shaftHexCut", {
                "tools" : shaftHex,
                "targets" : qUnion([pinion, spacer, shaftSleeve]),
                "operationType" : BooleanOperationType.SUBTRACTION
        });
        // Pinion, spacer and sleeve print as one part: it goes into the wheel with the pinion, and the
        // sleeve end slides up into the fork-top 608 as the wheel assembly goes up into the fork.
        const pinionPart = qUnion([pinion, spacer, shaftSleeve]);
        opBoolean(context, id + "pinionOnePiece", { "tools" : pinionPart, "operationType" : BooleanOperationType.UNION });
        setProperty(context, { "entities" : pinionPart, "propertyType" : PropertyType.NAME,
                "value" : "Bevel pinion + spacer + 608 sleeve (" ~ toString(definition.pinionTeeth) ~ "T, one print)" });

        // ---- Reference shafts ----------------------------------------------------------------------
        if (definition.showShafts)
        {
            const shaft = hexPrism(context, id + "shaft", vector(0 * mm, 0 * mm, pinionToeZ),
                    vector(0, 0, 1), definition.tubeTop + 30 * mm - pinionToeZ, definition.hexAcrossFlats, 0 * mm);   // to about the drive pulley's clamp
            setProperty(context, { "entities" : shaft, "propertyType" : PropertyType.NAME, "value" : "Drive shaft (5 mm hex)" });
            setProperty(context, { "entities" : shaft, "propertyType" : PropertyType.APPEARANCE, "value" : COTS_ALUMINIUM });
        }

        // ---- Mate connectors for the bought parts (Z points into the part; flip in the mate if needed) ----
        for (var s in [-1, 1])
        {
            const tag = s > 0 ? "Pos" : "Neg";
            // Axle 608: on the lip, the bearing goes outward from here.
            addMate(context, id + ("mate608" ~ tag), vector(0 * mm, s * (armIn + definition.wall), axleZ),
                    vector(1, 0, 0), vector(0, s, 0), arms[s], "608 axle bearing (" ~ (s > 0 ? "+Y" : "-Y") ~ " arm)");
            // Axle cap: its flange on the bearing's outer face, pointing out of the fork.
            addMate(context, id + ("mateWasher" ~ tag), vector(0 * mm, s * armOut, axleZ),
                    vector(1, 0, 0), vector(0, s, 0), halves[s], s > 0 ? "Axle cap +Y (the axle bolt's head flush in it)" :
                    "Axle cap -Y (the axle bolt's insert)");
            // Axle axis pair for a revolute between this arm and its wheel half.
            addMate(context, id + ("mateAxleArm" ~ tag), vector(0 * mm, 0 * mm, axleZ), vector(1, 0, 0), vector(0, 1, 0), arms[s],
                    "Axle axis (arm side)");
            addMate(context, id + ("mateAxleHalf" ~ tag), vector(0 * mm, 0 * mm, axleZ), vector(1, 0, 0), vector(0, 1, 0), halves[s],
                    "Axle axis (wheel half side)");
            // Arm to fork top: inserts in the tongue (the screws come down through the plate).
            for (var sx in [-1, 1])
            {
                addMate(context, id + ("mateArmInsert" ~ tag ~ (sx > 0 ? "P" : "N")), vector(sx * armScrewX, s * armScrewY, forkTop0 + slotDepth),
                        vector(1, 0, 0), vector(0, 0, -1), arms[s], "M3 insert (arm to fork top)");
            }
        }
        addMate(context, id + "mate608Top", vector(0 * mm, 0 * mm, forkTop0 + B608_W), vector(1, 0, 0), vector(0, 0, -1),
                fork, "608 drive shaft bearing (top of its seat, bearing goes down)");
        addMate(context, id + "mate6003", vector(0 * mm, 0 * mm, forkTop1 + SHOULDER_HEIGHT), vector(1, 0, 0), vector(0, 0, 1),
                fork, "Lower 6003 (on the fork's ring)");
        // ---- COTS parts (simplified, for the picture) ----
        if (definition.includeCots == true)
        {
            for (var s in [-1, 1])
            {
                const tag = s > 0 ? "Pos" : "Neg";
                const out = vector(0, s, 0);
                cotsRing(context, id + ("cots608" ~ tag), vector(0 * mm, s * (armIn + definition.wall), axleZ), out, B608_OD, 8 * mm, B608_W, "608 bearing", COTS_STEEL);
                if (s > 0)
                {
                    cotsScrew(context, id + "cotsAxleBolt", vector(0 * mm, seatY, axleZ), -out, longScrew);
                }
                else
                {
                    if (shortInsert)
                        cotsRing(context, id + "cotsAxleInsert", vector(0 * mm, -(shoulderOutY + 3 * mm), axleZ), out * -1, 4.6 * mm, 3 * mm, 3 * mm,
                                "M3 x 3 heat-set insert", COTS_BRASS);
                    else
                        cotsInsert(context, id + "cotsAxleInsert", vector(0 * mm, -capOuterY, axleZ), out * -1);
                }
                for (var sx in [-1, 1])
                {
                    const st = tag ~ (sx > 0 ? "P" : "N");
                    cotsInsert(context, id + ("cotsArmInsert" ~ st), vector(sx * armScrewX, s * armScrewY, forkTop0 + slotDepth), vector(0, 0, -1));
                    cotsScrew(context, id + ("cotsArmScrew" ~ st), vector(sx * armScrewX, s * armScrewY, forkTop1 - armHeadDepth), vector(0, 0, -1),
                            screwSize(forkTop1 - armHeadDepth - forkTop0 - slotDepth + 5 * mm));
                }
            }
            cotsRing(context, id + "cots608Top", vector(0 * mm, 0 * mm, forkTop0 + B608_W), vector(0, 0, -1), B608_OD, 8 * mm, B608_W, "608 bearing", COTS_STEEL);
        }
        // Pairs for revolute mates between groups (each pair is at the same point, same Z):
        // wheel on the fork's axle, and the drive shaft (pinion group) in the fork.
        addMate(context, id + "mateShaftFork", vector(0 * mm, 0 * mm, pinionToeZ), vector(1, 0, 0), vector(0, 0, 1), fork,
                "Drive shaft axis (fork side; pairs with the shaft connector on the pinion)");
        addMate(context, id + "mateShaft", vector(0 * mm, 0 * mm, pinionToeZ), vector(1, 0, 0), vector(0, 0, 1),
                pinionPart, "Hex shaft bottom end (flush with the pinion toe, a flat facing X)");

        const steerSweep = max(forkSweep, max(sqrt(R * R + t1 * t1), sqrt(rimInner * rimInner + hubOut * hubOut)));
        // Print orientations (rotations about the origin; the layout then sets each part down on the bed).
        // The fork top (with the pulley the housing adds) is joined later, so the housing lists it.
        const xAxisLine = line(origin, vector(1, 0, 0));
        const printList = [
                { "part" : arms[-1], "rotation" : rotationAround(xAxisLine, -90 * degree), "name" : "arm -Y: inner face down, bearing seat opening up" },
                { "part" : arms[1], "rotation" : rotationAround(xAxisLine, 90 * degree), "name" : "arm +Y: inner face down, bearing seat opening up" },
                { "part" : qUnion([halves[-1], treads[-1]]), "rotation" : rotationAround(xAxisLine, 90 * degree),
                  "name" : "wheel half -Y: journal down, gear teeth up (supports under the side)" },
                { "part" : qUnion([halves[1], treads[1]]), "rotation" : rotationAround(xAxisLine, -90 * degree),
                  "name" : "wheel half +Y: journal down (supports under the side)" },
                { "part" : pinionPart, "rotation" : identityTransform(), "name" : "pinion part: pinion toe down (brim), teeth need no supports" },
                { "part" : axleCaps[-1], "rotation" : rotationAround(xAxisLine, 90 * degree), "name" : "axle cap -Y: flange down" },
                { "part" : axleCaps[1], "rotation" : rotationAround(xAxisLine, -90 * degree), "name" : "axle cap +Y: flange down" }
        ];
        return {
                "print" : printList,
                "fork" : fork,
                "lowerZ" : forkTop1 + SHOULDER_HEIGHT,
                "bottomZ" : forkTop0,                 // lowest point of the fork top, on the bed when printed upright
                "sweep" : steerSweep,
                "shaftBottom" : pinionToeZ,
                "vars" : {
                        "axleBolt" : longScrew,
                        "armScrew" : screwSize(forkTop1 - armHeadDepth - forkTop0 - slotDepth + 5 * mm) }
        };
}

/** The fixed part, around the fork made by swervoFork. Returns its parts' print orientations and an info string. */
function swervoHousing(context is Context, id is Id, definition is map, forkOut is map) returns map
{
        const mm = millimeter;
        const lowerZ = definition.lowerBearingZ;
        const lip = definition.lip;
        const seatR = (B6003_OD + definition.seatOversize) / 2;
        const lipHoleR = B6003_INNER_RING_OD / 2 + 0.5 * mm;      // clears the spinning inner ring (upper 6003)

        // ---- Steering pulley level --------------------------------------------------------
        const flange = 1.5 * mm;
        const pulleyPd = definition.modulePulleyTeeth * GT2_PITCH / PI;
        const servoPd = definition.servoPulleyTeeth * GT2_PITCH / PI;
        const lowerPlateTop = lowerZ + B6003_W + lip;
        // The servo pulley's base (with the horn pocket) hangs below the teeth; keep all of it above
        // the lower plate, (a bigger servo pulley would reach in over the plate).
        const pulleyBottom = lowerPlateTop + 1 * mm + definition.hornThickness + 0.8 * mm;   // toothed part starts here
        const pulleyTop = pulleyBottom + definition.beltWidth + 2 * flange;
        const topZ = definition.topPlateZ;
        const topPlateTop = topZ + definition.topPlateThickness;
        const mountZ = topPlateTop - definition.motorWeb;            // gearbox mounting face
        // The module pulley is printed as part of the fork, over the lower 6003 (dropped in mid-print), so the
        // lower plate goes on over the pulley: its lip hole clears the pulley's flange and still bears on the
        // bearing's outer ring (whose face starts about 14.7 mm from the axis on a 6003).
        const moduleFlR = (definition.modulePulleyTeeth * GT2_PITCH / PI - 0.508 * mm) / 2 + 1.8 * mm;
        const lowerLipHoleR = max(lipHoleR, moduleFlR + 1 * mm);
        if (lowerLipHoleR > 14.7 * mm)
            throw regenError("The module pulley is too big for the lower plate to go on over it and still hold the 6003's outer ring.",
                ["modulePulleyTeeth"]);
        // Above the teeth the module pulley has no flat flange: a slope at OVERHANG starts just inside the
        // groove bottoms and widens out to the flange radius (the belt can ride up it a little).
        const moduleSlopeR0 = (definition.modulePulleyTeeth * GT2_PITCH / PI - 0.508 * mm) / 2 - 0.75 * mm - 0.2 * mm;
        const modulePulleyTop = pulleyTop - flange + (moduleFlR - moduleSlopeR0) * tan(OVERHANG) + 0.5 * mm;
        if (modulePulleyTop + 1 * mm > topZ)
            throw regenError("The steering pulley doesn't fit under the top plate: raise the top plate.", ["topPlateZ"]);
        // Centre of the top plate, top down: the drive shaft's 608 (flush with the top), a lip, then the
        // upper 6003 in a boss hanging under the plate. The swivel tube stops at the 6003's top.
        const upperZ1 = topPlateTop - B608_W - lip;                  // top of the upper 6003 (and of the tube)
        const upperZ0 = upperZ1 - B6003_W;
        if (upperZ1 < topZ + 1 * mm)
            throw regenError("The top plate is too thin for the drive shaft's 608 and its lip.", ["topPlateThickness"]);
        if (upperZ0 < modulePulleyTop + 1 * mm)
            throw regenError("The upper 6003's boss would hit the steering pulley: raise the top plate.", ["topPlateZ"]);

        // ---- Motor and servo positions -------------------------------------------------------
        // Drive: GT2 belt between equal pulleys on the motor and the hex shaft. The motor sits where the
        // belt is just snug, and slides motorSlide either way (slots in the top plate) to tension it.
        const drivePd = definition.drivePulleyTeeth * GT2_PITCH / PI;
        const driveC = (definition.driveBelt - PI * drivePd) / 2;
        const motorXY = vector(driveC * cos(definition.motorAngle), driveC * sin(definition.motorAngle));
        const motorClear = driveC - definition.motorSlide - definition.motorDiameter / 2 - definition.sweepRadius;
        if (motorClear < 1 * mm)
            throw regenError("The motor would hit the wheels as they steer (" ~ toString(roundToPrecision(motorClear / mm, 1)) ~
                " mm): use fewer drive pulley teeth or a longer drive belt.", []);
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
            throw regenError("The servo pulley is bigger than the bracket leaves room for.", []);
        const maxServoPd = definition.maxServoPulleyTeeth * GT2_PITCH / PI;
        const maxServoFl = (maxServoPd - 0.508 * mm) / 2 + 1.8 * mm;          // flange radius of the biggest pulley

        // ---- Lower plate (with posts up to the top plate) -----------------------------------------
        // Posts on a circle at postAngles; the lower plate is a disc round the 6003 with a spoke out to each post.
        const postR = 5 * mm;
        const spokeHalf = postR;                                    // spokes no wider than the posts
        const discR = seatR + 4 * mm;
        var posts = [];
        for (var a in definition.postAngles)
            posts = append(posts, vector(definition.postRadius * cos(a), definition.postRadius * sin(a)));
        const plateReach = definition.postRadius + postR + 2 * mm;
        // The lower plate sits at the height of the servo's and motor's upper bodies: keep its disc and
        // spokes clear of both (the servo slid all the way in), and the posts clear of the belt (both
        // ratios the bracket allows, slid in and out), the servo pulley and the motor.
        const sa0 = definition.servoAngle;
        const servoIn = definition.servoDistance - travel;
        // Servo body along the bracket's local Y: from servoBodyStart to servoBodyStart + servoLength.
        const servoBodyStart = definition.servoTowardMotor ? definition.servoShaftOffset - definition.servoLength : -definition.servoShaftOffset;
        var servoBodyPts = [];
        for (var i = 0; i <= 10; i += 1)
        {
            for (var e in [[0, i / 10], [1, i / 10], [i / 10, 0], [i / 10, 1]])
            {
                const lx = servoIn - definition.servoWidth / 2 + e[0] * definition.servoWidth;
                const ly = servoBodyStart + e[1] * definition.servoLength;
                servoBodyPts = append(servoBodyPts, vector(lx * cos(sa0) - ly * sin(sa0), lx * sin(sa0) + ly * cos(sa0)));
            }
        }
        var postClear = 1000 * mm;
        var plateClear = 1000 * mm;
        for (var p in posts)
        {
            const lx = p[0] * cos(sa0) + p[1] * sin(sa0);
            const ly = -p[0] * sin(sa0) + p[1] * cos(sa0);
            for (var spd in [servoPd, maxServoPd])
            {
                for (var cc in [c - travel, c + travel])
                {
                    postClear = min(postClear, beltPointClearance(lx, ly, pulleyPd / 2, spd / 2, cc) - postR - 1.1 * mm);
                    postClear = min(postClear, sqrt((lx - cc) * (lx - cc) + ly * ly) - postR - ((spd - 0.508 * mm) / 2 + 1.8 * mm));
                }
            }
            plateClear = min(plateClear, segmentDistance(motorXY, vector(0 * mm, 0 * mm), p) - spokeHalf - definition.motorDiameter / 2);
            plateClear = min(plateClear, norm(p - motorXY) - postR - definition.motorDiameter / 2);
            for (var q in servoBodyPts)
                plateClear = min(plateClear, segmentDistance(q, vector(0 * mm, 0 * mm), p) - spokeHalf);
        }
        plateClear = min(plateClear, norm(motorXY) - discR - definition.motorDiameter / 2);
        for (var q in servoBodyPts)
            plateClear = min(plateClear, norm(q) - discR);
        for (var p in posts)
        {
            if (norm(p) - postR < seatR + 4 * mm + 1 * mm)
                throw regenError("A post would hit the 6003 bosses: increase postRadius.", ["postRadius"]);
        }
        if (postClear < 1 * mm)
            throw regenError("A post would hit the steering belt or the servo pulley (" ~
                toString(roundToPrecision(postClear / mm, 1)) ~ " mm): change postAngles or postRadius.", []);
        if (plateClear < 1 * mm)
            throw regenError("The lower plate or a post would hit the motor or the servo (" ~
                toString(roundToPrecision(plateClear / mm, 1)) ~ " mm): change postAngles or postRadius.", []);
        fCylinder(context, id + "lowerPlate", {
                "bottomCenter" : vector(0 * mm, 0 * mm, lowerZ), "topCenter" : vector(0 * mm, 0 * mm, lowerPlateTop),
                "radius" : discR
        });
        var lowerParts = [qCreatedBy(id + "lowerPlate", EntityType.BODY)];
        var postHoles = [];
        var topPostHoles = [];
        for (var postIdx = 0; postIdx < size(posts); postIdx += 1)
        {
            const tag = "post" ~ toString(postIdx);
            const px = posts[postIdx][0];
            const py = posts[postIdx][1];
            // Spoke from the disc out to the post.
            const pa = definition.postAngles[postIdx];
            const spokeId = id + (tag ~ "Spoke");
            const spokeSketch = newSketchOnPlane(context, spokeId + "sketch", { "sketchPlane" :
                    plane(vector(0 * mm, 0 * mm, lowerZ), vector(0, 0, 1), vector(cos(pa), sin(pa), 0)) });
            skRectangle(spokeSketch, "spoke", { "firstCorner" : vector(0 * mm, -spokeHalf),
                    "secondCorner" : vector(definition.postRadius, spokeHalf) });
            skSolve(spokeSketch);
            opExtrude(context, spokeId, { "entities" : qSketchRegion(spokeId + "sketch"), "direction" : vector(0, 0, 1),
                    "endBound" : BoundingType.BLIND, "endDepth" : lowerPlateTop - lowerZ });
            opDeleteBodies(context, spokeId + "deleteSketch", { "entities" : qCreatedBy(spokeId + "sketch", EntityType.BODY) });
            lowerParts = append(lowerParts, qCreatedBy(spokeId, EntityType.BODY));
            fCylinder(context, id + (tag ~ "Foot"), {
                    "bottomCenter" : vector(px, py, lowerZ), "topCenter" : vector(px, py, lowerPlateTop),
                    "radius" : postR
            });
            lowerParts = append(lowerParts, qCreatedBy(id + (tag ~ "Foot"), EntityType.BODY));
            fCylinder(context, id + tag, {
                    "bottomCenter" : vector(px, py, lowerPlateTop - 1 * mm),
                    "topCenter" : vector(px, py, topZ),
                    "radius" : postR
            });
            lowerParts = append(lowerParts, qCreatedBy(id + tag, EntityType.BODY));
            fCylinder(context, id + (tag ~ "Insert"), {
                    "bottomCenter" : vector(px, py, topZ - definition.insertDepth),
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
                "radius" : lowerLipHoleR
        });
        const lipBridges = [
                bridgeLayer(context, definition, id + "lipBridge1", vector(0 * mm, 0 * mm, lowerZ + B6003_W), vector(0, 0, 1), vector(1, 0, 0), seatR, lowerLipHoleR, definition.layerHeight),
                bridgeLayer(context, definition, id + "lipBridge2", vector(0 * mm, 0 * mm, lowerZ + B6003_W + definition.layerHeight), vector(0, 0, 1), vector(1, 0, 0),
                        lowerLipHoleR, lowerLipHoleR, definition.layerHeight)];
        opBoolean(context, id + "lowerCuts", {
                "tools" : qUnion(concatenateArrays([[qCreatedBy(id + "lowerSeat", EntityType.BODY), qCreatedBy(id + "lowerLipHole", EntityType.BODY)], postHoles, lipBridges])),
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
        // Local +Y is a quarter turn on from the servo's direction, which is away from the motor when
        // servoAngle = motorAngle + 90: servoTowardMotor runs the body along local -Y instead.
        const yEndA = servoBodyStart;                                 // body from yEndA to yEndB
        const yEndB = servoBodyStart + definition.servoLength;
        const yMid = (yEndA + yEndB) / 2;
        // The round horn goes on the spline first; the pulley sits over it (horn in a pocket underneath).
        const splineTop = pulleyBottom - definition.hornThickness - 0.8 * mm;
        const mountTop = splineTop + definition.hornThickness - definition.hornTopAboveTabs;   // tabs rest on this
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
        // ---- The servo pulley's top runs in a 608 (the belt pulls the pulley sideways: with the servo's own bearing below
        // and this one above it can't tilt, so the magnet stays centred under the AS5600's chip). The 608 sits in a separate
        // bearing cap that goes on after the servo is bolted in: the 608 presses into the cap from below (a lip on top),
        // the pulley's boss slides up into the 608, and the AS5600 board sits chip-down on four pads on the cap, located by
        // pins in its own holes, with the magnet in the boss's tip just under the chip. A plate over the board's back holds
        // it down; two countersunk M3s go down through the plate, two posts on the cap and the cap into inserts in two
        // shelves on the bracket's back wall. (The board's own holes are too close to the 608 to screw through.) ----
        const sensorHalf = definition.sensorHoleSpacing / 2;
        const capBottom = pulleyTop + 0.5 * mm;                       // the 608's underside
        const brgTop = capBottom + B608_W;
        const capTop = brgTop + 1.5 * mm;                             // its lip
        const padH = 2.5 * mm;                                        // the board's chip side clears the cap by this (parts, solder)
        const boardUnder = capTop + padH;
        const boardBack = boardUnder + definition.sensorBoard;
        const bulgeTop = boardUnder - definition.sensorChip - definition.magnetGap;   // the boss's tip, the magnet just under it
        const bulgeR = B608_BORE / 2 - 0.05 * mm;                     // the pulley's boss: a sliding fit in the 608's bore
        const clampT = 2.5 * mm;
        // the cap's screws: countersunk, through the plate, the posts and the cap, and about 4.5 mm into the inserts
        const capScrewLength = screwSizeUp(clampT + (boardBack - capBottom) + 4.5 * mm);
        if (capScrewLength - clampT - (boardBack - capBottom) > definition.insertDepth - 0.5 * mm)
            throw regenError("The bearing cap's screws would bottom out in their inserts.", []);
        setVariable(context, "swervo_capScrew", capScrewLength);
        if (bulgeTop < brgTop + 0.5 * mm)
            throw regenError("The servo pulley's boss wouldn't reach up through the 608 to the AS5600.", []);
        if (boardBack + clampT > topZ - 0.3 * mm)
            throw regenError("No room for the 608, the AS5600 and its clamp plate over the servo pulley: raise the top plate.", ["topPlateZ"]);
        if (definition.magnetDia / 2 + 0.1 * mm > bulgeR - 0.8 * mm)
            throw regenError("The magnet is too big for the servo pulley's boss (it runs in the 608's 8 mm bore).", ["magnetDia"]);
        const capSeatR = (B608_OD + definition.seatOversize) / 2;
        const capX0 = d - capSeatR - 1.5 * mm;
        const capX1 = wallIn - 0.2 * mm;
        const capScrewX = wallIn - 4 * mm;
        const capScrewY = sensorHalf + 9.5 * mm;                      // outside the board and the seat
        const capHalfY = capScrewY + 3.5 * mm;
        if (norm(vector(capScrewX - d, capScrewY)) < capSeatR + 2.5 * mm)
            throw regenError("The bearing cap's screws would run into the 608.", []);
        // the shelves the cap sits on (on the far side of the pulley from the belt), each with an insert from the top
        var capShelves = [];
        for (var sy in [-1, 1])
        {
            const shid = id + ("capShelf" ~ (sy > 0 ? "P" : "N"));
            fCuboid(context, shid, {
                    "corner1" : vector(capScrewX - 4 * mm, sy * capScrewY - 4 * mm, capBottom - definition.insertDepth - 2 * mm),
                    "corner2" : vector(wallIn + 0.5 * mm, sy * capScrewY + 4 * mm, capBottom)
            });
            capShelves = append(capShelves, qCreatedBy(shid, EntityType.BODY));
        }
        // Two keys on top of the back wall, along the slide, run in grooves in the top plate's underside, so the
        // bracket slides straight in and out when the belt is tensioned (the screws only clamp it). They're
        // well apart (inboard of the screws) to stop it turning. Printed on its back, each key is a vertical fin.
        const keyYs = [wallScrewYs[0] + 7 * mm, wallScrewYs[1] - 7 * mm];
        var bracketKeys = [];
        for (var j = 0; j < 2; j += 1)
        {
            fCuboid(context, id + ("bracketKey" ~ toString(j)), {
                    "corner1" : vector(wallIn + 0.5 * mm, keyYs[j] - BRACKET_KEY.width / 2, topZ - 0.01 * mm),
                    "corner2" : vector(xOut, keyYs[j] + BRACKET_KEY.width / 2, topZ + BRACKET_KEY.height)   // from the bed up, as printed
            });
            bracketKeys = append(bracketKeys, qCreatedBy(id + ("bracketKey" ~ toString(j)), EntityType.BODY));
        }
        opBoolean(context, id + "bracketUnion", {
                "tools" : qUnion(concatenateArrays([[qCreatedBy(id + "servoMount", EntityType.BODY), qCreatedBy(id + "servoWall", EntityType.BODY),
                        ], capShelves, bracketKeys])),
                "operationType" : BooleanOperationType.UNION
        });
        const bracket = qUnion(concatenateArrays([[qCreatedBy(id + "servoMount", EntityType.BODY), qCreatedBy(id + "servoWall", EntityType.BODY)],
                capShelves, bracketKeys]));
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
                // M3 bolt down through the tab and the mount, nylock underneath.
                fCylinder(context, id + ("tabHole" ~ toString(k)), {
                        "bottomCenter" : vector(tx, ty, mountBottom - 1 * mm),
                        "topCenter" : vector(tx, ty, mountTop + 1 * mm),
                        "radius" : definition.clearanceHole / 2
                });
                bracketCuts = append(bracketCuts, qCreatedBy(id + ("tabHole" ~ toString(k)), EntityType.BODY));
                k += 1;
            }
        }
        for (var sy in [-1, 1])
        {
            fCylinder(context, id + ("capShelfInsert" ~ (sy > 0 ? "P" : "N")), {
                    "bottomCenter" : vector(capScrewX, sy * capScrewY, capBottom - definition.insertDepth),
                    "topCenter" : vector(capScrewX, sy * capScrewY, capBottom + 1 * mm),
                    "radius" : definition.insertHole / 2
            });
            bracketCuts = append(bracketCuts, qCreatedBy(id + ("capShelfInsert" ~ (sy > 0 ? "P" : "N")), EntityType.BODY));
        }
        fCylinder(context, id + "servoPulleyRoom", {
                "bottomCenter" : vector(d, 0 * mm, mountTop),
                "topCenter" : vector(d, 0 * mm, capBottom),
                "radius" : maxServoFl + 1.5 * mm
        });
        bracketCuts = append(bracketCuts, qCreatedBy(id + "servoPulleyRoom", EntityType.BODY));
        for (var j = 0; j < 2; j += 1)
        {
            fCylinder(context, id + ("wallInsert" ~ toString(j)), {
                    "bottomCenter" : vector(wallScrewX, wallScrewYs[j], topZ - definition.insertDepth),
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

        // The bearing cap: the block over the pulley with the 608's seat (a teardrop pointing -X, up as it prints on its
        // back like the bracket) and the lip, the board's pads and pins, and the screw posts.
        fCuboid(context, id + "capBody", { "corner1" : vector(capX0, -capHalfY, capBottom), "corner2" : vector(capX1, capHalfY, capTop) });
        var capParts = [qCreatedBy(id + "capBody", EntityType.BODY)];
        var capCuts = [];
        for (var sx in [-1, 1])
        {
            for (var sy in [-1, 1])
            {
                const tag = (sx > 0 ? "P" : "N") ~ (sy > 0 ? "P" : "N");
                fCylinder(context, id + ("capPad" ~ tag), { "bottomCenter" : vector(d + sx * sensorHalf, sy * sensorHalf, capTop - 0.01 * mm),
                        "topCenter" : vector(d + sx * sensorHalf, sy * sensorHalf, boardUnder), "radius" : 3 * mm });
                fCylinder(context, id + ("capPin" ~ tag), { "bottomCenter" : vector(d + sx * sensorHalf, sy * sensorHalf, boardUnder - 0.01 * mm),
                        "topCenter" : vector(d + sx * sensorHalf, sy * sensorHalf, boardBack - 0.2 * mm), "radius" : 1.6 * mm });
                capParts = concatenateArrays([capParts, [qCreatedBy(id + ("capPad" ~ tag), EntityType.BODY), qCreatedBy(id + ("capPin" ~ tag), EntityType.BODY)]]);
            }
        }
        for (var sy in [-1, 1])
        {
            const tag = sy > 0 ? "P" : "N";
            fCylinder(context, id + ("capPost" ~ tag), { "bottomCenter" : vector(capScrewX, sy * capScrewY, capTop - 0.01 * mm),
                    "topCenter" : vector(capScrewX, sy * capScrewY, boardBack), "radius" : 3.5 * mm });
            capParts = append(capParts, qCreatedBy(id + ("capPost" ~ tag), EntityType.BODY));
            fCylinder(context, id + ("capScrewHole" ~ tag), { "bottomCenter" : vector(capScrewX, sy * capScrewY, capBottom - 1 * mm),
                    "topCenter" : vector(capScrewX, sy * capScrewY, boardBack + 1 * mm), "radius" : definition.clearanceHole / 2 });
            capCuts = append(capCuts, qCreatedBy(id + ("capScrewHole" ~ tag), EntityType.BODY));
        }
        // teardrops in the XY plane, pointing -X: (u, v) = (y, -x)
        const teardropXY = function(tr)
        {
            var pts = [];
            for (var tp in teardropPoints(0 * mm, -d, tr, 1 * meter))
                pts = append(pts, vector(-tp[1], tp[0]));
            return pts;
        };
        capCuts = append(capCuts, prismXY(context, id + "capSeat", capBottom - 1 * mm, brgTop, teardropXY(capSeatR)));
        capCuts = append(capCuts, prismXY(context, id + "capLipHole", brgTop - 0.1 * mm, capTop + 1 * mm, teardropXY(B608_INNER_RACE / 2)));
        opBoolean(context, id + "capJoin", { "tools" : qUnion(capParts), "operationType" : BooleanOperationType.UNION });
        const cap = qUnion(capParts);
        opBoolean(context, id + "capCut", { "tools" : qUnion(capCuts), "targets" : cap, "operationType" : BooleanOperationType.SUBTRACTION });
        // The clamp plate over the board's back, countersunk for the two screws (prints flat, countersinks up).
        fCuboid(context, id + "clampPlate", { "corner1" : vector(capX0, -capHalfY, boardBack), "corner2" : vector(capX1, capHalfY, boardBack + clampT) });
        var plateCuts = [];
        for (var sy in [-1, 1])
        {
            const tag = sy > 0 ? "P" : "N";
            fCylinder(context, id + ("plateHole" ~ tag), { "bottomCenter" : vector(capScrewX, sy * capScrewY, boardBack - 1 * mm),
                    "topCenter" : vector(capScrewX, sy * capScrewY, boardBack + clampT + 1 * mm), "radius" : definition.clearanceHole / 2 });
            // (its narrow end inside the hole: edge-on-edge makes a non-manifold cut)
            fCone(context, id + ("plateSink" ~ tag), { "bottomCenter" : vector(capScrewX, sy * capScrewY, boardBack + clampT - 2.11 * mm),
                    "topCenter" : vector(capScrewX, sy * capScrewY, boardBack + clampT + 0.01 * mm), "bottomRadius" : 1.5 * mm, "topRadius" : 3.62 * mm });
            plateCuts = concatenateArrays([plateCuts, [qCreatedBy(id + ("plateHole" ~ tag), EntityType.BODY), qCreatedBy(id + ("plateSink" ~ tag), EntityType.BODY)]]);
        }
        const clampPlate = qCreatedBy(id + "clampPlate", EntityType.BODY);
        opBoolean(context, id + "plateCut", { "tools" : qUnion(plateCuts), "targets" : clampPlate, "operationType" : BooleanOperationType.SUBTRACTION });
        opTransform(context, id + "capTurn", { "bodies" : qUnion([cap, clampPlate]), "transform" : rotationAround(line(vector(0, 0, 0) * meter, vector(0, 0, 1)), sa) });
        setProperty(context, { "entities" : cap, "propertyType" : PropertyType.NAME,
                "value" : "Servo bearing cap (608 over the servo pulley, AS5600 on top; print on its back)" });
        setProperty(context, { "entities" : clampPlate, "propertyType" : PropertyType.NAME,
                "value" : "AS5600 clamp plate (print flat, countersinks up)" });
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
        // The keys' grooves, as long as the wall plus the slide each way (open at the plate's edge if they reach it).
        // The plate prints upside down, so they open upward.
        for (var j = 0; j < 2; j += 1)
        {
            fCuboid(context, id + ("keyGroove" ~ toString(j)), {
                    "corner1" : vector(wallIn - travel, keyYs[j] - BRACKET_KEY.width / 2 - BRACKET_KEY.clearance, topZ - 0.1 * mm),
                    "corner2" : vector(xOut + travel, keyYs[j] + BRACKET_KEY.width / 2 + BRACKET_KEY.clearance, topZ + BRACKET_KEY.height + 0.3 * mm)
            });
            slotTools = append(slotTools, qCreatedBy(id + ("keyGroove" ~ toString(j)), EntityType.BODY));
        }
        opTransform(context, id + "slotTurn", { "bodies" : qUnion(slotTools), "transform" : rotationAround(line(vector(0, 0, 0) * meter, vector(0, 0, 1)), sa) });

        // ---- Top plate -----------------------------------------------------------------------------
        // Sized to cover the module, the motor (plus its bolts) and the servo bracket.
        const drivePulleyFl = (drivePd - 0.508 * mm) / 2 + 1.8 * mm;    // drive pulley flange radius
        var xs = [-discR, discR];
        var ys = [-discR, discR];
        for (var p in posts)
        {
            xs = concatenateArrays([xs, [p[0] - postR - 2 * mm, p[0] + postR + 2 * mm]]);
            ys = concatenateArrays([ys, [p[1] - postR - 2 * mm, p[1] + postR + 2 * mm]]);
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
        // The two outer sides (-X and -Y: away from the motor at 0 degrees and the servo at 90) sit at
        // outerEdge from the steering axis, so every module has the same outline to build a frame on.
        if (x0 < -definition.outerEdge - TOLERANCE.zeroLength * meter || y0 < -definition.outerEdge - TOLERANCE.zeroLength * meter)
            throw regenError("Part of the top plate's contents reaches " ~ toString(roundToPrecision(-min(x0, y0) / mm, 1)) ~
                " mm out on an outer side, past outerEdge: move the posts in or raise outerEdge.", ["outerEdge"]);
        x0 = -definition.outerEdge;
        y0 = -definition.outerEdge;
        // The inner sides (+X past the motor, +Y past the servo) at innerEdge: a square plate. What reaches
        // further is cut off by the edge: the motor's outermost bolt slot opens through it, the gearbox
        // pocket's outer flat loses its last mm or two, and the servo bracket's back wall pokes out
        // under the plate when it is slid all the way out.
        x1 = definition.innerEdge;
        y1 = definition.innerEdge;
        fCuboid(context, id + "topPlate", {
                "corner1" : vector(x0, y0, topZ),
                "corner2" : vector(x1, y1, topPlateTop)
        });
        // The boss under the plate for the upper 6003.
        fCylinder(context, id + "upperBoss", {
                "bottomCenter" : vector(0 * mm, 0 * mm, upperZ0), "topCenter" : vector(0 * mm, 0 * mm, topZ + 0.5 * mm),
                "radius" : seatR + 4 * mm
        });
        // Frame pillars from the top plate down to the bottom of the lower plate: two on each inner face
        // (x = innerEdge past the motor, y = innerEdge past the servo), one at each end of the strip the
        // basket covers (basketWidth in from the outer edge). The top plate is an L: the inner corner
        // past those strips is cut away, as nothing is there. All four pillars are the same size,
        // mirror images about each strip's middle and across the module's diagonal; the tighter of what
        // the motor (slid toward them), the gearbox and the servo bracket leave sets it. Like outerEdge,
        // this assumes the motor at 0 degrees and the servo at 90.
        const pillarZ0 = lowerZ;
        const iE = definition.innerEdge;
        const oE = definition.outerEdge;
        const pillarLen = definition.cornerPillar;
        const armEdge = -oE + FRAME.basketWidth;             // the L's arms end here
        const uMid = -oE + FRAME.basketWidth / 2;
        // Motor side: 10 mm deep (along x), and as wide in from the outer edge as the gearbox (a hexagon,
        // taken as its corner circle) and the motor allow, 1 mm clear.
        const motorPillarX0 = iE - 10 * mm;
        const motorEnvelope = max(definition.motorDiameter / 2, definition.gearboxAcrossFlats / 2 / cos(30 * degree)) + 1 * mm;
        const motorPillarDx = max(0 * mm, motorPillarX0 - (motorXY[0] + definition.motorSlide));
        var motorPillarDepth = pillarLen;
        if (motorPillarDx < motorEnvelope)
            motorPillarDepth = min(pillarLen, motorXY[1] - sqrt(motorEnvelope * motorEnvelope - motorPillarDx * motorPillarDx) + oE);
        // Servo side: up to 2 mm short of the bracket on both its sides.
        const bracketSideX = -(yMid + plateHalfY);
        const bracketOtherX = -(yMid - plateHalfY);
        const servoPillarDepth = min(min(pillarLen, bracketSideX - 2 * mm + oE), armEdge - (bracketOtherX + 2 * mm));
        const pillarW = floor(min(motorPillarDepth, servoPillarDepth) / (0.5 * mm)) * 0.5 * mm;
        if (pillarW < 6 * mm)
            throw regenError("No room for a frame pillar beside the motor or the servo bracket.", ["cornerPillar"]);
        const pillars = [
                { "name" : "MotorOuter", "c1" : vector(motorPillarX0, -oE), "c2" : vector(iE, -oE + pillarW) },
                { "name" : "MotorInner", "c1" : vector(motorPillarX0, armEdge - pillarW), "c2" : vector(iE, armEdge) },
                { "name" : "ServoOuter", "c1" : vector(-oE, motorPillarX0), "c2" : vector(-oE + pillarW, iE) },
                { "name" : "ServoInner", "c1" : vector(armEdge - pillarW, motorPillarX0), "c2" : vector(armEdge, iE) }];
        var topBodies = [qCreatedBy(id + "topPlate", EntityType.BODY), qCreatedBy(id + "upperBoss", EntityType.BODY)];
        for (var pl in pillars)
        {
            fCuboid(context, id + ("pillar" ~ pl.name), { "corner1" : vector(pl.c1[0], pl.c1[1], pillarZ0),
                    "corner2" : vector(pl.c2[0], pl.c2[1], topZ + 0.5 * mm) });
            topBodies = append(topBodies, qCreatedBy(id + ("pillar" ~ pl.name), EntityType.BODY));
        }
        // Frame dovetails: a block jutting blockJut into the bay from each pillar, with a tail standing on
        // it; the inner ones are the outer ones mirrored about the strip's middle, so a basket's two ends
        // are the same and it goes in either way round. They print upright with the (upside down) plate.
        const tailTop = topPlateTop - FRAME.tailTopBelowPlate;
        const tailZ0 = tailTop - FRAME.tailLength;
        if (tailZ0 < pillarZ0)
            throw regenError("The frame dovetails reach below the frame pillars.", []);
        const tailSpots = [
                { "name" : "Outer", "u0" : -oE, "u1" : FRAME.outerBlockEnd, "uc" : FRAME.outerTailU },
                { "name" : "Inner", "u0" : 2 * uMid - FRAME.outerBlockEnd, "u1" : armEdge, "uc" : 2 * uMid - FRAME.outerTailU }];
        var frameInserts = [];
        for (var face in [[1, 0], [0, 1]])
        {
            const n = vector(face[0], face[1], 0);
            const tip = iE + FRAME.blockJut + FRAME.tailDepth;
            for (var ts in tailSpots)
            {
                const tag = (face[0] == 1 ? "X" : "Y") ~ ts.name;
                const c1 = face[0] == 1 ? vector(iE - 0.01 * mm, ts.u0, tailZ0) : vector(ts.u0, iE - 0.01 * mm, tailZ0);
                const c2 = face[0] == 1 ? vector(iE + FRAME.blockJut, ts.u1, topPlateTop) : vector(ts.u1, iE + FRAME.blockJut, topPlateTop);
                fCuboid(context, id + ("frameBlock" ~ tag), { "corner1" : c1, "corner2" : c2 });
                topBodies = append(topBodies, qCreatedBy(id + ("frameBlock" ~ tag), EntityType.BODY));
                const base = face[0] == 1 ? vector(iE + FRAME.blockJut, ts.uc, tailZ0) : vector(ts.uc, iE + FRAME.blockJut, tailZ0);
                topBodies = append(topBodies, dovetailSolid(context, id + ("frameTail" ~ tag), base, n, 0 * mm, 0.5 * mm, tailTop));
                // One M3 into a heat-set insert in each tail, through the basket's end wall: keeps it snug
                // and stops it twisting (the dovetails carry the load).
                const z = topZ - FRAME.screwDrop;
                frameInserts = append(frameInserts, { "mouth" : face[0] == 1 ? vector(tip, ts.uc, z) : vector(ts.uc, tip, z), "n" : n });
            }
        }
        const top = qUnion(topBodies);
        opBoolean(context, id + "topPlateBoss", { "tools" : top, "operationType" : BooleanOperationType.UNION });
        var topCuts = concatenateArrays([topPostHoles, slotTools]);
        for (var fi = 0; fi < size(frameInserts); fi += 1)
        {
            fCylinder(context, id + ("frameInsert" ~ toString(fi)), {
                    "bottomCenter" : frameInserts[fi].mouth + frameInserts[fi].n * 1 * mm,
                    "topCenter" : frameInserts[fi].mouth - frameInserts[fi].n * definition.insertDepth,
                    "radius" : definition.insertHole / 2 });
            topCuts = append(topCuts, qCreatedBy(id + ("frameInsert" ~ toString(fi)), EntityType.BODY));
        }
        // The L: cut away the inner corner beyond the baskets' strips.
        fCuboid(context, id + "lCut", { "corner1" : vector(armEdge, armEdge, topZ - 1 * mm), "corner2" : vector(iE + 1 * mm, iE + 1 * mm, topPlateTop + 1 * mm) });
        topCuts = append(topCuts, qCreatedBy(id + "lCut", EntityType.BODY));
        // Upper 6003: seat from below (the collar on the module pulley stops it sliding down) up to the lip, which is relieved over the
        // spinning inner ring and tube end. The drive shaft's 608 presses in from the top onto the lip.
        // Printed upside down, the 608's seat is a pocket from the bed with the lip's hole in its
        // ceiling: floating-hole layers.
        const seat608R = (B608_OD + definition.seatOversize) / 2;
        const raceR = B608_INNER_RACE / 2;
        fCylinder(context, id + "upperSeat", {
                "bottomCenter" : vector(0 * mm, 0 * mm, upperZ0 - 1 * mm), "topCenter" : vector(0 * mm, 0 * mm, upperZ1),
                "radius" : seatR
        });
        fCylinder(context, id + "upperRelief", {
                "bottomCenter" : vector(0 * mm, 0 * mm, upperZ1 - 0.1 * mm), "topCenter" : vector(0 * mm, 0 * mm, upperZ1 + 0.5 * mm),
                "radius" : lipHoleR
        });
        fCylinder(context, id + "shaft608Seat", {
                "bottomCenter" : vector(0 * mm, 0 * mm, topPlateTop - B608_W), "topCenter" : vector(0 * mm, 0 * mm, topPlateTop + 1 * mm),
                "radius" : seat608R
        });
        fCylinder(context, id + "shaft608Hole", {
                "bottomCenter" : vector(0 * mm, 0 * mm, upperZ1), "topCenter" : vector(0 * mm, 0 * mm, topPlateTop),
                "radius" : raceR
        });
        const seat608Floor = vector(0 * mm, 0 * mm, topPlateTop - B608_W);
        topCuts = concatenateArrays([topCuts, [qCreatedBy(id + "upperSeat", EntityType.BODY), qCreatedBy(id + "upperRelief", EntityType.BODY),
                qCreatedBy(id + "shaft608Seat", EntityType.BODY), qCreatedBy(id + "shaft608Hole", EntityType.BODY),
                bridgeLayer(context, definition, id + "seat608Bridge1", seat608Floor, vector(0, 0, -1), vector(1, 0, 0), seat608R, raceR, definition.layerHeight),
                bridgeLayer(context, definition, id + "seat608Bridge2", seat608Floor - vector(0 * mm, 0 * mm, definition.layerHeight), vector(0, 0, -1),
                        vector(1, 0, 0), raceR, raceR, definition.layerHeight)]]);
        // Motor: the gearbox sits up in a pocket from below, leaving motorWeb of plate over it; the
        // output boss goes through the web, and 6 x M3 on the bolt circle come down through the web.
        const pocketSketchId = id + "gearboxPocketSketch";
        const pocketSketch = newSketchOnPlane(context, pocketSketchId, { "sketchPlane" :
                plane(vector(motorXY[0], motorXY[1], topZ - 1 * mm), vector(0, 0, 1), vector(cos(definition.motorAngle), sin(definition.motorAngle), 0)) });
        const pocketCornerR = (definition.gearboxAcrossFlats / 2 + 0.3 * mm) / cos(30 * degree);
        const ms = definition.motorSlide;
        // The hex pocket stretched by motorSlide each way along the motor direction (local x).
        var pocketPts = [];
        for (var i = 0; i < 6; i += 1)
        {
            const pa = 30 * degree + i * 60 * degree;               // corners between the bolts, which face the flats
            const cx = pocketCornerR * cos(pa);
            const cy = pocketCornerR * sin(pa);
            if (abs(cx) < 0.01 * mm)
            {
                // corner on the local y axis: split it, keeping the outline going round the same way
                const first = cy > 0 * mm ? ms : -ms;
                pocketPts = concatenateArrays([pocketPts, [vector(cx + first, cy), vector(cx - first, cy)]]);
            }
            else
                pocketPts = append(pocketPts, vector(cx + (cx > 0 * mm ? ms : -ms), cy));
        }
        pocketPts = append(pocketPts, pocketPts[0]);
        skPolyline(pocketSketch, "pocket", { "points" : pocketPts });
        skSolve(pocketSketch);
        opExtrude(context, id + "gearboxPocket", { "entities" : qSketchRegion(pocketSketchId), "direction" : vector(0, 0, 1),
                "endBound" : BoundingType.BLIND, "endDepth" : mountZ - (topZ - 1 * mm) });
        opDeleteBodies(context, id + "deleteGearboxPocketSketch", { "entities" : qCreatedBy(pocketSketchId, EntityType.BODY) });
        topCuts = append(topCuts, qCreatedBy(id + "gearboxPocket", EntityType.BODY));
        const motorDir = vector(cos(definition.motorAngle), sin(definition.motorAngle));
        // the output disc spins in here
        topCuts = concatenateArrays([topCuts, slotTool(context, id + "motorBoss", motorXY, motorDir, ms,
                definition.motorBoss / 2 + 0.5 * mm, topZ - 1 * mm, topPlateTop + 1 * mm)]);
        for (var i = 0; i < 6; i += 1)
        {
            const a = i * 60 * degree + definition.motorAngle;
            const hx = motorXY[0] + definition.motorBoltCircle / 2 * cos(a);
            const hy = motorXY[1] + definition.motorBoltCircle / 2 * sin(a);
            topCuts = concatenateArrays([topCuts, slotTool(context, id + ("motorBolt" ~ toString(i)), vector(hx, hy), motorDir, ms,
                    definition.clearanceHole / 2, topZ - 1 * mm, topPlateTop + 1 * mm)]);
        }
        opBoolean(context, id + "topCuts", { "tools" : qUnion(topCuts), "targets" : top, "operationType" : BooleanOperationType.SUBTRACTION });
        if (definition.customWiring)
            moduleConnectorBlock(context, id + "connBlock", top, armEdge, iE, topZ, topPlateTop);
        else
            moduleCornerTies(context, id + "cornerTies", top, armEdge, iE, topZ, topPlateTop);
        setProperty(context, { "entities" : top, "propertyType" : PropertyType.NAME, "value" : "Top plate (upper 6003, drive shaft 608, motor, servo bracket slots, connector block)" });

        // ---- Drive pulley heights -----------------------------------------------------------------
        // Both drive pulleys start at the gearbox output's face: the motor pulley sits on it, the shaft
        // pulley stands on the 608's inner ring on a ring (and a sleeve down into the 608) under its
        // flange. Each has a flat flange, the teeth, a flange sloped at OVERHANG, and an M3 clamp hub on
        // top gripping the hex.
        const outputFace = mountZ + definition.outputRise;
        if (outputFace < topPlateTop + 0.5 * mm)
            throw regenError("The gearbox output doesn't stand clear of the top plate.", ["outputRise", "motorWeb"]);
        const driveFlange = 1.5 * mm;
        const driveTeethZ0 = outputFace + driveFlange;                   // belt teeth from here...
        const driveTeethZ1 = driveTeethZ0 + definition.beltWidth + 1 * mm; // ...to here
        const driveGrooveR = (drivePd - 0.508 * mm) / 2 - 0.75 * mm - 0.2 * mm;
        const driveSlope = (drivePulleyFl - driveGrooveR) * tan(OVERHANG);
        const drivePulleyTop = driveTeethZ1 + driveSlope + 0.5 * mm;
        const driveClampZ1 = drivePulleyTop + 7 * mm;                    // clamp hubs' tops (and the hex shaft's)

        // ---- Pulleys and drive pulleys ------------------------------------------------------------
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

        // Module pulley: printed as part of the fork, standing upright. Print the fork up to the top of the
        // lower 6003, pause, drop the 6003 over the tube onto the fork's raised ring, and carry on: the
        // pulley's hub prints over the bearing's inner ring, so the ring is held between the fork's
        // ring below and the hub above. Above the hub, a slope at OVERHANG widens out to the bottom flange,
        // and the top of the teeth slopes out the same way, so nothing above the bearing needs supports.
        // (The slicer can't see the bearing: block supports under the hub.)
        // The hub starts 0.3 mm over the bearing, so a bearing sitting a little high (layer rounding, a
        // proud ring) can't meet the nozzle. Its first layer is a short (1.7 mm) overhang out from the
        // tube; if it droops, it droops onto the bearing's inner ring, which is where it's meant to bear.
        // On top of the pulley, a collar up to just under the upper 6003's inner ring: it keeps that bearing
        // from sliding down out of its seat. The gap leaves the lower 6003 alone to locate the fork, so the
        // printed stack's tolerance can't load the bearings against each other.
        const upperCollarR = B6003_INNER_RING_OD / 2 - 0.3 * mm;
        const upperCollarGap = 0.3 * mm;
        const hubZ = lowerZ + B6003_W + 0.3 * mm;
        const pulleyHubR = B6003_INNER_RING_OD / 2 - 0.3 * mm;
        const coneStart = max(hubZ, pulleyBottom - (moduleFl - pulleyHubR) * tan(OVERHANG));
        const modulePulley = housingRevolve(context, id + "modulePulley", steerPlane, [
                vector(TUBE_D / 2 - 0.5 * mm, hubZ), vector(pulleyHubR, hubZ),
                vector(pulleyHubR, coneStart), vector(moduleFl, pulleyBottom),
                vector(moduleFl, teethZ0), vector(moduleOd / 2, teethZ0),
                vector(moduleOd / 2, teethZ1), vector(moduleSlopeR0, teethZ1),
                vector(moduleFl, teethZ1 + (moduleFl - moduleSlopeR0) * tan(OVERHANG)),
                vector(moduleFl, modulePulleyTop), vector(upperCollarR, modulePulleyTop),
                vector(upperCollarR, upperZ0 - upperCollarGap), vector(TUBE_D / 2 - 0.5 * mm, upperZ0 - upperCollarGap)
        ], zAxis, "Module pulley");
        var moduleCuts = gt2Grooves(context, id + "moduleTeeth", vector(0 * mm, 0 * mm), definition.modulePulleyTeeth,
                moduleOd, teethZ0, teethZ1, definition.gt2Adjust);
        opBoolean(context, id + "modulePulleyCuts", { "tools" : qUnion(moduleCuts), "targets" : modulePulley,
                "operationType" : BooleanOperationType.SUBTRACTION });
        // A little relief on the tube where the 6003 drops over it, so a slightly fat print still lets it slide on.
        fCylinder(context, id + "dropReliefOuter", {
                "bottomCenter" : vector(0 * mm, 0 * mm, lowerZ - 0.01 * mm), "topCenter" : vector(0 * mm, 0 * mm, lowerZ + B6003_W),
                "radius" : TUBE_D / 2 + 1 * mm
        });
        fCylinder(context, id + "dropReliefInner", {
                "bottomCenter" : vector(0 * mm, 0 * mm, lowerZ - 0.02 * mm), "topCenter" : vector(0 * mm, 0 * mm, lowerZ + B6003_W + 0.01 * mm),
                "radius" : TUBE_D / 2 - 0.1 * mm
        });
        opBoolean(context, id + "dropReliefRing", { "tools" : qCreatedBy(id + "dropReliefInner", EntityType.BODY),
                "targets" : qCreatedBy(id + "dropReliefOuter", EntityType.BODY), "operationType" : BooleanOperationType.SUBTRACTION });
        opBoolean(context, id + "dropRelief", { "tools" : qCreatedBy(id + "dropReliefOuter", EntityType.BODY),
                "targets" : forkOut.fork, "operationType" : BooleanOperationType.SUBTRACTION });
        // Join the pulley to the fork. If Onshape refuses, leave it as its own part (in place) and say so
        // in the feature info, with how many bodies each query found, rather than failing the feature.
        const forkBodies = size(evaluateQuery(context, forkOut.fork));
        const pulleyBodies = size(evaluateQuery(context, modulePulley));
        var pulleyJoin = "";
        try
        {
            opBoolean(context, id + "pulleyIntoFork", { "tools" : qUnion([forkOut.fork, modulePulley]),
                    "operationType" : BooleanOperationType.UNION });
            setProperty(context, { "entities" : qUnion([forkOut.fork, modulePulley]), "propertyType" : PropertyType.NAME,
                    "value" : "Fork (with the module pulley)" });
        }
        catch (error)
        {
            setProperty(context, { "entities" : modulePulley, "propertyType" : PropertyType.NAME,
                    "value" : "Module pulley (NOT joined to the fork: unite them by hand)" });
            pulleyJoin = "Could not join the module pulley to the fork (" ~ toString(forkBodies) ~ " fork bodies, " ~
                    toString(pulleyBodies) ~ " pulley bodies; " ~ toString(error) ~ "): it is a separate part, unite it in Onshape";
        }
        const bearingDropZ = hubZ - forkOut.bottomZ;

        // Servo pulley: pocket underneath for the round horn (screw the horn onto the spline first),
        // room for the horn's centre screw head, the kit's self-tappers down into the horn, and a sealed pocket
        // just under the top for the magnet (magnetDia x magnetThick): pause the print and drop it in.
        const servoPulleyPlane = plane(vector(servoXY[0], servoXY[1], 0 * mm), vector(sin(sa), -cos(sa), 0), vector(cos(sa), sin(sa), 0));
        const servoAxis = line(vector(servoXY[0], servoXY[1], 0 * mm), vector(0, 0, 1));
        const hornTop = splineTop + definition.hornThickness;
        const hornPocketR = definition.hornDiameter / 2 + 0.2 * mm;
        const servoBaseR = max(servoFl, hornPocketR + 1.2 * mm);
        const headR = 3.2 * mm;
        const headH = 3 * mm;
        const magnetR = definition.magnetDia / 2 + 0.1 * mm;          // a light press: it stays put while the nozzle passes over it
                                                                       // (brim the pulley: its footprint is only a ring)
        const magnetDepth = definition.magnetThick + 0.2 * mm;
        const magnetSkin = 0.6 * mm;              // plastic over the magnet (the sensor reads through it)
        const magnetPocketTop = bulgeTop - magnetSkin;
        const magnetPocketBottom = magnetPocketTop - magnetDepth;
        // Printed top up, so like the module pulley there's no flat flange over the teeth: a slope at
        // OVERHANG from just inside the groove bottoms, as wide as fits in the flange's height.
        const servoSlopeR0 = servoOd / 2 - 0.75 * mm - 0.2 * mm;
        const servoTopFlR = min(servoFl, servoSlopeR0 + flange / tan(OVERHANG));
        const servoPulley = housingRevolve(context, id + "servoPulley", servoPulleyPlane, [
                vector(hornPocketR, splineTop), vector(servoBaseR, splineTop),
                vector(servoBaseR, teethZ0), vector(servoOd / 2, teethZ0),
                vector(servoOd / 2, teethZ1), vector(servoSlopeR0, teethZ1),
                vector(servoTopFlR, pulleyTop), vector(bulgeR, pulleyTop),
                vector(bulgeR, bulgeTop), vector(0 * mm, bulgeTop),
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
        // Sink the screw heads so each screw reaches through the horn and pokes out underneath by
        // hornScrewPoke, so its tapered tip is past the horn and the full thread grips it.
        if (definition.hornScrewPoke > definition.hornUnderGap - 1 * mm)
            throw regenError("The horn screws would poke down into the servo's case.", []);
        const hornScrewSeat = hornTop + definition.hornScrewLength - definition.hornThickness - definition.hornScrewPoke;
        if (hornScrewSeat - hornTop < 1.5 * mm)
            throw regenError("The horn screws are too short to hold the pulley (they need at least 1.5 mm of pulley under the head).",
                ["hornScrewLength", "hornThickness"]);
        if (hornScrewSeat > pulleyTop)
            throw regenError("The horn screws are longer than the pulley plus the horn: their heads would stand above the pulley.",
                ["hornScrewLength"]);
        const hornScrewHead = pulleyTop - hornScrewSeat;           // depth of the counterbore
        for (var i = 0; i < definition.hornScrews; i += 1)
        {
            const a = sa + 45 * degree + i * 360 / definition.hornScrews * degree;
            const hx = servoXY[0] + definition.hornBoltCircle / 2 * cos(a);
            const hy = servoXY[1] + definition.hornBoltCircle / 2 * sin(a);
            fCylinder(context, id + ("hornScrew" ~ toString(i)), {
                    // With floating-hole layers ticked, starts two layers above the horn pocket's ceiling (the screw pierces that skin).
                    "bottomCenter" : vector(hx, hy, definition.floatingHoleCuts ? hornTop + 2 * definition.layerHeight : hornTop - 0.5 * mm),
                    "topCenter" : vector(hx, hy, pulleyTop + 1 * mm),
                    "radius" : definition.hornScrewHole / 2
            });
            fCylinder(context, id + ("hornHead" ~ toString(i)), {
                    "bottomCenter" : vector(hx, hy, hornScrewSeat), "topCenter" : vector(hx, hy, pulleyTop + 1 * mm),
                    "radius" : definition.hornScrewHeadD / 2 + 0.3 * mm
            });
            servoCuts = concatenateArrays([servoCuts, [qCreatedBy(id + ("hornScrew" ~ toString(i)), EntityType.BODY),
                    qCreatedBy(id + ("hornHead" ~ toString(i)), EntityType.BODY)]]);
        }
        // The horn pocket's ceiling, with the head relief through it: floating-hole bridge layers.
        const hornCeiling = vector(servoXY[0], servoXY[1], hornTop);
        const servoU = vector(cos(sa), sin(sa), 0);
        servoCuts = concatenateArrays([servoCuts, [
                bridgeLayer(context, definition, id + "hornBridge1", hornCeiling, vector(0, 0, 1), servoU, hornPocketR, headR, definition.layerHeight),
                bridgeLayer(context, definition, id + "hornBridge2", hornCeiling + vector(0 * mm, 0 * mm, definition.layerHeight), vector(0, 0, 1), servoU, headR, headR, definition.layerHeight)]]);
        opBoolean(context, id + "servoPulleyCuts", { "tools" : qUnion(servoCuts), "targets" : servoPulley,
                "operationType" : BooleanOperationType.SUBTRACTION });

        // Drive pulley on the hex: a sleeve down in the 608, a ring on its inner ring, a cone up to the flat
        // flange (prints upside down, clamp hub on the bed), teeth, a sloped flange, and the clamp hub.
        const hexTool = definition.hexAcrossFlats + definition.hexClearance;
        const hexCorner = hexTool / sqrt(3) + definition.hexRelief / 2;
        const collarR = drivePulleyFl;                                   // clamp hub radius: as wide as the flange under it,
                                                                         // so it needs no overhang and the insert gets its full depth
        const collarScrewX = hexCorner + definition.clearanceHole / 2 + 0.8 * mm;
        const driveOd = drivePd - 0.508 * mm;
        const ringR = raceR - 0.5 * mm;
        const coneZ0 = max(topPlateTop + 0.1 * mm, outputFace - (drivePulleyFl - ringR) * tan(OVERHANG));
        const shaftGear = housingRevolve(context, id + "shaftPulley", steerPlane, [
                vector(0 * mm, topPlateTop - B608_W), vector(4 * mm, topPlateTop - B608_W), vector(4 * mm, topPlateTop),
                vector(ringR, topPlateTop), vector(ringR, coneZ0), vector(drivePulleyFl, outputFace), vector(drivePulleyFl, driveTeethZ0),
                vector(driveOd / 2, driveTeethZ0), vector(driveOd / 2, driveTeethZ1), vector(driveGrooveR, driveTeethZ1),
                vector(drivePulleyFl, driveTeethZ1 + driveSlope), vector(collarR, driveClampZ1), vector(0 * mm, driveClampZ1)
        ], zAxis, "Drive pulley on the hex (" ~ toString(definition.drivePulleyTeeth) ~ "T GT2, sleeve into the 608, clamp on top)");
        var shaftPulleyCuts = gt2Grooves(context, id + "shaftPulleyTeeth", vector(0 * mm, 0 * mm), definition.drivePulleyTeeth,
                driveOd, driveTeethZ0, driveTeethZ1, definition.gt2Adjust);
        shaftPulleyCuts = append(shaftPulleyCuts, housingHex(context, id + "shaftHex", topPlateTop - B608_W - 1 * mm, driveClampZ1 + 1 * mm,
                hexTool, definition.hexRelief));
        shaftPulleyCuts = concatenateArrays([shaftPulleyCuts, clampCuts(context, id + "shaftClamp", vector(0 * mm, 0 * mm),
                definition.motorAngle + 180 * degree, drivePulleyTop, driveClampZ1, collarScrewX, collarR, definition)]);
        opBoolean(context, id + "shaftPulleyCuts", { "tools" : qUnion(shaftPulleyCuts), "targets" : shaftGear,
                "operationType" : BooleanOperationType.SUBTRACTION });
        const collarClampScrew = clampScrewLength(collarScrewX, collarR);
        if (clampEngage(collarScrewX, collarR) < 3 * mm || sqrt(collarR * collarR - collarScrewX * collarScrewX) - definition.insertDepth < CLAMP.slotHalf + 0.4 * mm)
            throw regenError("The drive pulleys' clamp hubs are too small for their screw and insert.", []);

        // Motor pulley: on a short 5 mm hex stub in the gearbox output's hex socket. The gearbox's tapped
        // holes are too far out to bolt through a pulley this small. Flat flange down on the output face,
        // teeth, a sloped flange, then a clamp hub (M3 and insert) that grips the stub.
        const mx = motorXY[0];
        const my = motorXY[1];
        const motorPulleyTop = drivePulleyTop;
        const motorClampZ1 = driveClampZ1;
        const motorPulleyPlane = plane(vector(mx, my, 0 * mm), vector(0, -1, 0), vector(1, 0, 0));
        const motorPulleyAxis = line(vector(mx, my, 0 * mm), vector(0, 0, 1));
        const motorGearParts = housingRevolve(context, id + "motorPulley", motorPulleyPlane, [
                vector(0 * mm, outputFace), vector(drivePulleyFl, outputFace), vector(drivePulleyFl, driveTeethZ0),
                vector(driveOd / 2, driveTeethZ0), vector(driveOd / 2, driveTeethZ1), vector(driveGrooveR, driveTeethZ1),
                vector(drivePulleyFl, driveTeethZ1 + driveSlope), vector(collarR, motorClampZ1), vector(0 * mm, motorClampZ1)
        ], motorPulleyAxis, "Drive pulley on the motor (" ~ toString(definition.drivePulleyTeeth) ~ "T GT2, on a 5 mm hex stub)");
        var motorPulleyCuts = gt2Grooves(context, id + "motorPulleyTeeth", vector(mx, my), definition.drivePulleyTeeth,
                driveOd, driveTeethZ0, driveTeethZ1, definition.gt2Adjust);
        motorPulleyCuts = append(motorPulleyCuts, hexPrism(context, id + "motorStubHex", vector(mx, my, outputFace - 1 * mm),
                vector(0, 0, 1), motorClampZ1 - outputFace + 2 * mm, hexTool, definition.hexRelief));
        motorPulleyCuts = concatenateArrays([motorPulleyCuts, clampCuts(context, id + "motorClamp", vector(mx, my), definition.motorAngle + 180 * degree,
                motorPulleyTop, motorClampZ1, collarScrewX, collarR, definition)]);
        opBoolean(context, id + "motorPulleyCuts", { "tools" : qUnion(motorPulleyCuts), "targets" : motorGearParts,
                "operationType" : BooleanOperationType.SUBTRACTION });
        const motorStubLength = motorClampZ1 - (outputFace - definition.outputSocketDepth);

        // ---- Room under the motor's encoder cap -------------------------------------------------------
        // A proper encoder cap / wire guide is still to be designed. For now keep capAllowance of room
        // below the end of REV's cap (82 mm below the front of the motor can, from REV's model
        // REV-41-1291) and check that stays floorClearance off the floor. Shown as a thin placeholder
        // disc (not printed).
        const canFrontZ = mountZ - definition.gearboxLength;
        const capEndZ = canFrontZ - 82 * mm;
        const capBottomZ = capEndZ - definition.capAllowance;
        if (capBottomZ < definition.floorClearance - TOLERANCE.zeroLength * meter)
            throw regenError("The motor's encoder end would be only " ~ toString(roundToPrecision(capBottomZ / mm, 1)) ~
                " mm off the floor: raise the top plate (topPlateZ).", []);
        fCylinder(context, id + "capSpace", {
                "bottomCenter" : vector(motorXY[0], motorXY[1], capBottomZ), "topCenter" : vector(motorXY[0], motorXY[1], capEndZ),
                "radius" : 18 * mm
        });
        setProperty(context, { "entities" : qCreatedBy(id + "capSpace", EntityType.BODY), "propertyType" : PropertyType.NAME,
                "value" : "Room under the encoder cap (placeholder, not printed)" });

        // ---- Mate connectors for the bought parts (Z points into the part; flip in the mate if needed) ----
        const up = vector(0, 0, 1);
        const down = vector(0, 0, -1);
        const ex = vector(1, 0, 0);
        addMate(context, id + "mateLower6003", vector(0 * mm, 0 * mm, lowerZ + B6003_W), ex, down, lowerPlate,
                "Lower 6003 (under the lip, bearing goes down)");
        addMate(context, id + "mateUpper6003", vector(0 * mm, 0 * mm, upperZ1), ex, down, top,
                "Upper 6003 (under the lip, bearing goes down)");
        addMate(context, id + "mateShaft608", vector(0 * mm, 0 * mm, topPlateTop - B608_W), ex, up, top,
                "Drive shaft 608 (on the lip, bearing goes up)");
        const motorX = vector(cos(definition.motorAngle), sin(definition.motorAngle), 0);
        addMate(context, id + "mateMotor", vector(motorXY[0], motorXY[1], mountZ), motorX, down, top,
                "Motor gearbox face (motor hangs down; X toward a mounting hole)");
        addMate(context, id + "mateOutput", vector(motorXY[0], motorXY[1], outputFace), motorX, down, motorGearParts,
                "Gearbox output face (the motor pulley sits on it, on the hex stub)");
        const servoAlong = vector(-sin(sa), cos(sa), 0) * (definition.servoTowardMotor ? -1 : 1);   // along the servo body, toward its far end
        addMate(context, id + "mateServo", vector(servoXY[0], servoXY[1], splineTop), servoAlong, up, bracket,
                "Servo output spline top (Z up the spline, X along the body)");
        addMate(context, id + "mateHorn", vector(servoXY[0], servoXY[1], splineTop), servoAlong, up, servoPulley,
                "Round horn (bottom face of the horn)");
        addMate(context, id + "mateMagnet", vector(servoXY[0], servoXY[1], magnetPocketBottom), servoAlong, up, servoPulley,
                "AS5600 magnet (bottom of its pocket)");
        addMate(context, id + "mateAS5600", vector(servoXY[0], servoXY[1], boardBack), servoAlong, down, cap,
                "AS5600 board (its back, under the clamp plate; chip down over the magnet, on the cap's pins)");
        addMate(context, id + "mateServo608", vector(servoXY[0], servoXY[1], capBottom), servoAlong, up, cap,
                "608 bearing (underside, pressed up into the bearing cap)");
        // Heat-set inserts (Z down the hole from its mouth) and the M3s that go into them (Z from under the head).
        var n = 0;
        for (var p in posts)
        {
            const px = p[0];
            const py = p[1];
            addMate(context, id + ("matePostInsert" ~ toString(n)), vector(px, py, topZ), ex, down, lowerPlate, "M3 insert (post top)");
            n += 1;
        }
        n = 0;
        for (var ty in [yMid - tabHalf, yMid + tabHalf])
        {
            for (var tx in [d - definition.servoTabAcross / 2, d + definition.servoTabAcross / 2])
            {
                const wx = tx * cos(sa) - ty * sin(sa);
                const wy = tx * sin(sa) + ty * cos(sa);
                addMate(context, id + ("mateServoBolt" ~ toString(n)), vector(wx, wy, mountTop), ex, down, bracket,
                        "Servo tab bolt hole (top of the mount; the bolt goes down through the tab first)");
                addMate(context, id + ("mateServoNut" ~ toString(n)), vector(wx, wy, mountBottom), ex, up, bracket,
                        "Nylock nut (under the servo mount)");
                n += 1;
            }
        }
        for (var sy in [-1, 1])
        {
            const lx = capScrewX;
            const ly = sy * capScrewY;
            addMate(context, id + ("mateCapInsert" ~ (sy > 0 ? "P" : "N")),
                    vector(lx * cos(sa) - ly * sin(sa), lx * sin(sa) + ly * cos(sa), capBottom), ex, down, bracket,
                    "M3 insert (bearing cap shelf; the countersunk screw comes down through the plate and the cap)");
        }
        for (var j = 0; j < 2; j += 1)
        {
            const wx = wallScrewX * cos(sa) - wallScrewYs[j] * sin(sa);
            const wy = wallScrewX * sin(sa) + wallScrewYs[j] * cos(sa);
            addMate(context, id + ("mateBracketInsert" ~ toString(j)), vector(wx, wy, topZ), ex, down, bracket,
                    "M3 insert (servo bracket; the screw comes down through the top plate's slot)");
        }
        for (var fi = 0; fi < size(frameInserts); fi += 1)
        {
            addMate(context, id + ("mateFrameBolt" ~ toString(fi)), frameInserts[fi].mouth, vector(0, 0, 1), -frameInserts[fi].n, top,
                    "M3 insert in a frame dovetail (the screw comes through the basket)");
        }
        for (var i = 0; i < 6; i += 1)
        {
            const a = i * 60 * degree + definition.motorAngle;
            addMate(context, id + ("mateMotorScrew" ~ toString(i)), vector(motorXY[0] + definition.motorBoltCircle / 2 * cos(a),
                    motorXY[1] + definition.motorBoltCircle / 2 * sin(a), topPlateTop), ex, down, top, "M3 screw (top plate into the gearbox)");
        }
        clampMates(context, id + "motorClampMates", vector(motorXY[0], motorXY[1]), definition.motorAngle + 180 * degree,
                motorPulleyTop, motorClampZ1, collarScrewX, collarR, motorGearParts, "motor pulley");
        for (var i = 0; i < definition.hornScrews; i += 1)
        {
            const a = sa + 45 * degree + i * 360 / definition.hornScrews * degree;
            addMate(context, id + ("mateHornScrew" ~ toString(i)), vector(servoXY[0] + definition.hornBoltCircle / 2 * cos(a),
                    servoXY[1] + definition.hornBoltCircle / 2 * sin(a), pulleyTop - hornScrewHead), ex, down, servoPulley,
                    "Horn screw (servo pulley into the horn)");
        }
        clampMates(context, id + "shaftClampMates", vector(0 * mm, 0 * mm), definition.motorAngle + 180 * degree, drivePulleyTop, driveClampZ1,
                collarScrewX, collarR, shaftGear, "drive pulley on the hex");
        // Pairs for revolute mates between groups:
        // steering (pairs with the fork's lower 6003 connector, Z up at the same height),
        // the motor pulley on its output, and the servo pulley (mateServo + mateHorn above already pair).
        addMate(context, id + "mateSteering", vector(0 * mm, 0 * mm, lowerZ), ex, up, lowerPlate,
                "Steering axis (housing side; pairs with the fork's lower 6003 connector)");
        addMate(context, id + "mateMotorAxisPlate", vector(motorXY[0], motorXY[1], outputFace), motorX, up, top, "Motor axis (plate side)");
        addMate(context, id + "mateMotorAxisGear", vector(motorXY[0], motorXY[1], outputFace), motorX, up, motorGearParts, "Motor axis (pulley side)");

        // ---- COTS parts (simplified, for the picture) ----
        if (definition.includeCots == true)
        {
            const zUp = vector(0, 0, 1);
            const zDown = vector(0, 0, -1);
            cotsRing(context, id + "cotsLower6003", vector(0 * mm, 0 * mm, lowerZ + B6003_W), zDown, B6003_OD, TUBE_D, B6003_W, "6003 bearing", COTS_STEEL);
            cotsRing(context, id + "cotsUpper6003", vector(0 * mm, 0 * mm, upperZ1), zDown, B6003_OD, TUBE_D, B6003_W, "6003 bearing", COTS_STEEL);
            cotsRing(context, id + "cotsShaft608", vector(0 * mm, 0 * mm, topPlateTop - B608_W), zUp, B608_OD, 8 * mm, B608_W, "608 bearing", COTS_STEEL);
            // Posts: insert in each post's top, screw down through the top plate.
            for (var pi = 0; pi < size(posts); pi += 1)
            {
                cotsInsert(context, id + ("cotsPostInsert" ~ toString(pi)), vector(posts[pi][0], posts[pi][1], topZ), zDown);
                cotsScrew(context, id + ("cotsPostScrew" ~ toString(pi)), vector(posts[pi][0], posts[pi][1], topPlateTop), zDown,
                        screwSize(topPlateTop - topZ + 5.5 * mm));
            }
            // Servo bracket: inserts in its back wall, screws down through the plate's slots.
            for (var j = 0; j < 2; j += 1)
            {
                const wp = vector(wallScrewX * cos(sa) - wallScrewYs[j] * sin(sa), wallScrewX * sin(sa) + wallScrewYs[j] * cos(sa));
                cotsInsert(context, id + ("cotsBracketInsert" ~ toString(j)), vector(wp[0], wp[1], topZ), zDown);
                cotsScrew(context, id + ("cotsBracketScrew" ~ toString(j)), vector(wp[0], wp[1], topPlateTop), zDown, screwSize(topPlateTop - topZ + 5.5 * mm));
            }
            // Servo tabs: bolts down through the tabs (about 2.5 mm) and the mount, nylocks underneath.
            var ti = 0;
            for (var ty in [yMid - tabHalf, yMid + tabHalf])
            {
                for (var tx in [d - definition.servoTabAcross / 2, d + definition.servoTabAcross / 2])
                {
                    const wp = vector(tx * cos(sa) - ty * sin(sa), tx * sin(sa) + ty * cos(sa));
                    cotsScrew(context, id + ("cotsTabBolt" ~ toString(ti)), vector(wp[0], wp[1], mountTop + 2.5 * mm), zDown, 12 * mm);
                    cotsNut(context, id + ("cotsTabNut" ~ toString(ti)), vector(wp[0], wp[1], mountBottom), zDown);
                    ti += 1;
                }
            }
            // The servo pulley's 608 in the bearing cap; the cap's two countersunk screws into the shelves' inserts.
            cotsRing(context, id + "cots608Servo", vector(servoXY[0], servoXY[1], capBottom), zUp, B608_OD, B608_BORE, B608_W, "608 bearing", COTS_STEEL);
            ti = 0;
            for (var sy in [-1, 1])
            {
                const lx = capScrewX;
                const ly = sy * capScrewY;
                const wp = vector(lx * cos(sa) - ly * sin(sa), lx * sin(sa) + ly * cos(sa));
                cotsInsert(context, id + ("cotsCapInsert" ~ toString(ti)), vector(wp[0], wp[1], capBottom), zDown);
                cotsFlatScrew(context, id + ("cotsCapScrew" ~ toString(ti)), vector(wp[0], wp[1], boardBack + clampT), zDown, capScrewLength);
                ti += 1;
            }
            // Frame dovetails: an insert in each tail (the basket brings the screws).
            for (var fi = 0; fi < size(frameInserts); fi += 1)
                cotsInsert(context, id + ("cotsFrameInsert" ~ toString(fi)), frameInserts[fi].mouth, -frameInserts[fi].n);
            // Motor: 6 screws down through the top plate into the gearbox.
            for (var i = 0; i < 6; i += 1)
            {
                const a = i * 60 * degree + definition.motorAngle;
                cotsScrew(context, id + ("cotsMotorScrew" ~ toString(i)), vector(motorXY[0] + definition.motorBoltCircle / 2 * cos(a),
                        motorXY[1] + definition.motorBoltCircle / 2 * sin(a), topPlateTop), zDown, screwSize(definition.motorWeb + 4 * mm));
            }
            // The two drive pulleys' clamps, and the motor pulley's hex stub.
            cotsClamp(context, id + "cotsShaftClamp", vector(0 * mm, 0 * mm), definition.motorAngle + 180 * degree, drivePulleyTop, driveClampZ1, collarScrewX, collarR);
            cotsClamp(context, id + "cotsMotorClamp", vector(motorXY[0], motorXY[1]), definition.motorAngle + 180 * degree, motorPulleyTop, motorClampZ1, collarScrewX, collarR);
            const stub = hexPrism(context, id + "cotsStub", vector(motorXY[0], motorXY[1], outputFace - definition.outputSocketDepth), zUp,
                    motorClampZ1 - (outputFace - definition.outputSocketDepth), definition.hexAcrossFlats, 0 * mm);
            setProperty(context, { "entities" : stub, "propertyType" : PropertyType.NAME, "value" : "Motor hex stub (5 mm hex)" });
            setProperty(context, { "entities" : stub, "propertyType" : PropertyType.APPEARANCE, "value" : COTS_ALUMINIUM });
        }

        const xLine = line(vector(0, 0, 0) * meter, vector(1, 0, 0));
        const yLine = line(vector(0, 0, 0) * meter, vector(0, 1, 0));
        const zLine = line(vector(0, 0, 0) * meter, vector(0, 0, 1));
        const housingPrint = [
                { "part" : qUnion([forkOut.fork, modulePulley]), "rotation" : identityTransform(),
                  "name" : "fork top with the module pulley: upright (pause for the 6003)" },
                { "part" : lowerPlate, "rotation" : identityTransform(), "name" : "lower plate: as it sits" },
                { "part" : top, "rotation" : rotationAround(xLine, 180 * degree), "name" : "top plate: upside down, pockets opening up" },
                // Bracket: on its back wall, so the mount plate and the cap's shelves stand straight up from it.
                { "part" : bracket, "rotation" : rotationAround(yLine, 90 * degree) * rotationAround(zLine, -sa),
                  "name" : "servo bracket: on its back wall" },
                // Bearing cap: on its back too (the face against the bracket's wall), so the 608's seat is a teardrop pointing up.
                { "part" : cap, "rotation" : rotationAround(yLine, 90 * degree) * rotationAround(zLine, -sa),
                  "name" : "servo bearing cap: on its back" },
                { "part" : clampPlate, "rotation" : identityTransform(), "name" : "AS5600 clamp plate: flat, countersinks up" },
                { "part" : servoPulley, "rotation" : identityTransform(), "name" : "servo pulley: top up (pause for the magnet)" },
                { "part" : shaftGear, "rotation" : rotationAround(xLine, 180 * degree), "name" : "drive pulley on the hex: clamp hub down, sleeve up" },
                { "part" : motorGearParts, "rotation" : identityTransform(), "name" : "drive pulley on the motor: clamp hub up" }
        ];
        const housingVars = {
                "beltLength" : roundToPrecision(beltLength / mm, 1) * mm,
                "beltShortest" : roundToPrecision(beltShortest / mm, 1) * mm,
                "beltLongest" : roundToPrecision(beltLongest / mm, 1) * mm,
                "hexShaftLength" : roundToPrecision((driveClampZ1 - forkOut.shaftBottom) / mm, 1) * mm,
                "pauseForkTop6003" : roundToPrecision(bearingDropZ / mm, 2) * mm,
                "pauseServoPulleyMagnet" : roundToPrecision(magnetPauseZ / mm, 2) * mm,
                "motorScrew" : screwSize(definition.motorWeb + 4 * mm),
                "pulleyClampScrew" : screwSize(collarClampScrew),      // both drive pulleys' clamps
                "motorStubLength" : roundToPrecision(motorStubLength / mm, 1) * mm,
                "driveCentre" : roundToPrecision(driveC / mm, 2) * mm,
                "motorEndOffFloor" : roundToPrecision(capBottomZ / mm, 1) * mm
        };
        // The mate connectors worth keeping (for mating REV's models of the motor and servo): each with a
        // point inside the part that owns it, so a copy can find its own.
        const bracketInside = vector((wallIn + 2 * mm) * cos(sa) - yMid * sin(sa), (wallIn + 2 * mm) * sin(sa) + yMid * cos(sa), topZ - 2 * mm);
        const keyMateSpecs = [
                { "origin" : vector(motorXY[0], motorXY[1], mountZ), "x" : motorX, "z" : vector(0, 0, -1),
                  "inside" : vector(0 * mm, -definition.outerEdge + 5 * mm, topZ + 6 * mm), "name" : "Motor gearbox face (motor hangs down; X toward a mounting hole)" },
                { "origin" : vector(servoXY[0], servoXY[1], splineTop), "x" : servoAlong, "z" : vector(0, 0, 1),
                  "inside" : bracketInside, "name" : "Servo output spline top (Z up the spline, X along the body)" }];
        return { "print" : housingPrint, "vars" : housingVars, "warning" : pulleyJoin, "keyMates" : keyMateSpecs };
}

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

/**
 * A hexagonal prism starting at `start` and running `length` along `direction`. reliefDiameter > 0 adds
 * a round hole of that diameter on each corner (as a cutting tool: printed corners round off, and the
 * reliefs let the shaft's sharp corners in without opening up the flats).
 */
function hexPrism(context is Context, id is Id, start is Vector, direction is Vector, length is ValueWithUnits, acrossFlats is ValueWithUnits,
    reliefDiameter is ValueWithUnits) returns Query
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
    hexReliefCircles(sketch, cornerRadius, reliefDiameter, 60 * degree);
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
    // Only the motor's, the servo's and the hubs' mate connectors are made now (keyMates); the others
    // are kept in the code as a record of where things go, and the COTS parts are built from them.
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
 * backDepth > 0 also extrudes the heel outline that far on back from the heel (body id + "back").
 */
function bevelGear(context is Context, id is Id, apex is Vector, axisDir is Vector, xDir is Vector, teeth is number,
    delta is ValueWithUnits, m is ValueWithUnits, x is number, toeFraction is number, phase is ValueWithUnits,
    backlash is ValueWithUnits, backDepth is ValueWithUnits) returns Query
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
    // Optionally the heel's tooth outline carried straight on back, away from the apex (id + "back").
    if (backDepth > 0 * millimeter)
    {
        opExtrude(context, id + "back", { "entities" : qSketchRegion(heelId), "direction" : axisDir,
                "endBound" : BoundingType.BLIND, "endDepth" : backDepth });
    }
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
    skRectangle(slotSketch, "slot", { "firstCorner" : vector(0 * mm, -CLAMP.slotHalf), "secondCorner" : vector(outerR + 1 * mm, CLAMP.slotHalf) });
    skSolve(slotSketch);
    opExtrude(context, id + "slot", { "entities" : qSketchRegion(slotSketchId), "direction" : vector(0, 0, 1),
            "endBound" : BoundingType.BLIND, "endDepth" : z1 - z0 + 1 * mm });
    opDeleteBodies(context, id + "deleteSlotSketch", { "entities" : qCreatedBy(slotSketchId, EntityType.BODY) });
    fCylinder(context, id + "screw", { "bottomCenter" : clampPoint(c3, u, v, screwX, -outerR - 1 * mm, zm), "topCenter" : clampPoint(c3, u, v, screwX, outerR + 1 * mm, zm),
            "radius" : definition.clearanceHole / 2 });
    // The head sinks in to CLAMP.seat from the slot; the insert's hole goes the standard depth in from the far side.
    // Both start outside the hub all round (its side curves out past chord on the axis side of the screw).
    fCylinder(context, id + "head", { "bottomCenter" : clampPoint(c3, u, v, screwX, -outerR - 1 * mm, zm), "topCenter" : clampPoint(c3, u, v, screwX, -CLAMP.seat, zm),
            "radius" : 2.9 * mm });
    fCylinder(context, id + "insert", { "bottomCenter" : clampPoint(c3, u, v, screwX, chord - definition.insertDepth, zm), "topCenter" : clampPoint(c3, u, v, screwX, outerR + 1 * mm, zm),
            "radius" : definition.insertHole / 2 });
    return [qCreatedBy(id + "slot", EntityType.BODY), qCreatedBy(id + "screw", EntityType.BODY),
            qCreatedBy(id + "head", EntityType.BODY), qCreatedBy(id + "insert", EntityType.BODY)];
}

/** A hex prism on the steering axis from z0 to z1. */
function housingHex(context is Context, id is Id, z0 is ValueWithUnits, z1 is ValueWithUnits, acrossFlats is ValueWithUnits,
    reliefDiameter is ValueWithUnits) returns Query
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
    hexReliefCircles(sketch, cornerRadius, reliefDiameter, 60 * degree);
    skSolve(sketch);
    opExtrude(context, id + "extrude", { "entities" : qSketchRegion(sketchId), "direction" : vector(0, 0, 1),
            "endBound" : BoundingType.BLIND, "endDepth" : z1 - z0 });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(sketchId, EntityType.BODY) });
    return qCreatedBy(id + "extrude", EntityType.BODY);
}

/**
 * Tools for a slot of radius r through z0..z1, centred on center (2D) and running halfLen either way along
 * dir (unitless 2D). halfLen 0 gives a plain round hole.
 */
function slotTool(context is Context, id is Id, center is Vector, dir is Vector, halfLen is ValueWithUnits, r is ValueWithUnits,
    z0 is ValueWithUnits, z1 is ValueWithUnits) returns array
{
    const sketchId = id + "sketch";
    const u = vector(dir[0], dir[1], 0);
    const sketch = newSketchOnPlane(context, sketchId, { "sketchPlane" : plane(vector(center[0], center[1], z0), vector(0, 0, 1), u) });
    if (halfLen > 0 * millimeter)
    {
        skCircle(sketch, "end1", { "center" : vector(-halfLen, 0 * millimeter), "radius" : r });
        skCircle(sketch, "end2", { "center" : vector(halfLen, 0 * millimeter), "radius" : r });
        skRectangle(sketch, "middle", { "firstCorner" : vector(-halfLen, -r), "secondCorner" : vector(halfLen, r) });
    }
    else
        skCircle(sketch, "hole", { "center" : vector(0, 0) * millimeter, "radius" : r });
    skSolve(sketch);
    opExtrude(context, id + "extrude", { "entities" : qSketchRegion(sketchId), "direction" : vector(0, 0, 1),
            "endBound" : BoundingType.BLIND, "endDepth" : z1 - z0 });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(sketchId, EntityType.BODY) });
    return [qCreatedBy(id + "extrude", EntityType.BODY)];
}

/**
 * A vertical dovetail standing out from a face: base is on the face at the tail's centre line and at
 * the bottom (z), n the unitless horizontal direction it stands out in. Its top is at top at the neck
 * and slopes down 45 degrees to the tip. clearance grows it all round (for the slot that takes it); back
 * runs it that far behind the face (into its block, or out past the basket's face for a slot).
 */
function dovetailSolid(context is Context, id is Id, base is Vector, n is Vector, clearance is ValueWithUnits, back is ValueWithUnits,
    top is ValueWithUnits) returns Query
{
    return dovetailSolidSized(context, id, base, n, clearance, back, top, FRAME.tailNeck, FRAME.tailFlare, FRAME.tailDepth);
}

/** dovetailSolid at a given size (neck and flare widths, depth). */
function dovetailSolidSized(context is Context, id is Id, base is Vector, n is Vector, clearance is ValueWithUnits, back is ValueWithUnits,
    top is ValueWithUnits, neckW is ValueWithUnits, flareW is ValueWithUnits, depthD is ValueWithUnits) returns Query
{
    const mm = millimeter;
    const zHat = vector(0, 0, 1);
    const neck = neckW / 2 + clearance;
    const flare = flareW / 2 + clearance;
    const depth = depthD + clearance;
    const taper = (flare - neck) / depth;
    const sketchId = id + "sketch";
    const sketch = newSketchOnPlane(context, sketchId, { "sketchPlane" : plane(base, zHat, n) });
    skPolyline(sketch, "tail", { "points" : [
            vector(-back, -(neck - taper * back)), vector(depth, -flare), vector(depth, flare), vector(-back, neck - taper * back),
            vector(-back, -(neck - taper * back))] });
    skSolve(sketch);
    opExtrude(context, id + "extrude", { "entities" : qSketchRegion(sketchId), "direction" : zHat,
            "endBound" : BoundingType.BLIND, "endDepth" : top - base[2] });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(sketchId, EntityType.BODY) });
    const tail = qCreatedBy(id + "extrude", EntityType.BODY);
    // The 45 degree top: cut away everything above a line falling from (neck, top) toward the tip.
    const side = cross(n, zHat);
    const wedgeId = id + "wedgeSketch";
    const wedge = newSketchOnPlane(context, wedgeId, { "sketchPlane" :
            plane(vector(base[0], base[1], top) - side * (flare + 2 * mm), side, n) });
    skPolyline(wedge, "wedge", { "points" : [vector(0 * mm, 0 * mm), vector(depth + 5 * mm, -(depth + 5 * mm)),
            vector(depth + 5 * mm, 10 * mm), vector(0 * mm, 10 * mm), vector(0 * mm, 0 * mm)] });
    skSolve(wedge);
    opExtrude(context, id + "wedge", { "entities" : qSketchRegion(wedgeId), "direction" : side,
            "endBound" : BoundingType.BLIND, "endDepth" : 2 * flare + 4 * mm });
    opDeleteBodies(context, id + "deleteWedgeSketch", { "entities" : qCreatedBy(wedgeId, EntityType.BODY) });
    opBoolean(context, id + "slope", { "tools" : qCreatedBy(id + "wedge", EntityType.BODY), "targets" : tail,
            "operationType" : BooleanOperationType.SUBTRACTION });
    return tail;
}

/** A box in face coordinates: x from u0 to u1, n0 to n1 in from the face (at y = faceY), z from z0 to z1. */
function faceBox(context is Context, id is Id, faceY is ValueWithUnits, u0 is ValueWithUnits, u1 is ValueWithUnits, n0 is ValueWithUnits,
    n1 is ValueWithUnits, z0 is ValueWithUnits, z1 is ValueWithUnits) returns Query
{
    fCuboid(context, id, { "corner1" : vector(u0, faceY + n0, z0), "corner2" : vector(u1, faceY + n1, z1) });
    return qCreatedBy(id, EntityType.BODY);
}

/**
 * Without the connector block (stock wiring: REV's own cables run straight to the hubs), the L's cut-away
 * corner stays open as the way out for the module's cables, and the top plate gets a zip-tie slot
 * beside each of the corner's two faces, 3 mm in from it. A small tie down through the slot and back
 * round the plate's edge holds the bundle coming up the corner against that edge (the edge is the
 * loop's other side, so one slot a tie).
 */
function moduleCornerTies(context is Context, id is Id, top is Query, armEdge is ValueWithUnits, iE is ValueWithUnits,
    topZ is ValueWithUnits, topPlateTop is ValueWithUnits)
{
    const mm = millimeter;
    const w = FRAME.tieSlotWidth;
    const t = FRAME.tieSlotHeight;
    const inset = 3 * mm + t / 2;                            // slot centre in from the corner's face
    var cuts = [];
    var k = 0;
    // (along each face, in the half of the corner nearer the module's middle: the other half has a frame
    // pillar under the plate)
    for (var u in [armEdge + 5 * mm])
    {
        // in the arm along y (the corner's x = armEdge face): slot long along y
        fCuboid(context, id + ("a" ~ toString(k)), { "corner1" : vector(armEdge - inset - t / 2, u - w / 2, topZ - 1 * mm),
                "corner2" : vector(armEdge - inset + t / 2, u + w / 2, topPlateTop + 1 * mm) });
        // in the arm along x (the corner's y = armEdge face): slot long along x
        fCuboid(context, id + ("b" ~ toString(k)), { "corner1" : vector(u - w / 2, armEdge - inset - t / 2, topZ - 1 * mm),
                "corner2" : vector(u + w / 2, armEdge - inset + t / 2, topPlateTop + 1 * mm) });
        cuts = concatenateArrays([cuts, [qCreatedBy(id + ("a" ~ toString(k)), EntityType.BODY), qCreatedBy(id + ("b" ~ toString(k)), EntityType.BODY)]]);
        k += 1;
    }
    opBoolean(context, id + "cuts", { "tools" : qUnion(cuts), "targets" : top, "operationType" : BooleanOperationType.SUBTRACTION });
}

/**
 * The module's connector block (MODULE_PORT), joined to the top plate in its cut-away corner:
 * open underneath, so the module's own leads come up the corner into the backs of the connectors.
 * Prints with the plate, upside down.
 */
function moduleConnectorBlock(context is Context, id is Id, top is Query, armEdge is ValueWithUnits, iE is ValueWithUnits,
    topZ is ValueWithUnits, topPlateTop is ValueWithUnits)
{
    const mm = millimeter;
    const mp = MODULE_PORT;
    const pp = POWERPOLE_PAIR;
    const xf = mp.face;
    const y0 = armEdge + mp.basketGap;
    const ppIn = pp.long + 2 * mp.ppFit;                    // the 2 x 2 Powerpoles' pocket, square
    const y1 = y0 + 2 * mp.side + max(ppIn, mp.keystoneW + 2 * mm);
    const yc = (y0 + y1) / 2;
    const ppDepth = pp.length - mp.ppProud;                 // pocket depth behind the face
    const zk1 = topPlateTop - 2 * mm;                       // keystone cut-out, top...
    const zk0 = zk1 - mp.keystoneH;
    const zp1 = zk0 - 2 * mm;                               // Powerpoles below it
    const zp0 = zp1 - ppIn;
    const zb = zp0 - 2 * mm;                                // the block's bottom
    if (xf - mp.wall - 30 * mm < armEdge + 3 * mm || xf - ppDepth - mp.ledge - 10 * mm < armEdge)
        throw regenError("The module's connector block is too shallow: move MODULE_PORT.face out.", []);
    // The block: from the corner's x = armEdge face out to the face; in the corner (x up to innerEdge) it
    // also fills over to y = armEdge, so it joins both arms of the plate.
    const blk = [qCreatedBy(id + "body", EntityType.BODY), qCreatedBy(id + "corner", EntityType.BODY)];
    fCuboid(context, id + "body", { "corner1" : vector(armEdge - 0.01 * mm, y0, zb), "corner2" : vector(xf, y1, topPlateTop) });
    fCuboid(context, id + "corner", { "corner1" : vector(armEdge - 0.01 * mm, armEdge - 0.01 * mm, topZ), "corner2" : vector(iE, y1, topPlateTop) });
    opBoolean(context, id + "join", { "tools" : qUnion(concatenateArrays([[top], blk])), "operationType" : BooleanOperationType.UNION });
    var cuts = [];
    // inside: hollow behind the connectors, open at the bottom (the leads come up the corner)
    fCuboid(context, id + "hollow", { "corner1" : vector(armEdge + 1.5 * mm, y0 + mp.side, zb - 1 * mm), "corner2" : vector(xf - mp.wall, y1 - mp.side, topZ) });
    cuts = append(cuts, qCreatedBy(id + "hollow", EntityType.BODY));
    // keystone cut-out through the face wall
    fCuboid(context, id + "keystone", { "corner1" : vector(xf - mp.wall - 1 * mm, yc - mp.keystoneW / 2, zk0), "corner2" : vector(xf + 1 * mm, yc + mp.keystoneW / 2, zk1) });
    cuts = append(cuts, qCreatedBy(id + "keystone", EntityType.BODY));
    opBoolean(context, id + "cuts", { "tools" : qUnion(cuts), "targets" : top, "operationType" : BooleanOperationType.SUBTRACTION });
    // Powerpole pocket: a square tube from the face back ppDepth, ending in a ledge with a hole for the wires
    // (put back inside the hollow, then cut)
    fCuboid(context, id + "ppTube", { "corner1" : vector(xf - ppDepth - mp.ledge, y0, zp0 - 2 * mm), "corner2" : vector(xf, y1, zp1 + 2 * mm) });
    opBoolean(context, id + "ppTubeOn", { "tools" : qUnion([top, qCreatedBy(id + "ppTube", EntityType.BODY)]), "operationType" : BooleanOperationType.UNION });
    fCuboid(context, id + "ppHole", { "corner1" : vector(xf - ppDepth, yc - ppIn / 2, zp0), "corner2" : vector(xf + 1 * mm, yc + ppIn / 2, zp1) });
    fCuboid(context, id + "ppWires", { "corner1" : vector(xf - ppDepth - mp.ledge - 1 * mm, yc - ppIn / 2 + 2 * mm, zp0 + 2 * mm),
            "corner2" : vector(xf - ppDepth + 0.5 * mm, yc + ppIn / 2 - 2 * mm, zp1 - 2 * mm) });
    opBoolean(context, id + "ppCuts", { "tools" : qUnion([qCreatedBy(id + "ppHole", EntityType.BODY), qCreatedBy(id + "ppWires", EntityType.BODY)]),
            "targets" : top, "operationType" : BooleanOperationType.SUBTRACTION });
}

/** A prism: a closed polygon of (x, z) points (absolute), from y0 to y1. */
function prismXZ(context is Context, id is Id, y0 is ValueWithUnits, y1 is ValueWithUnits, pts is array) returns Query
{
    const sketchId = id + "sketch";
    const sketch = newSketchOnPlane(context, sketchId, { "sketchPlane" : plane(vector(0 * meter, y0, 0 * meter), vector(0, -1, 0), vector(1, 0, 0)) });
    skPolyline(sketch, "outline", { "points" : pts });
    skSolve(sketch);
    opExtrude(context, id + "extrude", { "entities" : qSketchRegion(sketchId), "direction" : vector(0, 1, 0),
            "endBound" : BoundingType.BLIND, "endDepth" : y1 - y0 });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(sketchId, EntityType.BODY) });
    return qCreatedBy(id + "extrude", EntityType.BODY);
}

/** A prism: a closed polygon of (y, z) points (absolute), from x0 to x1. */
function prismYZ(context is Context, id is Id, x0 is ValueWithUnits, x1 is ValueWithUnits, pts is array) returns Query
{
    const sketchId = id + "sketch";
    const sketch = newSketchOnPlane(context, sketchId, { "sketchPlane" : plane(vector(x0, 0 * meter, 0 * meter), vector(1, 0, 0), vector(0, 1, 0)) });
    skPolyline(sketch, "outline", { "points" : pts });
    skSolve(sketch);
    opExtrude(context, id + "extrude", { "entities" : qSketchRegion(sketchId), "direction" : vector(1, 0, 0),
            "endBound" : BoundingType.BLIND, "endDepth" : x1 - x0 });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(sketchId, EntityType.BODY) });
    return qCreatedBy(id + "extrude", EntityType.BODY);
}

/**
 * A round hole in an upright wall, as (x, z) points: a circle round the bottom, and over the top two
 * lines at BASKET_SLOPE meeting in a point (cut flat at zMax if the point would be higher).
 */
function teardropPoints(cx is ValueWithUnits, cz is ValueWithUnits, r is ValueWithUnits, zMax is ValueWithUnits) returns array
{
    const sl = BASKET_SLOPE;
    const a0 = 90 * degree - sl;                       // where the circle's tangent is at the slope (55 deg from +x)...
    var pts = [];
    for (var i = 0; i <= 58; i += 1)                   // ... clockwise round the bottom to 125 deg
    {
        const a = a0 - (360 * degree - 2 * sl) * i / 58;
        pts = append(pts, vector(cx + r * cos(a), cz + r * sin(a)));
    }
    const apex = cz + r / cos(sl);
    if (apex <= zMax)
        pts = append(pts, vector(cx, apex));
    else
    {
        const w = (apex - zMax) / tan(sl);
        pts = concatenateArrays([pts, [vector(cx - w, zMax), vector(cx + w, zMax)]]);
    }
    return append(pts, pts[0]);
}

/**
 * The eyebrows' moving parts, at rest: two brows, the lift bar behind the wall and the crank on the brow
 * servo's spline (see the face in basketBody for where everything is). With cots, the screws, washers
 * and nylocks.
 *
 * Each brow (printed face down: the countersinks are on its face) turns on an M3 x 12 countersunk screw
 * through the wall at its outer end, a washer and nylock behind, snug but free. Its inner end has an
 * M3 x 18 countersunk screw through a slot in the wall and a short slot in the bar (the brow's end swings
 * on an arc, the bar only goes up and down), a washer and nylock behind the bar. A 0.5 mm ring round each
 * screw on the brow's back keeps it off the wall and the eyes. The bar slides on a key up the wall's back,
 * so it can't tilt, and its pin rides in the crank's slot (open at the end, for fitting it); the crank
 * presses onto the spline and the bar in front keeps it there.
 */
function browParts(context is Context, id is Id, faceY is ValueWithUnits, xMid is ValueWithUnits, top is ValueWithUnits, eyeXs is array, cots is boolean)
{
    const mm = millimeter;
    const wall = FRAME.basketWall;
    const browZ = top - FACE.browDrop;
    const zs = browZ - FACE.browScrewAbovePin;
    const innerXs = [xMid - FACE.browInner, xMid + FACE.browInner];
    const pivotXs = [eyeXs[0] - FACE.browPivotOut, eyeXs[1] + FACE.browPivotOut];
    const pinX = xMid + FACE.browCrank;
    const barN0 = wall + 0.3 * mm;
    const barN1 = barN0 + FACE.browBarThick;
    const crankN0 = barN1 + 0.3 * mm;
    const crankN1 = crankN0 + 5 * mm;
    const n0 = -0.5 * mm - FACE.browThick;                  // the brow's face
    const hr = FACE.browHeight / 2;
    // ---- brows ----
    for (var ei = 0; ei < 2; ei += 1)
    {
        const bid = id + ("brow" ~ toString(ei));
        const ends = [pivotXs[ei], innerXs[ei]];
        var bits = [faceBox(context, bid + "bar", faceY, min(ends[0], ends[1]), max(ends[0], ends[1]), n0, -0.5 * mm, browZ - hr, browZ + hr)];
        var holes = [];
        for (var k = 0; k < 2; k += 1)
        {
            const kk = toString(k);
            fCylinder(context, bid + ("end" ~ kk), { "bottomCenter" : vector(ends[k], faceY + n0, browZ), "topCenter" : vector(ends[k], faceY - 0.5 * mm, browZ), "radius" : hr });
            fCylinder(context, bid + ("ring" ~ kk), { "bottomCenter" : vector(ends[k], faceY - 0.51 * mm, browZ), "topCenter" : vector(ends[k], faceY, browZ), "radius" : 3.5 * mm });
            bits = concatenateArrays([bits, [qCreatedBy(bid + ("end" ~ kk), EntityType.BODY), qCreatedBy(bid + ("ring" ~ kk), EntityType.BODY)]]);
            fCone(context, bid + ("sink" ~ kk), { "bottomCenter" : vector(ends[k], faceY + n0 - 0.01 * mm, browZ), "topCenter" : vector(ends[k], faceY + n0 + 1.6 * mm, browZ),
                    "bottomRadius" : 3.25 * mm, "topRadius" : 1.65 * mm });
            fCylinder(context, bid + ("hole" ~ kk), { "bottomCenter" : vector(ends[k], faceY + n0 - 1 * mm, browZ), "topCenter" : vector(ends[k], faceY + 1 * mm, browZ),
                    "radius" : HOUSING_FIXED.clearanceHole / 2 });
            holes = concatenateArrays([holes, [qCreatedBy(bid + ("sink" ~ kk), EntityType.BODY), qCreatedBy(bid + ("hole" ~ kk), EntityType.BODY)]]);
        }
        opBoolean(context, bid + "join", { "tools" : qUnion(bits), "operationType" : BooleanOperationType.UNION });
        opBoolean(context, bid + "holes", { "tools" : qUnion(holes), "targets" : bits[0], "operationType" : BooleanOperationType.SUBTRACTION });
        setProperty(context, { "entities" : bits[0], "propertyType" : PropertyType.NAME, "value" : "Eyebrow (print face down)" });
        setProperty(context, { "entities" : bits[0], "propertyType" : PropertyType.APPEARANCE, "value" : color(0.22, 0.13, 0.07) });
    }
    // ---- lift bar: slots for the brows' inner screws, a groove for the key, a pin back into the crank ----
    const bar = faceBox(context, id + "bar", faceY, innerXs[0] - 5.2 * mm, innerXs[1] + 5.2 * mm, barN0, barN1, zs - 4.5 * mm, browZ + 1.7 * mm + 2.5 * mm);
    fCylinder(context, id + "pin", { "bottomCenter" : vector(pinX, faceY + barN1 - 0.01 * mm, zs), "topCenter" : vector(pinX, faceY + crankN1 - 0.5 * mm, zs), "radius" : 2 * mm });
    opBoolean(context, id + "barPin", { "tools" : qUnion([bar, qCreatedBy(id + "pin", EntityType.BODY)]), "operationType" : BooleanOperationType.UNION });
    var barCuts = [faceBox(context, id + "groove", faceY, xMid - 7.3 * mm, xMid - 4.7 * mm, barN0 - 1 * mm, wall + 2.1 * mm, zs - 20 * mm, browZ + 20 * mm)];
    for (var ei = 0; ei < 2; ei += 1)
        barCuts = append(barCuts, faceBox(context, id + ("barSlot" ~ toString(ei)), faceY, innerXs[ei] - 2.2 * mm, innerXs[ei] + 2.2 * mm, barN0 - 1 * mm, barN1 + 1 * mm,
                browZ - 1.7 * mm, browZ + 1.7 * mm));
    opBoolean(context, id + "barCuts", { "tools" : qUnion(barCuts), "targets" : bar, "operationType" : BooleanOperationType.SUBTRACTION });
    setProperty(context, { "entities" : bar, "propertyType" : PropertyType.NAME, "value" : "Eyebrow lift bar (print flat, pin up)" });
    // ---- crank: on the spline, a slot open at its end for the bar's pin ----
    fCylinder(context, id + "hub", { "bottomCenter" : vector(xMid, faceY + crankN0, zs), "topCenter" : vector(xMid, faceY + crankN1, zs), "radius" : 4.7 * mm });
    const arm = faceBox(context, id + "arm", faceY, xMid, xMid + 16.5 * mm, crankN0, crankN1, zs - 4.2 * mm, zs + 4.2 * mm);
    opBoolean(context, id + "crank", { "tools" : qUnion([qCreatedBy(id + "hub", EntityType.BODY), arm]), "operationType" : BooleanOperationType.UNION });
    const slot = faceBox(context, id + "crankSlot", faceY, xMid + 9 * mm, xMid + 17 * mm, crankN0 - 1 * mm, crankN1 + 1 * mm, zs - 2.2 * mm, zs + 2.2 * mm);
    fCylinder(context, id + "socket", { "bottomCenter" : vector(xMid, faceY + crankN1 + 0.1 * mm, zs), "topCenter" : vector(xMid, faceY + crankN1 - FACE.splineEngage, zs),
            "radius" : FACE.splineHole / 2 });
    opBoolean(context, id + "crankCuts", { "tools" : qUnion([slot, qCreatedBy(id + "socket", EntityType.BODY)]), "targets" : qCreatedBy(id + "hub", EntityType.BODY),
            "operationType" : BooleanOperationType.SUBTRACTION });
    setProperty(context, { "entities" : qCreatedBy(id + "hub", EntityType.BODY), "propertyType" : PropertyType.NAME, "value" : "Eyebrow crank (print face down)" });
    if (!cots)
        return;
    // ---- COTS ----
    const y = vector(0, 1, 0);
    for (var ei = 0; ei < 2; ei += 1)
    {
        const e = toString(ei);
        cotsFlatScrew(context, id + ("pivotScrew" ~ e), vector(pivotXs[ei], faceY + n0, browZ), y, 12 * mm);
        cotsRing(context, id + ("pivotWasher" ~ e), vector(pivotXs[ei], faceY + wall, browZ), y, 7 * mm, 3.2 * mm, 0.5 * mm, "M3 washer", COTS_STEEL);
        cotsNut(context, id + ("pivotNut" ~ e), vector(pivotXs[ei], faceY + wall + 0.5 * mm, browZ), y);
        cotsFlatScrew(context, id + ("innerScrew" ~ e), vector(innerXs[ei], faceY + n0, browZ), y, 18 * mm);
        cotsRing(context, id + ("innerWasher" ~ e), vector(innerXs[ei], faceY + barN1, browZ), y, 7 * mm, 3.2 * mm, 0.5 * mm, "M3 washer", COTS_STEEL);
        cotsNut(context, id + ("innerNut" ~ e), vector(innerXs[ei], faceY + barN1 + 0.5 * mm, browZ), y);
    }
}

/** An M3 countersunk (flat head) screw: head's top face at headTop, shank along dir; length overall. */
function cotsFlatScrew(context is Context, id is Id, headTop is Vector, dir is Vector, length is ValueWithUnits)
{
    const mm = millimeter;
    fCone(context, id + "head", { "bottomCenter" : headTop, "topCenter" : headTop + dir * 1.5 * mm, "bottomRadius" : 3 * mm, "topRadius" : 1.5 * mm });
    fCylinder(context, id + "shank", { "bottomCenter" : headTop + dir * 1.49 * mm, "topCenter" : headTop + dir * length, "radius" : 1.5 * mm });
    const screw = qUnion([qCreatedBy(id + "head", EntityType.BODY), qCreatedBy(id + "shank", EntityType.BODY)]);
    opBoolean(context, id + "join", { "tools" : screw, "operationType" : BooleanOperationType.UNION });
    setProperty(context, { "entities" : screw, "propertyType" : PropertyType.NAME,
            "value" : "M3 x " ~ toString(roundToPrecision(length / mm, 1)) ~ " countersunk screw" });
    setProperty(context, { "entities" : screw, "propertyType" : PropertyType.APPEARANCE, "value" : COTS_STEEL });
}

/**
 * An eye: a white disc, its face at centre (on the face's outside, y = centre's y), a boss on its
 * back for the servo's spline, and an iris and pupil inlaid off-centre (below the centre as built,
 * so the servo's middle position looks down; it swings left and right from there). Three parts, to
 * print face down in three colours.
 */
function eyeDisc(context is Context, id is Id, centre is Vector, cradleN is ValueWithUnits)
{
    const mm = millimeter;
    const n = vector(0, 1, 0);                                   // into the robot
    fCylinder(context, id + "disc", { "bottomCenter" : centre, "topCenter" : centre + n * FACE.discThick, "radius" : FACE.disc / 2 });
    fCylinder(context, id + "boss", { "bottomCenter" : centre + n * (FACE.discThick - 0.01 * mm), "topCenter" : centre + n * (FACE.discThick + FACE.bossLen),
            "radius" : FACE.bossDia / 2 });
    const disc = qUnion([qCreatedBy(id + "disc", EntityType.BODY), qCreatedBy(id + "boss", EntityType.BODY)]);
    opBoolean(context, id + "join", { "tools" : disc, "operationType" : BooleanOperationType.UNION });
    if (FACE.irisOffset - FACE.irisDia / 2 < 3 * mm || FACE.irisOffset + FACE.irisDia / 2 > FACE.disc / 2 - 1 * mm)
        throw regenError("The iris must stay clear of the eye's centre (the screw) and inside the disc: check FACE.irisOffset.", []);
    const ic = centre - vector(0 * mm, 0 * mm, FACE.irisOffset);
    fCylinder(context, id + "iris", { "bottomCenter" : ic, "topCenter" : ic + n * FACE.inlay, "radius" : FACE.irisDia / 2 });
    fCylinder(context, id + "pupil", { "bottomCenter" : ic, "topCenter" : ic + n * FACE.inlay, "radius" : FACE.pupilDia / 2 });
    opBoolean(context, id + "irisRing", { "tools" : qCreatedBy(id + "pupil", EntityType.BODY), "targets" : qCreatedBy(id + "iris", EntityType.BODY),
            "operationType" : BooleanOperationType.SUBTRACTION, "keepTools" : true });
    opBoolean(context, id + "inlays", { "tools" : qUnion([qCreatedBy(id + "iris", EntityType.BODY), qCreatedBy(id + "pupil", EntityType.BODY)]),
            "targets" : disc, "operationType" : BooleanOperationType.SUBTRACTION, "keepTools" : true });
    var eye = disc;
    if (cradleN > 0 * mm)
    {
        // Geared (see FACE_GEARS): a shaft straight back, round through the cradle plate (cradleN is its back face),
        // hex for the gear's hub, then a smaller round end in the carrier. Printed face down, it stands straight up.
        const G = FACE_GEARS;
        const hexN1 = G.gearN0 + G.width + 0.5 * mm;
        const rearN1 = G.gearN0 + G.width - FACE.splineEngage + FACE.sg90SplineToTab + 1 * mm;
        fCylinder(context, id + "shaft", { "bottomCenter" : centre + n * (FACE.discThick + FACE.bossLen - 0.01 * mm), "topCenter" : centre + n * cradleN,
                "radius" : G.shaftDia / 2 });
        const hex = hexPrism(context, id + "shaftHex", centre + n * (cradleN - 0.01 * mm), n, hexN1 - cradleN + 0.01 * mm, G.hexAF, 0 * mm);
        fCylinder(context, id + "shaftEnd", { "bottomCenter" : centre + n * (hexN1 - 0.01 * mm), "topCenter" : centre + n * rearN1, "radius" : G.rearDia / 2 });
        opBoolean(context, id + "shaftOn", { "tools" : qUnion([disc, qCreatedBy(id + "shaft", EntityType.BODY), hex, qCreatedBy(id + "shaftEnd", EntityType.BODY)]),
                "operationType" : BooleanOperationType.UNION });
        eye = qUnion([disc, qCreatedBy(id + "shaft", EntityType.BODY), hex, qCreatedBy(id + "shaftEnd", EntityType.BODY)]);
    }
    else
    {
        fCylinder(context, id + "spline", { "bottomCenter" : centre + n * (FACE.discThick + FACE.bossLen + 1 * mm),
                "topCenter" : centre + n * (FACE.discThick + FACE.bossLen - FACE.splineEngage - 0.5 * mm), "radius" : FACE.splineHole / 2 });
        fCylinder(context, id + "screw", { "bottomCenter" : centre - n * 1 * mm, "topCenter" : centre + n * (FACE.discThick + FACE.bossLen), "radius" : 1.1 * mm });
        opBoolean(context, id + "holes", { "tools" : qUnion([qCreatedBy(id + "spline", EntityType.BODY), qCreatedBy(id + "screw", EntityType.BODY)]),
                "targets" : disc, "operationType" : BooleanOperationType.SUBTRACTION });
    }
    setProperty(context, { "entities" : eye, "propertyType" : PropertyType.NAME,
            "value" : cradleN > 0 * mm ? "Eye with its shaft (white; print face down)" : "Eye (white; print face down)" });
    setProperty(context, { "entities" : eye, "propertyType" : PropertyType.APPEARANCE, "value" : color(0.96, 0.96, 0.94) });
    setProperty(context, { "entities" : qCreatedBy(id + "iris", EntityType.BODY), "propertyType" : PropertyType.NAME, "value" : "Eye: iris (blue)" });
    setProperty(context, { "entities" : qCreatedBy(id + "iris", EntityType.BODY), "propertyType" : PropertyType.APPEARANCE, "value" : color(0.1, 0.4, 0.9) });
    setProperty(context, { "entities" : qCreatedBy(id + "pupil", EntityType.BODY), "propertyType" : PropertyType.NAME, "value" : "Eye: pupil (black)" });
    setProperty(context, { "entities" : qCreatedBy(id + "pupil", EntityType.BODY), "propertyType" : PropertyType.APPEARANCE, "value" : color(0.03, 0.03, 0.03) });
}

/** The geared eyes' gears (see FACE_GEARS): an eye gear with a long hub on each eye's shaft, and the central gear on the MG90. */
function eyeGears(context is Context, id is Id, faceY is ValueWithUnits, xMid is ValueWithUnits, eyeXs is array, eyeZ is ValueWithUnits,
    cradleN is ValueWithUnits)
{
    const mm = millimeter;
    const G = FACE_GEARS;
    const centreDist = (eyeXs[1] - eyeXs[0]) / 2;
    const m = 2 * centreDist / (G.eyeTeeth + G.centralTeeth);       // the module that makes them mesh at the eyes' spacing
    const y0 = faceY + G.gearN0;
    const y1 = y0 + G.width;
    // phases: the central gear has a tooth pointing at each eye (40 teeth: at 0 and 180 degrees); the eye gears a gap
    const eyePhase = 180 * degree / G.eyeTeeth;
    for (var ei = 0; ei < 2; ei += 1)
    {
        const gid = id + ("eye" ~ toString(ei));
        const teeth = prismXZ(context, gid + "teeth", y0, y1, spurGearXZ(eyeXs[ei], eyeZ, G.eyeTeeth, m, eyePhase, G.backlash));
        fCylinder(context, gid + "hub", { "bottomCenter" : vector(eyeXs[ei], faceY + cradleN + 0.3 * mm, eyeZ), "topCenter" : vector(eyeXs[ei], y0 + 0.01 * mm, eyeZ),
                "radius" : G.hubDia / 2 });
        const gear = qUnion([teeth, qCreatedBy(gid + "hub", EntityType.BODY)]);
        opBoolean(context, gid + "join", { "tools" : gear, "operationType" : BooleanOperationType.UNION });
        const bore = hexPrism(context, gid + "bore", vector(eyeXs[ei], faceY + cradleN, eyeZ), vector(0, 1, 0), G.gearN0 + G.width - cradleN + 1 * mm,
                G.hexAF + G.hexFit, 0 * mm);
        opBoolean(context, gid + "boreCut", { "tools" : bore, "targets" : gear, "operationType" : BooleanOperationType.SUBTRACTION });
        setProperty(context, { "entities" : gear, "propertyType" : PropertyType.NAME,
                "value" : "Eye gear " ~ toString(G.eyeTeeth) ~ "T (on the eye's hex; print teeth down)" });
    }
    const cid = id + "central";
    const central = prismXZ(context, cid + "teeth", y0, y1, spurGearXZ(xMid, eyeZ, G.centralTeeth, m, 0 * degree, G.backlash));
    fCylinder(context, cid + "spline", { "bottomCenter" : vector(xMid, y1 + 1 * mm, eyeZ), "topCenter" : vector(xMid, y1 - FACE.splineEngage, eyeZ),
            "radius" : FACE.splineHole / 2 });
    fCylinder(context, cid + "screw", { "bottomCenter" : vector(xMid, y0 - 1 * mm, eyeZ), "topCenter" : vector(xMid, y1, eyeZ), "radius" : 1.1 * mm });
    opBoolean(context, cid + "holes", { "tools" : qUnion([qCreatedBy(cid + "spline", EntityType.BODY), qCreatedBy(cid + "screw", EntityType.BODY)]),
            "targets" : central, "operationType" : BooleanOperationType.SUBTRACTION });
    setProperty(context, { "entities" : central, "propertyType" : PropertyType.NAME,
            "value" : "Eye drive gear " ~ toString(G.centralTeeth) ~ "T (on the MG90's spline; M2 screw from the front)" });
}

/** A spur gear's outline (involute teeth, 20 degree pressure angle) as (x, z) points about (cx, cz), closed. */
function spurGearXZ(cx is ValueWithUnits, cz is ValueWithUnits, teeth is number, m is ValueWithUnits, phase is ValueWithUnits,
    backlash is ValueWithUnits) returns array
{
    const pa = 20 * degree;
    const r = m * teeth / 2;
    const rb = r * cos(pa);
    const ra = r + m;
    const rf = r - 1.25 * m;
    const halfPitch = PI / (2 * teeth) * radian - backlash / 2 / r * radian;
    const invP = tan(pa) - pa / radian;
    const r0 = max(rb, rf);
    var radii = [];
    for (var i = 0; i <= 5; i += 1)
        radii = append(radii, r0 + (ra - r0) * i / 5);
    var pts = [];
    for (var k = 0; k < teeth; k += 1)
    {
        const c = phase + k * 360 * degree / teeth;
        const a0 = c - bevelHalfAngle(r0, rb, halfPitch, invP);
        pts = append(pts, vector(cx + rf * cos(a0), cz + rf * sin(a0)));
        for (var rho in radii)
        {
            const a = c - bevelHalfAngle(rho, rb, halfPitch, invP);
            pts = append(pts, vector(cx + rho * cos(a), cz + rho * sin(a)));
        }
        for (var i = size(radii) - 1; i >= 0; i -= 1)
        {
            const a = c + bevelHalfAngle(radii[i], rb, halfPitch, invP);
            pts = append(pts, vector(cx + radii[i] * cos(a), cz + radii[i] * sin(a)));
        }
        const a1 = c + bevelHalfAngle(r0, rb, halfPitch, invP);
        pts = append(pts, vector(cx + rf * cos(a1), cz + rf * sin(a1)));
    }
    return append(pts, pts[0]);
}

// Appearances for the COTS parts.
const COTS_STEEL = color(0.78, 0.79, 0.80);
const COTS_BRASS = color(0.78, 0.50, 0.22);
const COTS_ALUMINIUM = color(0.85, 0.86, 0.88);

/** A ring (bearing, washer, insert): from origin along dir, w long. */
function cotsRing(context is Context, id is Id, origin is Vector, dir is Vector, od is ValueWithUnits, idia is ValueWithUnits,
    w is ValueWithUnits, name is string, look is Color)
{
    fCylinder(context, id + "o", { "bottomCenter" : origin, "topCenter" : origin + dir * w, "radius" : od / 2 });
    fCylinder(context, id + "i", { "bottomCenter" : origin - dir * 0.1 * millimeter, "topCenter" : origin + dir * (w + 0.1 * millimeter), "radius" : idia / 2 });
    opBoolean(context, id + "cut", { "tools" : qCreatedBy(id + "i", EntityType.BODY), "targets" : qCreatedBy(id + "o", EntityType.BODY),
            "operationType" : BooleanOperationType.SUBTRACTION });
    setProperty(context, { "entities" : qCreatedBy(id + "o", EntityType.BODY), "propertyType" : PropertyType.NAME, "value" : name });
    setProperty(context, { "entities" : qCreatedBy(id + "o", EntityType.BODY), "propertyType" : PropertyType.APPEARANCE, "value" : look });
}

/** An M3 heat-set insert (4.6 x 5.7) from its mouth along dir. */
function cotsInsert(context is Context, id is Id, mouth is Vector, dir is Vector)
{
    cotsRing(context, id, mouth, dir, 4.6 * millimeter, 3 * millimeter, 5.7 * millimeter, "M3 heat-set insert", COTS_BRASS);
}

/** An M3 socket head screw: head behind underHead, shank length along dir. */
function cotsScrew(context is Context, id is Id, underHead is Vector, dir is Vector, length is ValueWithUnits)
{
    const mm = millimeter;
    fCylinder(context, id + "head", { "bottomCenter" : underHead - dir * 3 * mm, "topCenter" : underHead, "radius" : 2.75 * mm });
    fCylinder(context, id + "shank", { "bottomCenter" : underHead - dir * 0.01 * mm, "topCenter" : underHead + dir * length, "radius" : 1.5 * mm });
    const screw = qUnion([qCreatedBy(id + "head", EntityType.BODY), qCreatedBy(id + "shank", EntityType.BODY)]);
    opBoolean(context, id + "join", { "tools" : screw, "operationType" : BooleanOperationType.UNION });
    fCylinder(context, id + "socket", { "bottomCenter" : underHead - dir * 3.1 * mm, "topCenter" : underHead - dir * 1.5 * mm, "radius" : 1.25 * mm });
    opBoolean(context, id + "hex", { "tools" : qCreatedBy(id + "socket", EntityType.BODY), "targets" : screw, "operationType" : BooleanOperationType.SUBTRACTION });
    setProperty(context, { "entities" : screw, "propertyType" : PropertyType.NAME,
            "value" : "M3 x " ~ toString(roundToPrecision(length / mm, 1)) ~ " socket head screw" });
    setProperty(context, { "entities" : screw, "propertyType" : PropertyType.APPEARANCE, "value" : COTS_STEEL });
}

/** An M3 nylock nut, from start along dir. */
function cotsNut(context is Context, id is Id, start is Vector, dir is Vector)
{
    const nut = hexPrism(context, id + "hex", start, dir, 4 * millimeter, 5.5 * millimeter, 0 * millimeter);
    fCylinder(context, id + "bore", { "bottomCenter" : start - dir * 0.1 * millimeter, "topCenter" : start + dir * 4.1 * millimeter, "radius" : 1.5 * millimeter });
    opBoolean(context, id + "cut", { "tools" : qCreatedBy(id + "bore", EntityType.BODY), "targets" : nut, "operationType" : BooleanOperationType.SUBTRACTION });
    setProperty(context, { "entities" : nut, "propertyType" : PropertyType.NAME, "value" : "M3 nylock nut" });
    setProperty(context, { "entities" : nut, "propertyType" : PropertyType.APPEARANCE, "value" : COTS_STEEL });
}

/** The insert and screw of a clamp made by clampCuts (same arguments). */
function cotsClamp(context is Context, id is Id, center is Vector, angle is ValueWithUnits, z0 is ValueWithUnits, z1 is ValueWithUnits,
    screwX is ValueWithUnits, outerR is ValueWithUnits)
{
    const zm = (z0 + z1) / 2;
    const chord = sqrt(outerR * outerR - screwX * screwX);
    const u = vector(cos(angle), sin(angle), 0);
    const v = vector(-sin(angle), cos(angle), 0);
    const c3 = vector(center[0], center[1], 0 * millimeter);
    cotsInsert(context, id + "insert", clampPoint(c3, u, v, screwX, chord, zm), -v);
    cotsScrew(context, id + "screw", clampPoint(c3, u, v, screwX, -CLAMP.seat, zm), v, clampScrewLength(screwX, outerR));
}

/** Corner relief circles for a hex sketched with its corners at k * step from the sketch's x axis. */
function hexReliefCircles(sketch is Sketch, cornerRadius is ValueWithUnits, reliefDiameter is ValueWithUnits, step is ValueWithUnits)
{
    if (reliefDiameter <= 0 * millimeter)
        return;
    for (var k = 0; k < 6; k += 1)
    {
        const a = k * step;
        skCircle(sketch, "relief" ~ toString(k), { "center" : vector(cornerRadius * cos(a), cornerRadius * sin(a)), "radius" : reliefDiameter / 2 });
    }
}

/** The clamp screw: the longest common length from its seat that stops 0.5 mm inside the insert's mouth. */
function clampScrewLength(screwX is ValueWithUnits, outerR is ValueWithUnits) returns ValueWithUnits
{
    return screwSize(CLAMP.seat + sqrt(outerR * outerR - screwX * screwX) - 0.5 * millimeter);
}

/** How far that screw reaches into its insert (5.7 mm long, flush with the hub's side). */
function clampEngage(screwX is ValueWithUnits, outerR is ValueWithUnits) returns ValueWithUnits
{
    const chord = sqrt(outerR * outerR - screwX * screwX);
    return clampScrewLength(screwX, outerR) - CLAMP.seat - (chord - 5.7 * millimeter);
}

function clampPoint(c3 is Vector, u is Vector, v is Vector, x is ValueWithUnits, y is ValueWithUnits, z is ValueWithUnits) returns Vector
{
    return c3 + u * x + v * y + vector(0 * millimeter, 0 * millimeter, z);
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

/** Distance from point q to the segment a-b (2D length vectors). */
function segmentDistance(q is Vector, a is Vector, b is Vector) returns ValueWithUnits
{
    const ab = b - a;
    var t = dot(q - a, ab) / dot(ab, ab);
    t = max(0, min(1, t));
    return norm(q - (a + ab * t));
}

/**
 * A ring sector (radii rIn..rOut, angles a0..a1 around the axle) extruded along +Y from y0 by depth,
 * with the axle along Y at height axleZ.
 */
function sectorPrism(context is Context, id is Id, axleZ is ValueWithUnits, y0 is ValueWithUnits, depth is ValueWithUnits,
    rIn is ValueWithUnits, rOut is ValueWithUnits, a0 is ValueWithUnits, a1 is ValueWithUnits) returns Query
{
    var pts = [];
    for (var i = 0; i <= 6; i += 1)
    {
        const a = a0 + (a1 - a0) * i / 6;
        pts = append(pts, vector(rOut * cos(a), rOut * sin(a)));
    }
    for (var i = 6; i >= 0; i -= 1)
    {
        const a = a0 + (a1 - a0) * i / 6;
        pts = append(pts, vector(rIn * cos(a), rIn * sin(a)));
    }
    pts = append(pts, pts[0]);
    const sketchId = id + "sketch";
    const sketch = newSketchOnPlane(context, sketchId, { "sketchPlane" : plane(vector(0 * meter, y0, axleZ), vector(0, 1, 0), vector(1, 0, 0)) });
    skPolyline(sketch, "sector", { "points" : pts });
    skSolve(sketch);
    opExtrude(context, id + "extrude", { "entities" : qSketchRegion(sketchId), "direction" : vector(0, 1, 0),
            "endBound" : BoundingType.BLIND, "endDepth" : depth });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(sketchId, EntityType.BODY) });
    return qCreatedBy(id + "extrude", EntityType.BODY);
}

/**
 * Lays parts out for printing: each is turned to its print orientation, set down on Z = 0 and
 * placed left to right in rows (about 250 mm wide), 10 mm apart. items: maps with "part" (query)
 * and "rotation" (a transform about the origin).
 */
function layOutForPrinting(context is Context, id is Id, items is array)
{
    const mm = millimeter;
    const rowWidth = 250 * mm;
    const spacing = 10 * mm;
    var x = 0 * mm;
    var y = 0 * mm;
    var rowDepth = 0 * mm;
    for (var i = 0; i < size(items); i += 1)
    {
        const item = items[i];
        if (size(evaluateQuery(context, item.part)) > 0)
        {
            opTransform(context, id + ("turn" ~ toString(i)), { "bodies" : item.part, "transform" : item.rotation });
            const bb = evBox3d(context, { "topology" : item.part, "tight" : true });
            const w = bb.maxCorner[0] - bb.minCorner[0];
            const dpt = bb.maxCorner[1] - bb.minCorner[1];
            if (x > 0 * mm && x + w > rowWidth)
            {
                x = 0 * mm;
                y += rowDepth + spacing;
                rowDepth = 0 * mm;
            }
            opTransform(context, id + ("place" ~ toString(i)), { "bodies" : item.part,
                    "transform" : transform(vector(x - bb.minCorner[0], y - bb.minCorner[1], -bb.minCorner[2])) });
            x += w + spacing;
            rowDepth = max(rowDepth, dpt);
        }
    }
}

/**
 * A box for floating-hole bridge layers: centred on centre, halfU along u and halfV across it,
 * running `thickness` from centre along up (up and u are unitless and perpendicular).
 */
function bridgeLayer(context is Context, definition is map, id is Id, centre is Vector, up is Vector, u is Vector, halfU is ValueWithUnits,
    halfV is ValueWithUnits, thickness is ValueWithUnits) returns Query
{
    if (!definition.floatingHoleCuts)
        return qNothing();
    return floatingHoleLayer(context, id, centre, up, u, halfU, halfV, thickness);
}

/** The box itself (bridgeLayer only cuts it with "Model floating-hole bridge layers" ticked). */
function floatingHoleLayer(context is Context, id is Id, centre is Vector, up is Vector, u is Vector, halfU is ValueWithUnits,
    halfV is ValueWithUnits, thickness is ValueWithUnits) returns Query
{
    const sketchId = id + "sketch";
    const sketch = newSketchOnPlane(context, sketchId, { "sketchPlane" : plane(centre, up, u) });
    skRectangle(sketch, "box", { "firstCorner" : vector(-halfU, -halfV), "secondCorner" : vector(halfU, halfV) });
    skSolve(sketch);
    opExtrude(context, id + "extrude", { "entities" : qSketchRegion(sketchId), "direction" : up,
            "endBound" : BoundingType.BLIND, "endDepth" : thickness });
    opDeleteBodies(context, id + "deleteSketch", { "entities" : qCreatedBy(sketchId, EntityType.BODY) });
    return qCreatedBy(id + "extrude", EntityType.BODY);
}

/** The shortest common M3 bolt length that is at least len (for a bolt with a nut). */
function screwSizeUp(len is ValueWithUnits) returns ValueWithUnits
{
    for (var l in M3_LENGTHS)
    {
        if (l * millimeter >= len - 0.01 * millimeter)
            return l * millimeter;
    }
    return len;
}

/** The longest common M3 screw length that is no longer than len. */
function screwSize(len is ValueWithUnits) returns ValueWithUnits
{
    var best = M3_LENGTHS[0];
    for (var l in M3_LENGTHS)
    {
        if (l * millimeter <= len + 0.01 * millimeter)
            best = l;
    }
    return best * millimeter;
}

/** Delaunay triangulation (Bowyer-Watson) of 2D points given as unitless [x, y]: index triples. */
function delaunay2d(p is array) returns array
{
    const n = size(p);
    var minX = inf;
    var minY = inf;
    var maxX = -inf;
    var maxY = -inf;
    for (var q in p)
    {
        minX = min(minX, q[0]);
        minY = min(minY, q[1]);
        maxX = max(maxX, q[0]);
        maxY = max(maxY, q[1]);
    }
    const d = max(maxX - minX, maxY - minY) * 20 + 1;
    const cx = (minX + maxX) / 2;
    const cy = (minY + maxY) / 2;
    var pts = concatenateArrays([p, [[cx - d, cy - d], [cx + d, cy - d], [cx, cy + d]]]);
    var tris = [[n, n + 1, n + 2]];
    for (var i = 0; i < n; i += 1)
    {
        var bad = [];
        var keep = [];
        for (var t in tris)
        {
            if (inCircumcircle(pts, t, pts[i]))
                bad = append(bad, t);
            else
                keep = append(keep, t);
        }
        var edges = [];
        for (var t in bad)
            edges = concatenateArrays([edges, [[t[0], t[1]], [t[1], t[2]], [t[2], t[0]]]]);
        tris = keep;
        for (var a = 0; a < size(edges); a += 1)
        {
            var shared = false;
            for (var b = 0; b < size(edges); b += 1)
            {
                if (a != b && ((edges[a][0] == edges[b][0] && edges[a][1] == edges[b][1]) || (edges[a][0] == edges[b][1] && edges[a][1] == edges[b][0])))
                    shared = true;
            }
            if (!shared)
                tris = append(tris, [edges[a][0], edges[a][1], i]);
        }
    }
    var out = [];
    for (var t in tris)
    {
        if (t[0] < n && t[1] < n && t[2] < n)
            out = append(out, t);
    }
    return out;
}

/** Whether point q is strictly inside the circumcircle of triangle t (indices into pts; unitless [x, y]). */
function inCircumcircle(pts is array, t is array, q is array) returns boolean
{
    const a = pts[t[0]];
    const b = pts[t[1]];
    const c = pts[t[2]];
    const d = 2 * (a[0] * (b[1] - c[1]) + b[0] * (c[1] - a[1]) + c[0] * (a[1] - b[1]));
    if (abs(d) < 1e-12)
        return false;
    const a2 = a[0] * a[0] + a[1] * a[1];
    const b2 = b[0] * b[0] + b[1] * b[1];
    const c2 = c[0] * c[0] + c[1] * c[1];
    const ux = (a2 * (b[1] - c[1]) + b2 * (c[1] - a[1]) + c2 * (a[1] - b[1])) / d;
    const uy = (a2 * (c[0] - b[0]) + b2 * (a[0] - c[0]) + c2 * (b[0] - a[0])) / d;
    const r2 = (a[0] - ux) * (a[0] - ux) + (a[1] - uy) * (a[1] - uy);
    return (q[0] - ux) * (q[0] - ux) + (q[1] - uy) * (q[1] - uy) < r2 - 1e-9;
}
