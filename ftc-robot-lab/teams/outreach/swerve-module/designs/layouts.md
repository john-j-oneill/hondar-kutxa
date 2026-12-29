# Swerve module: four layouts

All sums here are rough and most inputs are assumed. The designer proves fit. Figures come from `gaps.md`, `duty.md`, `duty_check.md` and `allowed_parts.csv`.

## The big choices

| Choice | Options the requirements allow |
|---|---|
| Motor place | Upright beside the wheel, shaft up; upright, shaft down; tilted; flat; on the steering axis above the wheel; riding in the steering pod; inside the wheel |
| How drive crosses the steering axis | Metal shaft down the axis; ring gear turning about the axis; worm; twisted belt or flexible shaft; differential |
| How drive reaches the wheel inside the pod | Side shaft to a crown gear on the wheel's face; bevel pair above the wheel and a belt down the pod side; bevel and spur gears; bevel at the axle; worm |
| Steering drive | Printed gears; GT2 belt; servo directly on the axis |
| Angle sensor | On the axis; on a part geared 1:1 to the pod; on the servo shaft (1:1 or servo turning faster than the wheel is not allowed) |
| Stack and assembly | Flat decks bolted top down; split side plates; one-piece housing with drop-in parts |

The last row is left to the designer. It does not make a different layout.

## Shared ground (assumed unless sourced)

- **Wheel:** 60 to 65 mm diameter, 25 wide. `duty.md` allows 66.9 at most with 3 mm margin.
- **Plan:** steering axis about 37 mm from both outer edges. A 65 mm wheel sweeps to 34.8 mm from the axis, so to about 72 mm from the corner.
- **Room beside the wheel:** the motor (38 across flats, sourced) goes at the inner diagonal corner, centred near (79, 79), about 59 mm from the axis. The servo (about 20 x 40 x 43 body, 54 across ears, sourced) goes in the strip from x = 74 to 96, along one outer edge. These fit on paper with no room for a thick frame wall.
- **Pod radius:** at motor height the turning pod must stay within about 37 mm of the axis.
- **Height, the main limit:** a motor standing shaft up needs 10 floor + 15 plug + 100 motor with one cartridge + 6 boss = **131 mm to its output**. A top drive deck therefore sits at about 132 to 145. Two cartridges push the module to about 155 to 165. Zero cartridges saves 10 mm but needs much more reduction elsewhere (gap 10).
- **Gearing:** about 8 to 11 overall for a 65 mm wheel. One 5.23 cartridge times about 2 after the crossing gives 10.5. Limit motor current in code (29 A at grip against a 20 A fuse).
- **Steering torque from drive:** the reduction after the crossing, k, should be about 1.6 or more (`duty_check.md`, cruise at 77 rpm). No layout stops a hard push from turning the steering unless k and servo speed are confirmed by test.

## The four

| | `top-belt-crown` | `two-belt-bevel` | `ring-drive-axis-sensor` | `motor-on-axis` |
|---|---|---|---|---|
| Motor | Beside wheel, shaft up | Beside wheel, shaft up | Beside wheel, shaft up | On the axis, shaft down |
| Crossing | Central shaft | Central shaft | Ring gear | Central shaft, straight from motor |
| Inside pod | Side shaft and crown wheel | Bevel and belt | Side shaft and crown wheel | Side shaft and crown wheel |
| Steering | Gears | Belt | Belt | Gears |
| Sensor | Geared 1:1 | Geared 1:1 | On the axis | Geared 1:1 |
| Height, rough | 145 to 150 | 145 to 150 | 145 to 160 | 210 to 225 |

### `top-belt-crown`

**Layout.** The motor stands beside the wheel and a belt across the top deck turns a metal hex shaft down the steering axis. In the pod's roof a spur pair moves the drive to a short side shaft, whose pinion turns a crown gear printed into the wheel's face. The servo turns a gear on the pod's neck, and the AS5600 reads a second gear meshed 1:1 with it.

- **Choices:** 200 mm belt, 40:40 teeth, 60 mm centres (matches the 59 mm diagonal), with a tensioner. Pod neck in a 6003. Side shaft about 20 mm off axis, crown about 2 to 3:1. The wheel turns on 608s on a dead axle. Steering 1:1 to 1.3:1.
- **Why it could win:** compact, few drive parts, and no bevel gears to shim. The wheel is the last gear, so the axle carries no drive torque.
- **What would sink it:** a printed crown gear that wears, skips or picks up grit 7 mm off the floor. Play in the steering and sensor meshes.
- **Prove first:** print the crown and pinion, set them 0.3 mm wrong each way, and run them under 1 Nm at the wheel.

