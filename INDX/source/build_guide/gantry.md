# How to use this guide

This guide converts a Rat Rig V-Core 4.1 500 IDEX into a single-carriage CoreXY with 12 mm belts, carrying a Bondtech INDX Smart Head with five tools. Part 1 builds the machine. Part 2 sets up INDX on it: wiring, Kalico, calibration, loading filament and printing.

> **Status** The design has been checked in CAD only. Nobody has built it yet, and the Kalico config has been checked offline but never run on the printer. Read the open items in the design README before you start, and go slowly the first time the machine moves. Keep a hand on the power switch for every first move.

Every picture in this guide is rendered in SolidCraft from the conversion's assembly, `assembly/Rat Rig Vcore 4.1 INDX Core XY.solidcraft`. **Orange marks the parts you fit in that step.** Printed parts fitted in earlier steps are light grey, bought parts keep their own colours, and parts for later steps are hidden. The close-ups also hide the panels, and the top hat, lid and spool deck stay hidden until step 11 so you can see into the machine. In Part 2, orange marks the part the text is about, and the plan views add coloured lines and dots that their captions explain.

[FIG: overview | The finished conversion. The gantry, docks and stations sit inside the stock frame; the dryers stand on a plywood deck above the top hat.]

## What changes on the printer

| Area | Before (IDEX) | After (this conversion) |
|---|---|---|
| Motion | Hybrid CoreXY, two carriages, four 9 mm belts | Single-carriage CoreXY, two 12 mm belts, two motors at the rear corners |
| Toolhead | Two hotends on EBB42 toolboards | One INDX Smart Head; five passive tools docked at the front |
| Probe | Two Beacons | The INDX head's load cell (nozzle contact) |
| Bed | Stock height | 20 mm higher, on 32 mm spacers |
| Filament | Side spool holders | Five PTFE tubes from dryers on a deck above the top hat |
| Firmware | Mainline Klipper, custom IDEX kinematics | Kalico with INDX support built in |

## Coordinates used in this guide

- **X positions on the frame** are measured from the inner face of the left front upright. That face is 370 mm left of the frame centre.
- **Klipper coordinates:** X 0 to 510 spans the PEI sheet. Y 0 is the clearance line, 40 mm behind the docked nozzles; printable Y runs from 0 to 484.5 at the PEI's rear edge. The tools park at Y −40.
- **Belt planes:** belt A runs on the lower plane and belt B on the upper plane.

## Tools you need

- Hex keys: 2.5, 3, 4 and 5 mm
- A soldering iron with an M3 heat-set insert tip
- Calipers and a long straightedge
- A rail retainer or a spare MGN12 rail end
- High-temperature RTV silicone (rated 260 °C or more)
- Double-sided tape, a 2.5 mm drill, and 3 mm and 6 mm drills for the lid
- An M10 × 1 tap (optional; the PC4-M10 couplers can cut their own thread)

[PAGEBREAK]

# Part 1: Building the gantry

## Step 1. Print and prepare the parts

All 38 printed parts are PPS-CF, in the Tinman project `print/VC41_CoreXY12_INDX_PPSCF_QidiPlus4_06.3mf`, printed on the Qidi Plus 4. Times and weights come from Tinman's slice.

| Plate | Parts | Time | PPS-CF |
|---|---|---|---|
| 1 | Carriage, 4 clamp caps, joints, front idlers | 14.7 h | 287 g |
| 2 | Rear corner bases and tops | 11.1 h | 219 g |
| 3 | Five cradles, dock and station rail brackets | 15.8 h | 311 g |
| 4 | Five buckets | 13.6 h | 236 g |
| 5 | Five PTFE coupler blocks and the two chain brackets | 9.2 h | 192 g |
| 6 | Four spool deck feet | 6.6 h | 150 g |
| Total | 38 parts | 71.0 h | 1,395 g |

[PARTS: carriage=Carriage; carriage_clamp_cap_2=Belt clamp cap (4 types); joint_L=XY joint (L and R); front_idler_L=Front idler, left; front_idler_R=Front idler, right; rear_corner_L_base=Rear corner base, left; rear_corner_L_top=Rear corner top, left; rear_corner_R_base=Rear corner base, right; rear_corner_R_top=Rear corner top, right; dock_bracket_L=Dock rail bracket (L and R); station_bracket_L=Station rail bracket (L and R); station_cradle_T0=Purge cradle (T0–T4); purge_bucket_T0=Purge bucket (T0–T4); ptfe_coupler_block_T1=Coupler block T1–T3; ptfe_coupler_block_T0=Coupler block T0 (T4 similar); chain_head_bracket=Chain head bracket; chain_mount=Chain mount; deck_foot_FL=Deck foot (4 the same)]

