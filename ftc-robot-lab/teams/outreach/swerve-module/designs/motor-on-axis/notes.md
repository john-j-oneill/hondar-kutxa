# Notes (motor-on-axis)

## After the first look
1. +y struts: now 6.25 x 12 each, y 22 to 34, one print with the pod. The review's 8 thick fits only as 12 along y by 6.25 along x. Axle bearings moved to 4 from both sockets; 185 MPa by sums.py (my lever is bearing centre to mid socket).
2. +y 608: crown bore 22.
3. Pinion: floor under it, 0.25 below.
4. Sideways: leg joints removed (pod in two halves split along the wheel's plane); neck printed along its layers; bore 7.8 to 6.8. Also found a flaw the review did not: the neck root stood on a 1.5 lid over the bearing pocket. Now 3 with a 22 boss (+1.5 height).
5. Clamp bolt and nylock replaced by a countersunk wedge screw (+1.5 height for its insert). A hub below the teeth would have cost 6. Printed spline socket replaced by the servo's horn. Teeth 6 to 7.5.
6. Pinion face 5 to 5.5, crown 30T to 28T.

## Choices and rejections
- Halves instead of body, cap and two legs: 18 printed to 16, no leg joints, one way in for everything inside.
- A gear without any screw on a fitted flat: no added height, but the fit's play (about 1.5 deg at the 0.2 floor the check uses) takes reading error over 2.
- Cartridge 4:1: 1:1 spurs as one print twice. 0 cartridges would save 10 but needs about 9:1 in the pod.
- A 50 wheel would save 10 of height; not tried.

## Worries
- The wedge screw is unusual. The cone pushes the neck down as it tightens, so the pod has to be held up by hand meanwhile. Its flat and notch are not drawn (the neck is a plain tube in the model).
- Fork halves print split face up, with supports under the neck and the set-back outer faces; none in a seat. Split face down would avoid them but roof the seats.
- The model is boxes: seats are square pockets, gear teeth are full-tip cylinders, wheel seats not drawn. build.py checks overlaps along straight paths and a straight driver, not fingers, wires or a tilted part. The set screw key hole is in the model but its key is not swept.
- Frame screws are counted but not modelled (they sit outside the square).
- Thin: 0.5 axle flanges, 0.9 behind the lower side 608, the ceiling over the side 608.
- Filament grams are guesses. The horn's size (20 x 2.5) is assumed.
- Habit: 608 dead-axle wheel, M3 everywhere.
