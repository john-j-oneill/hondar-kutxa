# notes

- Sizes come from /tmp scratch gen.py (not kept). design.json is its output; a change of size means editing design.json's generator again. Worth keeping the script if this layout is picked.
- 3:1 cartridge chosen: 3.62 gives 1.25 m/s (fails D2); 5.23 needs the bevel at 1:1, leaving k = 2.
- Wheel 60 rather than 65: 65 leaves 1.2 mm to the edge at axis 36 and raises everything.
- Steering 30:30 rejected: a 30T pod pulley (18.6) will not pass the 6003 bore (17), and a separate pulley needs screws in a thin neck. 26:26 puts the servo at 100 with no tension travel. Hence 30:26.
- Crown, 20T pulley and spacer are one print: removes parts and a joint, at the cost of the D10 question.
- Weak spots not fully trusted: (a) solids are simplified, tongues and pocket shapes are not drawn; (b) the axle bore in plate B's boss, root of boss hidden inside the pulley bore (boss 14.5, bore 16: 0.75 radial gap); (c) motor hangs 100 mm below the deck on four screws, deck on three posts; the deck is the weakest stiffness link for the top belt; (d) deck posts and mid plate near the servo are thin; (e) idler rollers rub on screws, no bearing.
- The pinion screw head clears the crown by about 0.6 mm in height.
- Check's "0.00 mm between 608 deck and centre pulley collar" is the intended seat contact.
- Check_design looks fine to me. One limit: pointing error and play ignore drive backlash in bevel and pod belt, which steering sees through k (about 1/3 of wheel backlash is not steering error, but steering turns the wheel: code cancels).
- Belt 'tension way' for steering is the slotted servo nylocks, travel 2 mm.