1. Print the six plates. Don't auto-arrange them: the tree supports need the gaps.
2. Remove the supports. On the left rear-corner top, clean up the feet before they sit on the 3030s.
3. Fit the M3 heat-set inserts:
   - four in the carriage's front face, on the INDX 20 × 20 grid;
   - two in the carriage's top plate at its rear-right corner, for the chain head bracket;
   - two in the back of each front idler block, for the tension screws;
   - two in the face of each chain bracket, for the igus end brackets.
4. Glue a Qidi wiper pad into each cradle's shelf with high-temperature RTV. Push it against the crossbar lip and the right wall, with its back edge in line with the back of the shelf. Let the RTV cure fully.

> **Check** Every insert sits flush and square. The cradles are engraved T0 to T4 and the buckets match them: keep each pair together.

## Step 2. Strip the IDEX parts

Power off and unplug the printer.

1. Remove both IDEX toolheads with their Beacons, EBB42s and umbilicals, the stock umbilical frame at the back middle, and the IDEX PTFE guides.
2. Release and remove all four belts.
3. Remove the hybrid motor stacks and the front tensioners. Keep the **left lower** motor, which becomes motor A, and the **right upper** motor, which becomes motor B, with their cables.
4. Remove the stock XY joiners from the beam ends. Keep the four M5 × 12 screws and square T-nuts in the beam.
5. Slide the second MGN12C block off the X rail. Use a rail retainer or a spare rail end so its balls don't fall out.
6. Remove the front Y bumpers and the Y endstop.

[FIG: s2_stripped | The frame after stripping: Y rails, the steel X beam with its rail and one MGN12C block, the Z system and the bed stay.]

> **Keep as spares** Both IDEX toolheads with their Beacons and EBB42s, the stock XY joiners, motor stacks and tensioners, the four 9 mm belts, the second MGN12C block, the front Y bumpers and endstop, and two motors.

## Step 3. Raise the bed 20 mm

**You need:** three 32 mm bed spacers (10 mm OD aluminium, M5 clearance), and three longer M5 screws if the balls run short of thread.

1. At each of the three kinematic balls, replace the two 6 mm spacers with one 32 mm spacer.
2. Check that each threaded ball still has at least 6 mm of thread engaged. Use a longer M5 if it doesn't.
3. Leave levelling and Z for commissioning.

[FIG: s3_bed | The three 32 mm spacers (orange), one under each kinematic ball.]

## Step 4. Rear corners and motors

Each rear corner is a base under the side and rear 3030s, and a top on them. Between them sit the motor pulley, one R1 idler and a stacked pair of corner idlers.

**You need:** both rear corner bases and tops; motors A and B; two 20T 12 mm pulleys; two 625ZZ bearings; six smooth idlers; four M5 × 55 axles with nyloc nuts and washers; M6 × 18 (4), M6 × 14 (4), M6 × 10 (3) and M6 × 12 (3) with drop-in T-nuts; M3 × 12 (4) and M3 × 10 (4).

[FIG: s4_left | Left rear corner: the base under the 3030s, motor A below it, the idlers and the top (orange).]

1. **Left base.** Press a 625ZZ bearing into the bridge from below. Bolt the base up under the side and rear 3030s with 4 × M6 × 18 into drop-in T-nuts.
2. **Motor A.**
   - Set a 20T pulley in the gap under the bridge, hub down.
   - Push motor A up from below, its shaft through the base, the pulley and into the bearing.
   - Fix it with 4 × M3 × 12 from above.
   - Line the pulley's teeth up with belt plane A and tighten its grub screws.
3. **Right base.** Bolt it up under the 3030s with 4 × M6 × 14. Press the second 625ZZ into its bridge from above.
4. **Corner idlers.** Each corner has two axles: one through the R1 idler, and one through a stacked pair of corner idlers. Stand the idlers in place, with a washer between stacked idlers.
   - Left corner: the R1 idler and the lower corner idler are on plane A; the upper corner idler is on plane B.
   - Right corner: the R1 idler and the upper corner idler are on plane B; the lower corner idler is on plane A.
