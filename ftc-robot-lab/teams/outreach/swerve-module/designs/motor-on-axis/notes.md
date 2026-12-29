# Notes (motor-on-axis)

## Choices and rejections
- Two ways for the hardest job (drive crossing a steered pod with a low stack): (a) side shaft with spur pair and crown (chosen, as the layout says); (b) a bevel/spur chain inside the legs. (b) changes the layout.
- Cartridge 4:1 (76/21) rather than 5:1: leaves k = 2.5 in the pod with a 1:1 spur pair, so both spurs are one print. 0 cartridges would save 10 mm but needs about 9:1 in the pod.
- Steering gear on the pod cap (big, stiff) rejected: wheel must turn faster than the servo, so the servo gear has to be larger than the pod gear, and a big pod gear puts the servo outside the square. Small gear on the neck top, servo above the deck, shaft down.
- Separate neck screwed to the cap rejected: no room for inserts in a 17 neck around the shaft, and the 608 sits right below. So neck and cap are one print and the gear is a clamp.
- Side 608 at 24 so it can share a level with the axis 608 and clear the wheel.
- Motor screws: SHCS counterbored to avoid a 16th line item.

## Worries
- The pod cap is printed neck up: the neck's layers are across the bending direction. A metal tube is not on the list.
- The model is boxes and tubes: seats, the D flat, key channel to the clamp bolt, set screw hole, gear teeth, spline socket and wire routes are not drawn. The check only finds overlaps, not unsupported pieces.
- A few modelled walls are thin (body back strap 0.9, pinion collar 1.5). CAD needs to work on the lower 608 seat.
- The clamp bolt needs a key channel through the neck gear's teeth on one side.
- Servo lead exit assumed from the case end away from the shaft, near the case top as mounted.
- Filament grams are guesses.
- Habit: 608 dead axle wheel and M3 everywhere.
