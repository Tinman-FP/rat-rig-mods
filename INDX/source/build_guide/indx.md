# Part 2: INDX setup on this machine

Part 2 fits and commissions the Bondtech INDX: one Smart Head on the single carriage, five passive tools docked along the front. It assumes the gantry is finished and `G28 X Y` homes reliably to the rear and left stops.

**Status.** The Kalico config in `klipper/config/` is a draft. It loads in Kalico's offline batch mode but has never run on this printer. Bondtech's macros are pinned at `ae64179`. Everything here was checked against Bondtech's README at `566e4d1` (2026-11-19). Where Bondtech and our config differ, this chapter follows the config and says why.

## 1. What INDX is on this machine

The Smart Head is the only active part: induction coil, contactless IR nozzle sensor, Bondtech's self-tensioning DX extruder, load cell, accelerometer, extruder encoder and all the electronics. It never leaves the carriage.

T0–T4 are 0.6 mm steel CHT tools: a filament path and a nozzle, with no heater, thermistor or wiring. A tool is heated only while it sits in the coil. In its dock it cools by itself, so it barely oozes, and it cannot be preheated.

The docks hang on a 1515 rail across the front, 122 mm apart, at printer X −20, 102, 224, 346 and 468. Each tool has its own purge bucket and wiper pad just right of its dock.

A tool change here:
1. Z lifts 1.0 mm (`z_hop`).
2. The head goes back to the clearance line, Y 0, and along it to the current tool's dock.
3. It runs in along Y to the dock (tools seat at Y −40.0), releases the tool and backs out.
4. Along Y 0 to the next dock, in, latch, and the load cell confirms the seat.
5. Back at Y 0 the tool's offsets go on, the coil heats it, and printing resumes.
6. Our `AFTER_TOOL_CHANGE` saves the power-loss checkpoint and checks that tool's runout switch.

Bondtech quotes about 14 s a change, 4–8 s of it heating; longer travel adds time, and these docks span 488 mm. `G28 Z` always probes with T0, and every other tool's Z offset is stored relative to T0.

## 2. Before you start

**Parts.** From Bondtech: Smart Head with the MGN-12 X-carriage; Link board with 178 cm Link cable, 330 mm AWG18 power leads and a crimp kit; five 0.6 mm CHT tools; five Tool Dock 1515 (MakerBeam); the dual 40×10 radial ducts and blowers. From our BOM: a USB data cable, 22 cm or shorter (a proper data cable, not charge-only); the 739 mm dock rail and brackets; tubes, couplers, piano wire and the igus chain; five runout switches for PG10–PG14 (mounts not yet in CAD).

**Print first** (not in our Tinman project): Bondtech's dock jig `INDX_Dock_calibration_tool.stl`, and the shroud clips `INDX_Part_Cooling_Interface_left/right.stl` if the cooling kit lacks them.

**Also:** hex keys, calipers, a jumper cap for CAN RESET, and a fresh snapshot of the live config, `variables.cfg` and Klipper version.

**Electrical limits:**
- 24 V throughout. The head is rated 24 V maximum and draws about 60 W.
- The Link board takes 24 V straight from the PSU on the 330 mm leads; it has a 4 A fuse and reverse-polarity protection. The head is powered through the Link cable only.
- USB plus Link cable must be 2 m or less. With the 178 cm Link cable the USB can be 22 cm at most, so the Link board sits beside the Pi. Check it also reaches the PSU on its 330 mm leads before fixing it.
- The Link cable's route is about 1.67 m, leaving roughly 11 cm spare. No detours.

**Ways to damage the head:**
- Pulling a tool off while the coil is on crashes the head's firmware (`FIRMWARE_RESTART` to recover).
- Paper, loose wiring or anything flammable near the coil.
- The internal flat cables, if you ever open the head: a cable inserted at an angle shorts pins and will probably kill the board at power-up. The MCU board's FFC latches are open when up; press them down to lock.
- Heat: the head is rated 60 °C ambient and 300 °C at the nozzle. Our chamber cap is 55 °C. PPS-CF stays on the Qidi.
- The head's USB header has DP+ and DP− labelled the wrong way round. Wire any future USB device by function.

## 3. Fitting the Smart Head

The carriage goes on in step 7 of Part 1. This picks up at its last step.