### `two-belt-bevel`

**Layout.** The same motor, top belt and central shaft, but in the pod a bevel pair above the wheel turns a cross shaft, and a second belt runs down the pod's side plate to the wheel. A third belt drives the steering from the servo. The AS5600 reads a small gear meshed 1:1 with the pod.

- **Choices:** pod belt 160 mm at about 45 to 55 mm centres (30:40 or 20:40 teeth), with the cross shaft about 78 to 88 up. Steering belt 160 mm, 30:30 at 50 mm or 40:20 at about 50 mm, so the same mounts allow 1:1 or 1:2.
- **Why it could win:** belts add almost no play, run quietly and forgive printer error. The wheel is a plain wheel with no exposed teeth.
- **What would sink it:** height and width in the pod (cross shaft, bevel, belt and tensioner inside a 37 mm radius). Three belts to tension make assembly harder.
- **Prove first:** a section through the pod showing bevel, both pulleys and a tensioner, under 120 mm to the top of the neck.

### `ring-drive-axis-sensor`

**Layout.** The top belt turns a metal jackshaft beside the axis, whose lower gear turns a short ring gear sitting around the pod's neck, just above the wheel. The ring drives a pod pinion, side shaft and crown wheel. The hollow neck rises through the middle, so the sensor reads the pod's own angle on the axis and a belt from the servo turns it.

- **Choices:** ring pitch radius about 18 to 24, kept short so it is a gear and not a printed drive shaft (D10). Pod neck in a 6003, ring riding on the neck or on a second bearing. Steering belt 1:1 to 1:2.
- **Why it could win:** the most accurate. No sensor gears, the magnet is on the steering axis and nothing loads it, and the sensor sees the real pod angle.
- **What would sink it:** the bearing stack. Ring, neck bearing and pod pinion may not fit within the 37 mm radius, and it has the most parts. The belt stretch and servo play remain.
- **Prove first:** the bearing stack section, with each bearing held both ways and an assembly order.

### `motor-on-axis`

**Layout.** The motor stands upside down directly over the steering axis, and its hex socket takes the drive shaft with no belt or gears above the pod. Inside the pod a spur pair, side shaft and crown wheel reach the wheel. The servo sits beside the wheel and gears to the pod neck, with the sensor geared 1:1.

- **Choices:** motor face about 100 to 110 up, one cartridge, k about 2 to 3. The motor mounts on posts from the module deck, past the steering gear.
- **Why it could win:** the fewest drive parts, no belt to tension, the smallest plan outline and the easiest build for a rookie.
- **What would sink it:** height of about 210 to 225 mm breaks S8 (a Should, "about 150") by 60 mm or more, against "compact". It raises the weight and may block the face or payloads. Taking it needs the coach's written reason.
- **Prove first:** ask the coach whether this height is acceptable, before any CAD. Then check the motor posts under a knock.

## Dropped or not picked

- Motor riding in the pod: its cable would wind up (D1), and a slip ring is not an allowed part (B1, A6).
- Motor inside the wheel: does not fit a 65 mm wheel, and cables would wind.
- Motor flat: no fit in 100 mm with plug room (gap 4).
- Motor tilted: fits on its own (gap 4) but needs an extra right angle outside the pod. No clear gain.
- Motor upright, shaft down, beside the wheel: a deck above the wheel puts the plug at about 195, and a deck low enough for 150 would cut the wheel sweep.
- Twin wheels with the axis between: the contact patches are off the axis and scrub (D1).
- Differential: needs two driving actuators, but D2 and D3 give one motor and one hobby servo.
- Twisted belt or flexible shaft to the axle: cannot follow a pod that turns forever; a quarter-turn belt is too long for the pod.
- Worm drive: at an assumed 40 % efficiency, push falls to about 18 N against a 29 N grip.
- Bevel directly at the axle from a central shaft: the wheel is in the way of the axis.
- Sensor on a part turning faster than the wheel: gives more than one angle per reading (D4).
- Sensor on the servo shaft: allowed at 1:1 or 1:2, but steering play is then invisible. A designer's fallback, not a layout.
- Servo directly on the axis: needs the ring drive, ties steering to 1:1 and puts knocks into the spline. A variant of `ring-drive-axis-sensor`.
- Printed shaft or long printed drive tube: D10.