5. **Tops.**
   - Fit both tops over the idlers onto the 3030s: left with 3 × M6 × 10, right with 3 × M6 × 12.
   - Push the M5 × 55 axles down through each top, the idlers and the base. The nyloc nuts sit in the traps under the bases.
   - The tops' front faces are the rear Y hard stops.
6. **Motor B.**
   - Set the second pulley in the gap above the right bridge, hub up.
   - Lower motor B onto the right top, its shaft down through the top, the pulley and into the bearing.
   - Fix it with 4 × M3 × 10 from below.
   - Line the pulley up with belt plane B and tighten its grub screws.

[FIG: s4_right | Right rear corner: motor B stands on the top, its shaft down through the pulley into the bearing in the base.]

> **Check** Both pulleys spin freely with the motors unplugged. Each idler turns without rubbing its neighbour, and the axle nuts are snug but not crushing the stacks.

## Step 5. Front idler blocks

**You need:** both front idler blocks (inserts fitted in step 1); two smooth idlers on M5 × 40 axles with nyloc nuts and washers; M6 × 12 (2) and M6 × 16 (2) with drop-in T-nuts; four M3 × 20 tension screws.

1. Sit each block on top of its side 3030 at the front: the left one with 2 × M6 × 12, the right one with 2 × M6 × 16.
2. Fit the smooth idler on an M5 × 40 axle through the slot. It is on plane A on the left and on plane B on the right.
3. Screw 2 × M3 × 20 tension screws into the inserts from the rear, until they just touch the axle.

Each block's rear face is the front Y hard stop for its joint.

[FIG: s5_front | The two front idler blocks on the side 3030s, with their idlers on plane A (left) and plane B (right).]

## Step 6. XY joints

**You need:** both joints; two toothed 20T idlers and two smooth idlers on four M5 × 60 axles; eight M3 × 6 screws; the four stock M5 × 12 beam screws.

1. Bolt each joint onto its Y-rail block with 4 × M3 × 6. Don't use longer screws: the block's threads are only 3.5 mm deep.
2. Clamp the beam ends with the stock M5 × 12 screws into the beam's T-nuts, from below.
3. Fit the joint idlers on M5 × 60 axles:
   - left joint: toothed idler on plane A (front), smooth idler on plane B (rear);
   - right joint: toothed idler on plane B (front), smooth idler on plane A (rear).
4. Slide the gantry along Y by hand.

[FIG: s6_joints | The XY joints (orange) join the Y-rail blocks to the ends of the stock steel X beam.]

> **Check** The gantry runs freely along Y, and each joint touches only the hard-stop faces at the ends of its travel: the front idler blocks at the front, the rear corner tops at the back.

## Step 7. Carriage and INDX head

**You need:** the carriage; four M3 × 8 countersunk screws; Bondtech's MGN-12 X-carriage with four M3 × 10; the INDX Smart Head with its radial ducts and fans.

1. Bolt the carriage onto the X-rail block with 4 × M3 × 8 countersunk. No longer: the block has 3.5 mm of thread.
2. Bolt Bondtech's MGN-12 X-carriage to the carriage's front grid with 4 × M3 × 10 into the inserts.
3. Mount the INDX head, the radial ducts and the fans on the X-carriage. Part 2, section 3, covers it. The ducts must sit exactly as in Bondtech's model: the head's clearances to the docks depend on them.