1. Bolt Bondtech's X-carriage to the printed carriage's front: 4 × M3 × 10 into the inserts on the 20 × 20 grid. Firm, not crushing. (Bondtech designed it for an MGN12H; here it sits on our carriage over the stock MGN12C, open item 2.)
2. Seat the Smart Head flat on the X-carriage and fix it with its four screws.
3. Fit the cooling now, before any dock work. Each side: loosen the front-cover screw; fix cover and shroud clip together with an M3 × 8; hook the duct's top tab into the cover's top slot and swing the bottom in until it seats.
4. Check both ducts sit exactly as in Bondtech's model. Every head-to-dock clearance here was measured with Bondtech's duct meshes: the head clears a parked tool with the nozzle 41.4 mm to its right or 44.5 mm to its left, and the clearance line is 40 mm behind the docked nozzles because of these ducts.
5. Fit `chain_head_bracket` at the carriage's rear-right corner (2 × M3 × 8). Check the igus end bracket against the 29 mm hole spacing before fitting inserts, then screw it on.
6. Lay the Link cable into the chain from the head end; the chain opens along its side, so the XT30 never threads through. From Bondtech's strain-relief clip the cable rises about 25 mm and turns about 30 mm into the chain. That bend is short (open item 10): it must not be forced.
7. Move the head by hand to each front corner and past each dock. The chain should fold flat, ride about 12.8 mm above the clip, and never drag.

