# Requirement checks

`test_requirements.py` checks the design against [REQUIREMENTS.md](../REQUIREMENTS.md) without Onshape:
it reads the constants out of `featurescript/SwervoModule.fs` (`fsconsts.py`) and redoes the
feature's arithmetic for whatever a requirement pins down. A few numbers only exist in the built
model; they're in `MODEL_FACTS` at the top of the test file, copied from Onshape's Variables
panel, so update them when the model changes.

```bash
cd swervo-module && python3 -m pytest tests -q
```

Every requirement has a row here: an automated test, or a manual check (a print, a measurement,
a look at the model, a drive). `test_traceability_every_requirement_has_a_check` fails if a
requirement is added without one, or if a row names a test that doesn't exist.

| ID | Check |
|---|---|
| S1 | `test_S1_robot_fits_the_sizing_cube_with_margin` |
| S2 | `test_S2_wheels_stay_inside_the_frame_as_they_steer`, `test_S2_the_maurice_and_face_stay_inside_the_robot` |
| S3 | manual: one Swervo module feature ticked FL, FR, BL, BR (it's one part copied) |
| S4 | `test_S4_module_fits_its_square_and_the_servo_bracket_stays_in_it` |
| S6 | `test_S6_floor_clearance` (the feature also stops if the motor's end gets closer than floorClearance) |
| S7 | manual: with baskets, the middle is empty; the Maurice fills it on purpose (outreach only) |
| S8 | manual: drive pulley tops in the README layout table (about 145 mm) |
| D1 | manual: steer the module through 360° by hand, nothing winds up or binds |
| D2 | `test_D2_drive_ratio_about_10_5` |
| D3 | manual: BOM lists the MG995 continuous servo |
| D4 | manual: Swervo Module Test: the AS5600 (over I2C) reads a smooth, full 360° per turn, magnet detected |
| D5 | `test_D5_steering_is_a_belt` |
| D7 | `test_D7_wheel_and_tread` |
| D10 | `test_D10_metal_5mm_hex` |
| D11 | `test_D11_servo_pulley_held_both_sides_of_the_belt` (Swervo meets it with a 608 over the servo pulley; and manual: the AS5600's field magnitude stays steady round a turn) |
| D12 | manual: Swervo Servo Characterize (open-loop speed at each power; currently about 600°/s) |
| D13 | manual: Swervo Module Test hold mode and Swervo Servo Characterize's hold steps (settles within the deadband) |
| B1 | manual: BOM review (line items, prices in the README) |
| B2 | `test_B2_only_608_and_6003_bearings` |
| B3 | `test_B3_m3_fasteners_only` |
| B4 | `test_B4_belts_are_the_two_allowed_lengths` |
| B5 | `test_B5_screw_lengths_from_common_kits` |
| B6 | `test_B6_one_insert_size` |
| B7 | manual: BOM review |
| B8 | manual: BOM review |
| B9 | manual: BOM review (motor kit, hex shaft, MG995 continuous servo, AS5600 3.3 V board, diametric magnet) |
| P1 | manual: BOM review (bought parts are bearings, fasteners, belts, shafts, electronics) |
| P2 | `test_P2_parts_fit_their_beds` (the Maurice is checked against an H2D instead: a documented exception) |
| P3 | manual: print settings in the README |
| P4 | `test_P4_no_overhang_shallower_than_30_degrees` |
| P5 | manual: slice each part in the print layout with supports off; nothing floats |
| P6 | manual: slice review |
| P7 | manual: "Model floating-hole bridge layers" option; floating-hole coupon |
| P8 | manual: print pauses listed in the Variables panel and README |
| P9 | manual: every part in the print layout has an orientation note |
| P10 | `test_P10_every_printer_fit_has_a_coupon` |
| P11 | manual: README print notes |
| P12 | manual: structure prints in one material; TPU treads and eye colours are options |
| J1 | manual: BOM review (inserts where blind, nylocks where through) |
| J2 | manual: model review |
| J3 | `test_J3_maurice_is_hollowed_before_its_inside_parts_go_on` (and manual: dovetails carry the baskets and the Maurice; screws only snug them) |
| J4 | manual: section view through each bearing (axle caps, upper 6003 collar) |
| J6 | `test_J6_drive_pulley_clamps_reach_well_into_their_inserts`, `test_J6_axle_bolt_reaches_well_into_the_cap_insert_and_stops_inside_it`, `test_J6_maurice_dovetail_screws_have_key_room` |
| J7 | `test_J7_blind_insert_holes_have_room` |
| J8 | manual: model review |
| A1 | manual: build one module following the README's assembly steps |
| A2 | manual: swap a module on the robot |
| A3 | `test_A3_battery_swaps_with_the_lid_on` (and manual: open the door, swap the battery, latch it) |
| A4 | `test_A4_usb_reachable_in_the_maurice` (its lid unscrews) and a look with the baskets |
| A5 | manual: lift a sled out |
| A6 | manual: wire the robot with stock REV cables |
| A7 | manual: Variables panel lists screw, belt and shaft lengths and print pauses |
| A8 | manual: still to do (motor end cap) |
| F1 | manual: baskets or the Maurice hang on the modules' dovetails |
| F2 | `test_F2_hubs_and_batteries_fit` |
| F3 | `test_F3_hub_holes_land_on_the_rail_pitch` |
| F4 | manual: hole rows and tie slots in the baskets' inner walls |
| F5 | manual: README outreach and competition layouts |
| F6 | manual: placement checkboxes on every feature |
| E3 | manual: WIRING.md cable list (gauges) |
| E5 | manual: INTERFACE_BOARD.md |
| E6 | manual: INTERFACE_BOARD.md |
| E7 | manual: WIRING.md says plainly what's illegal |
| X1 | manual: eyes turn through their range (geared: a full turn) |
| X2 | manual: brows move angry / neutral / surprised |
| X3 | manual: webcam view through its window (the basket face; the Maurice has no camera) |
| X4 | `test_X4_face_inside_the_perimeter` |
| X5 | manual: eye parts print in three colours |
| R1 | `test_R1_motor_and_servo_counts` (plus an inspection checklist for the competition build) |
| R2 | manual: README and WIRING.md mark the outreach-only parts |
| R3 | manual: README/WIRING.md notes |
| C1 | `test_C1_every_constant_the_code_reads_exists`, `test_C1_no_featurescript_reserved_words_as_names`, `test_C1_lambdas_dont_assign_outer_variables` |
| C2 | manual: the dialogs hold only fits, ratio, placement and options |
| C3 | manual: the feature's regenErrors (each clearance check stops with a message) |
| C4 | manual: "Lay out for printing" and the test coupons feature |
| C5 | manual: "Include COTS parts" |
| C6 | manual: model review |
| C7 | this folder's siblings: README, BOM, WIRING, INTERFACE_BOARD |
| C8 | manual: review |

## Design checks (retired requirements)

These were requirements until they were recognised as Swervo's own layout choices (see REQUIREMENTS.md, Retired). The tests still check Swervo against them.

| ID | Check |
|---|---|
| S5 | `test_S5_motor_and_servo_on_the_inward_sides` |
| D6 | `test_D6_steering_ratio_is_one_to_a_whole_number` |
| D8 | `test_D8_split_wheel_lets_the_hex_through` |
| D9 | `test_B4_belts_are_the_two_allowed_lengths` |
| J5 | `test_J6_axle_bolt_reaches_well_into_the_cap_insert_and_stops_inside_it` (plus a look at the dog tabs) |
| E1 | manual: WIRING.md |
| E2 | manual: WIRING.md |
| E4 | manual: WIRING.md |