[FIG: s7_carriage | The carriage on the X-rail block, with the INDX head and T0 on its front. The four belt clamps are on the carriage's sides.]

## Step 8. Belts

**You need:** 6 m of 12 mm GT2 belt, cut into two 2797 mm lengths; the four clamp caps with 8 × M3 × 16 and nuts.

Belt A runs on the lower plane and belt B on the upper plane. Their teeth face the front on both X runs. Toothed idlers and pulleys run on the teeth; smooth idlers run on the back of the belt.

| Belt A (lower) | Belt B (upper) |
|---|---|
| Carriage left clamp, front | Carriage left clamp, rear |
| Left joint, toothed idler | Left joint, smooth idler |
| Left front idler | Left rear corner, upper idler |
| Left rear R1 idler | Across the back to the right rear corner, upper idler |
| Motor A pulley | Motor B pulley |
| Left rear corner, lower idler | Right rear R1 idler |
| Across the back to the right rear corner, lower idler | Right front idler |
| Right joint, smooth idler | Right joint, toothed idler |
| Carriage right clamp, rear | Carriage right clamp, front |

[FIG: s8_belts | Seen from above: belt A (orange) and belt B (blue) around the frame. Each belt crosses the back on its own plane.]

1. Clamp the first end of each belt: lay its teeth on the rack in the clamp channel, then fit the cap with 2 × M3 × 16 and nuts. Leave about 15 mm of tail.
2. Push the gantry back until both joints touch the rear hard stops, so the gantry is square.
3. Pull each belt snug by hand and clamp its second end.
4. Tension each belt with its front idler, belt A on the left and belt B on the right:
   - loosen the axle nut;
   - turn both tension screws evenly;
   - re-tighten the axle.
5. Move the carriage by hand over the whole bed.

> **Check** Every belt stays centred on every idler over the whole bed. Tension targets are still an open item: set both belts the same and check the gantry stays square.

## Step 9. Dock rail, purge stations and buckets

**You need:** both dock-rail and station-rail brackets; two 1515 × 739 mm bars; the five INDX docks; five cradles with their wiper pads, five buckets; M6 × 14 (8) with drop-in T-nuts; M3 × 8 socket head (4) and M3 × 8 countersunk (10) with 1515 T-nuts (14).

[FIG: s9_docks | The dock rail with the five INDX docks and parked tools, and below it the station rail with the five purge cradles, wiper pads and buckets (orange).]

1. **Dock rail.** Bolt both dock-rail brackets into the inner T-slots of the front uprights, 2 × M6 × 14 each, in the middle of their slots.
   - Drop in the 1515 × 739 bar and fix each end with M3 × 8 into a T-nut in the bar.
   - The bar's centre sits 3.3 mm above the top face of the side 3030s. The slots give ±5 mm for the INDX dock height.
2. **Docks.** Hang the five INDX docks on the bar with their own screws. Each dock's tool centre goes at:

   | Tool | T0 | T1 | T2 | T3 | T4 |
   |---|---|---|---|---|---|
   | From the left upright (mm) | 95 | 217 | 339 | 461 | 583 |
   | Klipper X | −20 | 102 | 224 | 346 | 468 |

   These are tool centres, not dock bodies: each dock body sits mostly to the left of its tool. Klipper's dock calibration fine-tunes them.
3. **Station rail.** Bolt the station-rail brackets into the same slots, 129 mm lower than the dock-rail brackets. Fit the second 1515 × 739 bar the same way.
4. **Cradles.** Put two M3 T-nuts per cradle in the top slot of the station rail. Fit the five cradles with 2 × M3 × 8 countersunk each, their left edges at:

   | Cradle | T0 | T1 | T2 | T3 | T4 |
   |---|---|---|---|---|---|
   | Left edge from the left upright (mm) | 82 | 204 | 326 | 448 | 570 |

   Each cradle sits under its own tool, with the wiper pad to the tool's right.
5. **Buckets.** Slide each bucket in from the front until its flange meets the cradle. It drops onto the detent ridge. Use the matching T number. To empty one: open the door, pull the flange, slide it out 60 mm and lift it out. No fasteners.
6. Close the door.

[FIG: s9_station | One tool's station from the front: its dock above, the cradle, wiper pad and bucket below, just right of the tool.]

> **Check** The door clears the bucket flanges by 3 mm and the dock fronts by 2 mm.

## Step 10. PTFE tubes and the cable chain

The tubes come in at the top front, straight above the docks, and hang free to the tools. The head's cable runs in an igus cable chain lying on its side, from a mount on the left top 3030 to a bracket on the carriage beside the head. The chain only bends sideways, so it folds into a U across the machine as the head moves.

**You need:** the five coupler blocks with PC4-M10 couplers; 8 m of 4 × 2 mm PTFE tube; 4 m of 1.0 mm piano wire and tape; the chain mount and chain head bracket; the igus E2.10.16.018.0 chain (41 links, 819 mm) with E2.100.16.34PZ end brackets; M6 × 10 (12) with drop-in T-nuts; M3 × 8 (2) and M3 × 10 (4); six cable clips for the 3030 slot.

[FIG: s10_tubes | Coupler blocks on the front top 3030 (orange) and the tubes hanging to the tools: parked tubes hold an arch; the active tube swings clear above the head.]

1. **Coupler blocks.**
   - Bolt one block to the inner T-slot of the front top 3030 over each dock, with 2 × M6 × 10 into drop-in T-nuts. Centre each on its dock's tool position, the same distances from the left upright as in the dock table.
   - The top of each block stands 24 mm above the frame top, inside the top hat. Its front is cut back to clear the hat's front wall by 1–2 mm.
   - T1–T3's blocks send the tube straight back. T0's turns it 20° toward the middle and T4's 15°, so their long tubes don't bow out through the side frame. Fit each block over its own dock.
   - Thread a PC4-M10 coupler into each block's boss. Tap it M10 × 1, or let the coupler cut its own thread.
2. **Tubes.** Use one continuous tube per tool, from its dryer on the deck, down through its lid hole (step 11), down the block's channel, through the coupler and into the tool's push-fit. Leave this much free between the coupler and the tool:

   | Tool | T0 | T1 | T2 | T3 | T4 |
   |---|---|---|---|---|---|
   | Free length (mm) | 791 | 717 | 649 | 680 | 750 |

   Tape a 1.0 mm piano wire along each free length, from the coupler to about 20 mm above the tool.
3. **Chain brackets.**
   - Bolt the head bracket to the carriage's rear-right corner with 2 × M3 × 8 into its inserts. Its face stands behind and above the head's right side.
   - Bolt the chain mount to the inner slot of the left top 3030 with 2 × M6 × 10 into drop-in T-nuts, 50 mm behind the 3030's middle (Y 25 to 95 from the frame centre).
4. **Cable chain.**
   - Take the chain to 41 links (819 mm). Fit an igus end bracket on each end and screw them to the two brackets' faces, 2 × M3 each, with the chain lying on its side.
   - Open the chain along its outer side and lay the INDX toolhead cable in from the head end. The cable comes up out of Bondtech's strain relief clip and curves about 30 mm sideways into the chain's end.
   - From the mount, run the cable up beside it, along the left top 3030 in slot clips to the left rear corner, and across the back to the electronics box. The run is about 1.67 m, inside Bondtech's 178 cm cable.

[FIG: s10_chain | The cable chain (orange) from its mount on the left top 3030 to the bracket on the carriage, folded into its U.]

> **Hand check** Move the head by hand to each front corner, each dock and the back corners. The chain folds flat into its U without dragging on the head or the frame and stays under the parked tubes' arches. No tube touches the head, and every tube top stays below the top hat's lid.

> **Before you buy the chain** Check the igus end brackets' M3 hole spacing (29 mm in igus's drawing) against the parts in hand, and ask igus for the E2.10's unsupported length lying on its side, or watch for droop at full stretch.

## Step 11. Spool deck and dryers

The dryers stand on a plywood deck above the top hat, on four printed feet. Each foot stands on the hat's rim at one corner, straight over a frame upright, so the weight goes into the frame and nothing rests on the lid. The deck's underside is 29 mm above the lid's top, which keeps the chamber's heat off the dryers and clears the lid's 22 mm handles by 7 mm. The tubes rise straight out of their blocks, through five holes in the lid and up through a notch in the deck's front edge.

**You need:** 15 mm birch plywood, 820 × 756 mm; the four deck feet; double-sided tape; eight 4 × 16 mm pan-head wood screws; the Sunlu S4 (T0–T3) and a single-spool dryer such as the Sunlu S2 (T4).

[FIG: s11_deck | The deck on its four feet (orange) over the top hat, the dryers behind the notch and the five tubes rising through the lid.]

1. **Lid holes.** Take the lid out of the hat.
   - Mark five holes 43 mm from its front edge, at 125, 247, 369, 491 and 613 mm from its left edge, seen from the front.
   - Drill them 3 mm first. Put the lid back in its pocket and look down through each hole: it should be straight above its block's channel.
   - Open the holes to 6 mm and deburr them. Use a bit suited to the panel and back it with scrap.
2. **Deck.** Cut 820 × 756 mm from the plywood.
   - Cut a notch in one long edge, which becomes the front: 538 mm wide and 72 mm deep, starting 110 mm from the left end (172 mm from the right end).
   - Round the notch's back edge, where the tubes bend over it. Seal or paint the deck.
3. **Feet.** All four are the same part.
   - Set one on each corner of the hat. Its skirt drops over the hat's corner and its legs stand on the rim, just outside the lid.
   - Put a strip of double-sided tape on top of each foot. Lower the deck onto them, notch at the front, its edges in line with the hat's corners. Press down.
   - Lift the deck off with the feet stuck to it and turn it over. Drill 2.5 mm pilots through each foot's two holes and fix it with two 4 × 16 mm screws.
4. **Deck on.** Lower the deck onto the hat so the feet's skirts drop over the corners. With both dryers and five full spools, each foot carries about 45 N, and the deck sags about 2 mm in the middle.
5. **Dryers.** Stand the S4 and the single-spool dryer on the deck behind the notch, wherever suits their outlets. Each tube needs to bend at a 60 mm radius or more between the notch and its outlet.
6. **Tubes.** Take each tube from its block straight up through its lid hole and the notch, over the notch's back edge and to its outlet. Label each outlet with its tool. Cut each tube to length once its free length below the block is set.

> **Taking the lid off later** Unplug the five tubes at the dryers and lift the dryers off. Lift the deck off with its feet; it comes away from the tubes through the notch. Then lift the lid straight up over the tube ends. The tubes stay in their blocks.

## Step 12. Electronics

1. **Motors.** Motor A goes to MOTOR0 (the old `stepper_x` socket) and motor B to MOTOR1 (the old `stepper_y` socket). MOTOR3 and the old dual-carriage socket become free.
2. **INDX Link board.** Fit it near the Pi. The Link cable (178 cm) plus the host USB must total 2 m or less, so the USB lead can be 22 cm at most.
3. **Filament sensors.** Fit one runout switch per tool at the spool side and wire T0–T4 to the Octopus inputs PG10–PG14. (The switches and their mounts are not in the CAD yet.)
4. **Firmware and config.** Part 2 covers Kalico, the INDX head's firmware and the config.

## Step 13. Commissioning

Keep a hand on the power switch for every first move. Part 2 gives the INDX-specific checks in order; this is the machine side.

1. **Directions.** Run `STEPPER_BUZZ` on each motor. Check the CoreXY directions: motor A moves the head along X+Y, and motor B along X−Y.
2. **Homing.** Y homes to the **rear** stop, never toward the docks. The homing homes Y then X twice each, ending 4 mm off the rear and left stops.
   - Start with the head in the middle of the bed. Run `G28 Y` alone, then `G28 X`. If an axis stops before reaching its stop, lower that motor's `driver_SGTHRS`. If it hits the stop and keeps pushing, raise it.
   - Then run `G28 X Y`. Check the head goes to Y 388.8 before homing X. Don't run a full `G28` yet: Z homes on the load cell, which is calibrated in Part 2, section 8.
   - Repeatability: run `G28 X Y` five times. After each, send `G0 X250 Y250 F6000`, `M400`, then `GET_POSITION`, and note the `mcu:` numbers for `stepper_x` and `stepper_y`. They should agree within 16 (0.05 mm).
3. **Limits.** Check the stops and soft limits: X −35 to 545, Y −41 to 488.8.
4. **INDX head, docks and offsets.** Part 2, sections 8 and 9: the load cell first, then the first full `G28`, the heater model, the docks and the tool offsets.
5. **Z.** With the bed 20 mm higher, re-measure Z max (480 in `Motion_Z.cfg` is a placeholder). Then run `Z_TILT_ADJUST` and a mesh, both on the load cell with T0.
6. **Purge stations.** Before the first purge, fit-check them with no filament and the nozzles cold:
   - on the clearance line, jog to each tool's purge X (27, 149, 271, 393, 515);
   - step forward in Y to −40 a few millimetres at a time, watching the gaps to the docks on both sides;
   - then jog right 20 mm across the pad. The head should clear the next dock with room to spare.
7. **Wiper height.** Adjust the station-rail brackets so each pad's top is 1.2 mm above the nozzle tip.
8. **Purge test.** With each tool heated, run `PURGE_AND_WIPE TOOL=n`. Check the strand drops into that tool's bucket and the wipe crosses the pad.
9. **Power-loss recovery.** Before trusting it, do the dry run in `klipper/config/PLR_INDX_NOTES.md`: no filament, cut power at layer 3, then walk the staged plan one line at a time.
10. **First print.** Run a small single-tool print, then a tool-change test across all five tools. Watch the tubes and the cable chain during the first tool changes and at the front corners.