[FIG: i_head | The INDX head on the carriage from the rear right: the X-carriage, the radial ducts, the chain head bracket (orange) and the chain's moving end.]

## 4. Docks and tools

1. Fit the dock rail (INSTALL.md 9.1), brackets centred in their ±5 mm slots. The rail is MakerBeam XL compatible, the profile Bondtech's docks are made for, so their screws fit as supplied.
2. Hang the docks with tool centres at their CAD X, measured from the left front upright's inner face:

   | Tool | T0 | T1 | T2 | T3 | T4 |
   |---|---|---|---|---|---|
   | From upright (mm) | 95 | 217 | 339 | 461 | 583 |
   | Printer X | −20 | 102 | 224 | 346 | 468 |

   The dock body sits mostly left of its tool. Be accurate: the stations are fixed at dock X + 47 mm, with only 5.6 mm spare to the head's own dock and 10.5 mm to the next. A dock's X error comes straight out of those.
3. Set the height with Bondtech's jig, printer off. A parked tool must sit 2 mm higher than when held, and the jig sets that. Put T0 in the head by hand, fit the jig over its magnets, loosen the rail brackets, and push the head toward a dock: the jig should enter the dock's magnet holes without forcing the head up or down. Tighten. Set it at T0 and T4, then check T2.
4. Push on each dock; nothing may move. The 739 mm bar is held only at its ends, so press hardest mid-span. Bondtech's docks need pickups to repeat within 0.2 mm.
5. Check each Tool Dock Activator, the upright bracket on M3 × 10 and nut. It trips the latch at pickup, so it must be truly vertical. Use a small square.
6. Seat T1–T4 in their docks; the magnets pull them home. Keep T0 out for section 8.
7. Close the door: the dock fronts should clear it by 2.0 mm.

**Tubes.** Bondtech warns that with four or more tools, loose tubes can knock a parked tool out, which can wreck head, tool or dock. They suggest bundling tubes or fixing them along the frame top. Here each tube enters through a coupler block on the front top 3030 straight above its dock, and its free length carries a 1.0 mm piano wire taped from the coupler to about 20 mm above the tool. Cut the free lengths to the route check's figures: T0 791, T1 717, T2 649, T3 680, T4 750 mm. Parked tubes then arch above the chamber front and the active tube clears the head. Too short, and a tube pulls on the head at the far corners.

[FIG: i_docks | The dock row from the front with T0–T4 seated, at printer X −20, 102, 224, 346 and 468 (left to right).]

[FIG: i_dock_side | One dock from the side: the 1515 dock rail on its bracket (orange), whose slots give ±5 mm of height, the dock and its parked tool.]

[FIG: i_tubes | The PTFE tubes from the coupler blocks to the tools: parked tubes arch over the front of the chamber; the active tube (T0 on the head) swings clear above the head.]

## 5. Wiring and the Link board

1. Mount the Link board beside the Pi. Connect 24 V and GND from the PSU; check polarity yourself.
2. Set the Link board's switch to **USB**, and the switch on the head's MCU board to **USB**. They must match. Bondtech uses CAN only with RRF; Kalico talks USB.
3. Run the Link cable along the back to the left rear corner, along the left top 3030 in slot clips, down beside the chain mount, and through the 819 mm chain to the head. Seat both plugs fully.
4. Connect the short USB cable, Pi to Link board.

The head's connectors on this build:

| Connector | Used for | Config |
|---|---|---|
| Link cable (red/black 24 V/GND, yellow/white data, shield to GND at the Link board) | power and USB | `[mcu indxmcu]` |
| Fan (TACHO, FAN+, GND) | both 40×10 blowers | `[fan]`: `part_cooling`, `part_cooling_tacho` |
| LED (5 V, NP OUT, GND) | the head's 16 front LEDs | `[neopixel indx]` |
| Endstop (3.3 V logic) | unused | Bondtech's `[gcode_button endstop]` omitted |
| USB | unused | labels swapped (section 2) |

The motor, heatsink fan, coil and IR sensor are wired inside the head. Bondtech describes the termination jumper only for CAN bus ends; nothing in their USB setup changes it. CAN RESET is fitted only to flash.

[FIG: i_chain | The Link cable's run inside the machine: from the chain mount on the left top 3030 (orange), through the 819 mm igus chain to the bracket on the carriage.]

## 6. Flashing the head with Kalico

Kalico contains both the INDX host code and the head's firmware. Don't install `indx_klipper`; that is for mainline Klipper.

1. Power off. Fit the jumper on CAN RESET. Power on: the head starts in its bootloader and its LEDs blink blue.
2. Confirm it: `lsusb | grep 04d8:e483` should list "INDX Toolboard Bootloader".
3. Build and flash from the Kalico tree:
   ```
   cd ~/klipper
   KCONFIG_CONFIG=board_configs/bondtech_indx_usb.config make
   KCONFIG_CONFIG=board_configs/bondtech_indx_usb.config make flash FLASH_DEVICE=04d8:e483
   ```
   Keep `KCONFIG_CONFIG=` on the flash line too: a plain `make flash` uses the tree's default config, which is probably the Octopus's. The board config already selects the SAME51, USB and the INDX heater; no `menuconfig`.
4. Power off, remove the jumper, power on.
5. `ls /dev/serial/by-id/`. Copy the `usb-Bondtech_INDX…` path into `MCU.cfg` under `[mcu indxmcu]`.

No device? A heatsink fan running nonstop means no firmware; a STATUS LED blinking slow-then-fast groups is a startup error. Reflash for either. Then check both switches and the Link cable. On a Raspberry Pi 3, Bondtech's fix for a USB enumeration bug is `dtoverlay=dwc2` at the end of `/boot/firmware/config.txt`.

## 7. Configuration

Copy `klipper/config/` over the old files, move the retired ones out (listed in `klipper/README.md`), and fetch Bondtech's macros at the pin:
```
git clone https://github.com/BondtechAB/INDX.git ~/printer_data/config/INDX
git -C ~/printer_data/config/INDX checkout ae64179
```

| File | Job |
|---|---|
| `printer.cfg` | Include order: `INDX_Tools.cfg`, Bondtech's three files, then `homing_indx.cfg` |
| `MCU.cfg` | Octopus and `indxmcu` serials: **fill in both** |
| `INDX_Head.cfg` | Bondtech's head sections: heater, extruder, TMC2240, fan, LEDs, head temperatures, LIS2DW, encoder, load cell |
| `INDX_Tools.cfg` | Our copy of Bondtech's `indx.cfg`: five docks, clearance line, probe point, checks, T0–T4, `AFTER_TOOL_CHANGE` |
| `INDX/macros/indx-tc-macros.cfg`, `indx-cal.cfg`, `homing.cfg` | Bondtech's tool change, calibration and homing macros, as shipped |
| `homing_indx.cfg` | Replaces the G-code of Bondtech's `[homing_override]`: Y to the rear, Y and X twice each, then Bondtech's T0 fetch and Z probe |
| `System.cfg` | `[save_variables]` in the existing `variables.cfg`; `[respond]` |
| `Leveling.cfg`, `Resonance.cfg` | Z tilt, mesh and input shaping, all with T0 on the head |
| `Stations.cfg`, `Filament_Sensors.cfg` | `PURGE_AND_WIPE`, `CLEAN_NOZZLE`; one runout switch per tool |
| `Gcode_Macro.cfg` | `START_PRINT_ADV`, `FILAMENT_LOAD`, `FILAMENT_UNLOAD`, prechecks |

Don't include Bondtech's own `indx.cfg`. Klipper merges same-named sections, so both would mix and the last loaded would win, tool count included.

**Fill in:** the two serials; later, the measured docks and `docks_calibrated: True`. `nozzle_diameter` is already 0.6 to match the five 0.6 mm tools, as Bondtech asks. Calibration writes `counts_per_gram`, `reference_tare_counts` and the heater model into `SAVE_CONFIG` itself.

**Already set** in `INDX_Tools.cfg`: five tools; `dock_dir: -1` (front, Bondtech's default); `clearance_y: 0.0`; `trigger_offset: 5.0`, so the latch trigger line is Y −35; probe point 255, 242; pickup and park checks on.

**Leave alone:**
- `rotation_distance: 5.7`, `rref`, `run_current`, `chain_count`, the `[indx]` `pid_*` values and `control: watermark`. The latch is driven by the extruder motor and the macros assume 5.7. Tune flow in the slicer.
- `smooth_time: 0.3`, which stops the display and waits lagging the fast heat-up, and `max_temp: 300`.
- Bondtech's three files.
- The single `[save_variables]`. Bondtech's README uses `indx_vars.cfg`, but Klipper allows only one, so INDX shares `variables.cfg`. It now holds the tool on the head, the latch state and every offset: back it up.
- Any `M104`/`M109` of our own. Bondtech's versions refuse to heat an empty head and ignore temperatures for parked tools; another definition would replace them.
- `max_model_error`. With no thermistor in the tool, the heat model is the main runaway guard.

Note that `SET_TOOL_FILAMENT` is now Bondtech's heat-model macro; our old label macro is `SET_TOOL_MATERIAL`. `START_PRINT_VALIDATE` accepts `HOTEND` from 150 to 300 °C, the head's limit.

## 8. First power-up checks

Bondtech's list runs MCU, extruder, fan, accelerometer, input shaping, heat-up, then load cell. Here input shaping needs a homed Z, and Z homes only on a calibrated load cell. The heat-up needs a tool in the coil, which before dock calibration must be seated by hand. So the load cell comes first. Bondtech's firm rule holds: no Z home before the load cell is calibrated. Until step 6, home with `G28 X Y` only (Part 1, step 13).

1. **MCU.** Mainsail should show `indxmcu` connected. If not: firmware, serial path, switches, Link cable.
2. **Extruder direction.** No tool, no filament:
   ```
   M302 P1
   G91
   G1 E10 F300
   G90
   M302 P0
   ```
   The gear must turn to feed filament down. If not, set `dir_pin: !indxmcu:motor_dir` and restart.
3. **Fan.** `M106 S255`: both blowers spin. `M107`.
4. **Accelerometer.** `ACCELEROMETER_QUERY` returns X, Y, Z values (add `CHIP=lis2dw` if Kalico asks).
5. **Load cell, head empty.** `CALIBRATE_LOAD_CELL` homes X and Y (our homing, Y to the rear), opens the latch and tares. Nothing can verify the head is empty on a first run, so look. Seat T0 by hand, empty of filament, then `CALIBRATE_LOAD_CELL_APPLY GRAMS=1600`: it locks, calibrates against the 1600 g locking force and unlocks. Lift T0 off. `SAVE_CONFIG`.
6. **First full home.** Seat T0 by hand again and hold it while running `MANUAL_TOOL_SEAT TOOL=0`, which locks the latch and records T0. Then `G28`. Check that Z lifts first; that Y homes to the rear and X homes at Y 388.8, then each again with X at Y 484.8; that the head never comes forward of Y 0; and that Z probes at X 255, Y 242. T0 is already on, so there is no dock trip. Then do the Z work in Part 1, step 13 (Z max, `Z_TILT_ADJUST`, mesh).
7. **Heater model.** T0 on the head, nothing flammable near it. Run `INDX_CALIBRATE`, which fits the safety model, then `INDX_FAN_CALIBRATE`, which fits the part fan's cooling. Bondtech asks for the nozzle at print height over a clean plate only for CPAP blowers. The reason (fit the model in the airflow the nozzle really sees) applies to these ducts too, so run it with T0 about 0.2 mm over clean PEI. Then `SAVE_CONFIG`. The heater itself is on/off; the model only supervises it. One run covers all five identical tools. Our `[fan]` has no `off_below`, as the fan fit requires.
8. **Input shaping.** With T0 on: `TEST_RESONANCES AXIS=X`, `TEST_RESONANCES AXIS=Y`, `SHAPER_CALIBRATE`, and save the result in `[input_shaper]`. `Resonance.cfg` tests at 255, 242, Z 20. Missing Python modules: install numpy and matplotlib as Bondtech lists. Do this before ever using `MODE_SPORT`.

## 9. Docks and tool offsets

**Rules near the docks:** jog 0.1 mm or less near a dock; X right before any Y toward it; a hand on the power switch; `G28` after any crash before recording anything. Y stops at −41, the soft limit.

Until `docks_calibrated` is True, INDX refuses tool changes, parking, and any `G28` that would fetch T0. Swap tools by hand: support the tool, `MANUAL_TOOL_REMOVE` (it drops as the latch opens), dock it, hold the next one on the head and run `MANUAL_TOOL_SEAT TOOL=n`.

[FIG: i_front_plan | The front strip from above, front at the bottom. Orange: the docked nozzles at Y −40. Green: the latch trigger line at Y −35. Blue: the clearance line at Y 0, 40 mm behind the docked nozzles; all X travel near the docks happens on it.]

**Dock X, all five first.** For each tool n, with tool n on the head and dock n empty: `M84`; slide the head by hand to dock n and line the tool up; `CALIBRATE_DOCK_X TOOL=n`. Kalico's `INDX_DOCK_MEASURE` homes Y, then X, and reports `variable_tN_x`. No restart between tools. It homes once per axis by Kalico's own method, not our twice-each sequence, but Y still goes to the rear first. To measure against our homing instead: `G28`, jog along Y 0 to the dock, and `READ_DOCK_POSITION TOOL=n`. Compare each result with CAD; move a dock that is far off rather than accept it (section 4). Paste all five, `RESTART`, re-seat T0 with `MANUAL_TOOL_SEAT TOOL=0`, and `G28`.

**Dock Y, one tool at a time, T0 first:**
1. On Y 0, jog to the new `tN_x`.
2. Jog in Y toward the dock: coarse while clear, then 0.1 mm, until the tool sits fully home.
3. `CAL_SET_DOCK_Y` reports the current Y as `variable_tN_dock_y`. Expect about −40.0.
4. Jog straight back to Y 0. The latch stays locked, so the tool should leave with the head, as after a pickup. Watch it.
5. Swap by hand to the next tool.

Then check the clearance yourself. Bondtech's macros only demand 26 mm; this head's ducts need more. The CAD sweep cleared at 38 and 40 mm, and the design uses 40. With `clearance_y: 0.0`, every `tN_dock_y` must be −38.0 or deeper. If one is shallower, raise `clearance_y` by the difference in both `INDX_Tools.cfg` and `_STATION_VARS` in `Stations.cfg`; it costs that much print depth. Set `docks_calibrated: True` and `RESTART`.

**First tool changes, no filament.** Tools cold, T1–T4 docked, T0 on the head.
1. `MODE_STEALTH` (20 % speed) for the first passes, if you like.
2. `G28`, then `PARK_TOOL`. Watch T0 dock and the head leave cleanly.
3. `T0`. The console prints the seat reading ("T0 seated: load cell … g"). Note it for every tool.
4. `T1` to `T4`, one at a time, then `TC_CYCLE_ALL`, which picks up and parks all five and leaves the head empty.
5. `G28` with the head empty: INDX now fetches T0 itself for the first time.
6. `MODE_NORMAL`.

The T macros also run `AFTER_TOOL_CHANGE`, which does nothing outside a print. If a pickup fails, don't repeat it at speed: re-measure that dock.

**Station fit check** (open item 4), cold. For each tool: on Y 0 go to its purge X (27, 149, 271, 393, 515); step forward to Y −40 a few millimetres at a time, watching both neighbouring docks; jog 20 mm right across the pad and check the next dock clears easily. Then set the station rail so each pad's top is 1.2 mm above the nozzle tip.

[FIG: i_station_top | T2's station from above. The green dot is the purge spot over the bucket, 47 mm right of the dock (printer X 271, Y −40); the blue bar is the wipe stroke, 4 to 20 mm right of the purge spot, across the wiper pad (orange).]

**Z offsets: `CAL_Z`.** Run it now, with no filament in any tool: filament in the gears upsets the readings during the latch moves. Later, unload all five before re-running it. For each tool it picks up, taps three times at a debris spot, probes until the last four readings spread less than 0.005 mm, takes a median of five and parks. T0 is the reference; the others are saved as `tN_offset_z`. Check them with `CAL_CHECK_OFFSETS`. `CAL_Z` ignores `probe_x/probe_y`; its default "rear" spot comes from the axis limits. Reading `indx-cal.cfg`, that is X 255, Y 478.8 here, with debris taps at X 245 to 225, 5.7 mm in from the PEI's rear edge. Keep that strip clean. `CAL_Z NOZZLE_TEMP=150 SOAK=10` measures warm, with clean tips only. `RESET_TOOL_OFFSETS` starts over. Overall first-layer height is `[load_cell_probe] z_offset`; Bondtech's −0.15 is only a start.

[FIG: i_bed_plan | The bed from above, front at the bottom, with the probe points: G28 Z at X 255, Y 242 (orange); the three Z-tilt points at X 85 and 425, Y 45 and at X 255, Y 385 (blue); the CAL_Z spot at X 255, Y 478.8 near the rear edge (green).]

**XY offsets, always against T0.** Either print a two-tool offset test (Bondtech points to the IDEX offset print on Printables) as T0 + T1, then T0 + T2, and so on, never T1 against T2. Or use a camera: centre T0, `CAL_ONE_SET_CAMERA_REF`; then for each tool `CAL_TWO_PREP_TOOL_CAL TOOL=n`, re-centre, `CAL_THREE_SAVE_XY_OFFSET`. These replace our retired IDEX camera macros. The camera mount isn't in the CAD; put it behind Y 0, because the macro travels straight to the saved point.

## 10. Loading and unloading filament

Prerequisites: `INDX_CALIBRATE`, docks, station fit check and `CAL_Z` done. Each filament runs from its dryer, through its runout switch, down its tube to the tool. Push it down by hand as far as it goes, then load on the head over the tool's own bucket:

```
FILAMENT_LOAD TOOL=n TYPE=PLA [FILAMENT=name] [TEMP=...] [MEASURE=1]
```

It picks up tool n and moves to its purge spot. There it runs Bondtech's `LOAD_FILAMENT`, which tells the heat model the filament type, heats and waits, then feeds and primes into the bucket. Then it wipes and returns to Y 0. `FILAMENT=` sets the display name (`SET_TOOL_MATERIAL`).

- `TYPE` picks a Bondtech preset (PLA, PETG, ABS, ASA, PA, PC, TPU), which sets a load temperature, from 210 °C for PLA to 270 °C for PC, and the model figures. These are saved per tool and restored at every pickup. Bondtech suggests adding materials to `indx-cal.cfg`, which we keep as shipped. For other materials use `TEMP=` with `SET_TOOL_FILAMENT`, or measure.
- `MEASURE=1` measures the heat capacity instead. The firmware applies it globally, not per tool. Run `SAVE_CONFIG`, then after the restart `SET_TOOL_FILAMENT TOOL=n DENSITY=1.0 HEAT_CAPACITY=<measured>`. Density 1.0 is expected: only the product matters.
- After each tool's first load, run `PURGE_AND_WIPE TOOL=n` while it is hot. The strand should drop in its own bucket and the wipe should cross the pad.
- TPU: Bondtech wants a short, straight feed and their non-CHT tool for soft filaments. These are CHT tools on tubes a metre or more long, so leave TPU out unless both change.

Unloading is our macro; Bondtech has none:
```
FILAMENT_UNLOAD TOOL=n TEMP=... [LEN=160] [SPEED=8]
```
It picks up the tool and moves over its bucket. It heats to `TEMP` (default 220; give the material's own temperature), pushes 8 mm to shape the tip, and retracts `LEN` in 45 mm steps. Then it turns the heater off, wipes, and marks the tool EMPTY. Pull the rest back from the dryer end. A tool with an empty runout switch blocks prints that use it; `FILAMENT_STATUS` lists all five.

## 11. Printing

**Orca, change filament G-code:**
```
CHANGE_TOOL TOOL={next_extruder} TEMP={new_filament_temp}
AFTER_TOOL_CHANGE TOOL={next_extruder}
M400
```
Line 1 is Bondtech's. `TEMP=` heats the incoming tool once, to its own first-layer-aware temperature, rather than to the old tool's. Line 2 is ours: during a print it saves the checkpoint and pauses if the new tool's switch reads empty.

**Start G-code:** keep the existing `START_PRINT` line and add `TOOLS=`, either a list (`0,2,3`) or five flags:
`TOOLS={is_extruder_used[0]},{is_extruder_used[1]},{is_extruder_used[2]},{is_extruder_used[3]},{is_extruder_used[4]}`
Optionally add `PRIME=`, the millimetres purged from the first tool (default 8). The mesh defaults to 7 × 7, since each touch takes about 5 s.

`START_PRINT_ADV` then:
1. Runs prechecks for every tool used.
2. Runs `G28`, which ends with T0 on the head.
3. Heat-soaks, with the chamber capped at 55 °C.
4. Runs `G28 Z` and wipes T0 cold on its pad.
5. Meshes on cold T0 and repeats the prechecks.
6. Picks up the first tool with `TEMP=`, then runs `M104`/`M109`.
7. Purges and wipes it over its bucket.

Heating comes after the pickup because until a tool is in the coil there is nothing to heat. Bondtech's `M104`/`M109` skip an empty head, and they ignore temperatures sent for parked tools.

**Slicer settings:**
- No standby or preheat temperatures for any tool. A parked tool cannot be heated.
- A wipe tower is recommended, and a small one is enough. Mid-print primes go there, because the stations run only at start and at load/unload. Don't put `PURGE_AND_WIPE` in the change G-code as drafted: it travels at the current Z, across the print.
- Interface layers: with Orca's "Enable tower interface features" on, interface-layer changes use each filament's "Interface layer print temperature". Its default of −1 means the filament's maximum recommended temperature, and above 300 °C Kalico refuses it and the print stops. Set a real value on every filament, or leave the feature off (its default). Editing the change G-code can't help, because Orca applies the override afterwards.
- Speed modes apply to tool-change moves only and persist across restarts: `MODE_NORMAL` (70 %, the default), `MODE_STEALTH` (20 %), and `MODE_SPORT` (100 %, only after input shaping).

## 12. Pickup and park checks, and recovery

Every pickup and park is checked with two load-cell readings taken a few seconds apart, so tare drift doesn't matter.

- **Pickup, 680 g or more:** seated.
- **Pickup, under 230 g:** the head is empty. INDX re-homes X/Y, parks, and tries once more. Sport mode drops to Normal until you run `MODE_SPORT`. If the second try fails, the heater goes off and no tool is recorded.
- **Pickup, in between:** the tool may be half on. There is no retry. The heater goes off, the tool stays recorded, and `seat_suspect` is saved. `G28` with Z, `CHANGE_TOOL` and `PARK_TOOL` then refuse to run, even after a restart, until the head is checked.
- **Park:** the reading must change by 425 g. If not, the tool is probably still on the head; INDX stops with the heater off. If the heat model also complained, look for a blob from a detached print on the nozzle.

In a print, a failed pickup pauses with nothing moved. Outside one, and inside `G28`, it stops with an error. Display alerts starting `!` are warnings and `>` asks for action; both clear after the next good `G28`.

**Machine note.** The retry's re-home (`_INDX_REHOME_XY`) is `G28 X Y`, our twice-each homing, except inside `G28` (the T0 fetch at print start). There it homes Y, moves to `clearance_y`, and homes X once at Y 0 instead of Y 388.8. Y 0 clears the docks by design, but our homing check never exercised that path. Watch it the first time.

**Recovery:**
1. Look at the head and the dock before moving anything.
2. Match the command to what you see:
   - Tool fully latched: `MANUAL_TOOL_SEAT TOOL=n`.
   - Tool half on, or you want it off: support it, run `MANUAL_TOOL_REMOVE`, and dock it by hand.
   - Head already empty and only the record wrong: `MANUAL_TOOLHEAD_RESET`. Never with a tool latched; it changes the record, not the latch.

   Each of these clears `seat_suspect`.
3. Run `INDX` to check that the lock state, active tool and seat force agree with what you see.
4. In a paused print: head empty, tool in its dock, run the exact `CHANGE_TOOL …` line the console gave, then `RESUME`. Outside a print: `G28`, then `Tn`.

Power-loss recovery refuses to resume unless the tool on the head matches the checkpoint, the latch is locked and `seat_suspect` is clear. Do the dry run in `PLR_INDX_NOTES.md` before relying on it.

## 13. Maintenance and troubleshooting

**Inspect** every 500,000 tool changes, or about every 1,000 print hours. `INDX` shows the count. Check for play in the opening mechanism and drive gears; that the activator (extruder closed) moves slightly without sticking and the magnet activator is friction-free; that there are no nozzle marks on the coil; and that the gears aren't worn. Then grease the drive and motor gear teeth.

**Cold pull**, with light-coloured PLA:
1. Park the tool and jog the empty head to that tool's purge spot, so drips land in its bucket.
2. A park leaves the latch open (`INDX` shows OPEN). Don't run `MANUAL_TOOL_REMOVE` here: opening an open latch drives it into its stop. Take the tool from its dock, pull its tube, and hold the tool in the open head.
3. Bondtech's `M104` won't heat a head recorded as empty, so use `SET_HEATER_TEMPERATURE HEATER=extruder TARGET=260` (Bondtech's range is 250–280 °C). This deliberately bypasses their rule, so stay with the machine.
4. Push PLA through until about 30 mm comes out. Set 120 °C and keep pushing while it cools.
5. At 120 °C, hold the tool firmly into the head and pull the filament slowly and steadily until the plug comes out.
6. A good CHT plug ends in three thin strands. Repeat two or three times.
7. Set the target to 0 and remove the tool only when it is cold.

**Unreliable pickup**, checked in this order: that dock's X/Y; lost steps after a crash (re-home, re-measure); a dock or the rail moving; the activator not vertical; a tube pushing the tool. Compare the seat readings with the ones you noted in section 9.

**Wrong temperature.** Reading low or overshooting usually means the tool is not fully seated or is bent. The IR sensor sees it at a poor angle, reads low, and the coil keeps heating. Cancel and inspect before using that tool again. A model shutdown when the fan starts means a bad fan fit: re-run `INDX_FAN_CALIBRATE`.

**Head hits a dock while homing.** Bondtech's usual cause, X homing before Y, can't happen here. Check that `homing_indx.cfg` loads after `homing.cfg`, that `stepper_y` still homes positive to 488.8, and that Y's sensorless homing isn't stopping early (`driver_SGTHRS`). After any crash, re-home and re-measure the docks.

**A tube knocks a tool out.** Cancel, re-seat the tool, and correct that tube's free length, piano wire or block angle. The route check found the active T0 tube touching the chain with the head front-left, so watch that corner.

**After a crash, the latch misbehaves.** Look for damage, don't force it, and contact Bondtech before further use.

## 14. Bondtech's macros since `ae64179`

Checked 2026-12-07 in the Bondtech clone: `git fetch --depth 50 origin`, then `git log ae64179..566e4d1` and `git diff ae64179 566e4d1 -- macros/`.

- Two commits follow the pin, both dated 2026-11-19: `b620ec3` ("README: max_temp 300 in the example [extruder]") and its merge, `566e4d1` (PR #104).
- The `macros/` diff is empty. Nothing was renamed, `indx.cfg` gained no variables, and `homing.cfg`'s `[homing_override]` is unchanged.
- The only change is in the README: its example `max_temp` went from 350 to 300, the nozzle rating.
- Effect on us: none. `INDX_Head.cfg` already uses 300.
- `INDX_Tools.cfg` still carries every variable in Bondtech's `indx.cfg`, plus T4's two lines.

When the pin next moves, run the diff again and compare `homing.cfg`'s `[homing_override]` with `homing_indx.cfg` before trusting a `G28`.
