# Design notes

Written while the parts were drawn, newest first. Folders and pictures named here that are not in this repository hold other people's photos and are not shared.

BMW lists the same dash for the Z3 coupe and roadster (51458410970), and its 1999 M Coupe parts drawing shows it.
Axes are the car's: mm, zero on the ground at the centerline under the front axle, +Y rearward, +Z up, +X car's left.

- `cad/stl/`, `cad/step/`: one file per part, same axes. `parts.csv` has one row per part.
- `source/`: scripts. `seat.json` is the final move from the build axes to the car.
- The owner asked for none until told.

## New in draft 7.2: heater box follows engine bay 4.6
- The engine bay's firewall and blower moved about 14 mm forward and 20 mm up. The whole heater and air conditioning box with everything on it moved the same way: 0, -14, +20 mm. It meets the blower as before.
- Heater pipes and air conditioning pipes redrawn to the new holes (master's heights): X 221, Z 620 and X 205, Z 602; X -303, Z 637 and X -278, Z 624. They meet the engine bay's hoses and pipes.
- Center duct, left side duct, cables and drain hoses are bent to follow at the box; their other ends did not move.
- 28 parts changed. Largest overlap 1.1 cm3, at the joint of the left side duct, as before. Belongs with engine bay 4.6 or later.

## New in draft 7.1: opening for the steering column
From the photo of the bare dash, outline projected onto the cover's own surface.
- The bar under the gauges reaches about 9 mm lower: edge at Z 750, X 266 to 385. The opening is 143 mm wide at the bottom (X 253 to 396), 119 mm at the top.
- The slot at the left (headlight aim cover, 51458400289) sits about 15 mm further out, X 413 to 472, and its cover and pocket follow.
- The upper column cover of trim draft 4.7 overlaps by 0.4 cm3 at its front left corner; the trim parts model trims it to this edge.
- Five STEP files had gaps of 0.5 to 1.6 mm between faces (steering_column_holder, center_duct, lower_end_outer, pedal_area_trim, glove_box). Written again as closed solids of flat facets, 2026-12-30; shapes unchanged. The two thin light-filter and label prints in the heater control are still not clean solids in STEP.

## New in draft 7: both ends of the dash redrawn
From the owner's own scan of 29 December, 19:07 (driver's end), and two matched photos of other cars (passenger's end).
- **Driver's vent and light switch**: level, on one rounded face (radius 46 mm), vent 83 x 81 mm with six slots. They used to be flat and tilted by 8 degrees.
- **Passenger's vent**: its own part, about 101 x 81 mm, flat frame, recessed grille. It is NOT a mirror image of the driver's.
- **Cover ends**: a sloped lip under the vents (it goes on toward the steering column and, on the right, fades out above the glove box) and a closed side wall. Lower edge level at Z 679.5 from about X 440 outward.
- Window outlets, their ducts, the side ducts and the vent seals follow.
- **Surface**: the padded covers carry the dash grain, ../texture-library/dash-grain (not modeled in the parts).
- **Height, open**: against the door hinges, the scan puts the driver's vent 25 mm higher and 11 mm further back than here (scan doubt about 10 mm). The driver's-seat photo also puts the dash 20 to 30 mm higher against the hinges. But photos tie the vents to the gauges, and the owner's console scan ties the center to the tunnel. The dash stays in line with the gauges until one scan shows center, end and door together.
- Not in yet: the seam of the separate end panel on the side wall, the numbers on the light knob. The lip inboard of X 480 is a guess.
- Checks: every changed part closed; least distance to the windshield as before (5 mm, defroster strip 2 mm); largest overlap 1.5 cm3 (window duct in the front panel). Photos: vents within about 1 cm.
- The interior's knee panel has to come up to the new lower edge.

## New in draft 6.2: the center stack is turned toward the driver
The owner's console scan (27 December) reads 3.5 degrees (2.7 to 4.5), and eight photos solved together without assuming anything about the stack read 4.3 +- 1.4. Drafts up to 6.1 had it square to the car, which skewed the whole dash instead.
- **Center vent, radio frame, heater control, gauges and switches turned 3.5 degrees as one block** about the vertical line X 0, Y 1191 (driver's side forward).
- **The ends of the dash are mirror images**, near X +-646 and Y 1015. Width about 1290 mm.
- **Left end and left vent redrawn**: the vent was about 20 percent too large and 2 cm too far out. It is now the size of the right one and lies on the driver's-seat photo and the close-up.
- Gauge cluster, right vent, window outlets, glove box set and airbag box moved to match. The front edge at the windshield did not move: 5 to 7 mm under the glass, defrost strip 2 mm.
- glove_box and dash_lower_end_outer reach 13 mm lower at the door side (two photos).
- switch_row (30 Dec): lighter cap moved 3.6 mm to the middle of its hole in the interior's shifter_surround, collar added (sized from that hole).
- airbag_lid_frame: lip all round behind the gap, so nothing shows through.
- Load together with interior draft 12 or later (its gauges, dials, radio and console are turned the same way, the wheel 5 degrees).
- STEP solids made of flat facets: dash_body, passenger_cover, driver_cover, window_duct_right, side_duct_left, airbag_lid_frame, cover_flange, cover_brackets, spring_nuts, dash_screw_cap.
- Scripts and data: `source/draft62/` (turn.py, end8.py, lip7.py; bao.py and bayaw.py solve the cameras).
- **Still open**: fore-aft place of the ends (1 cm); lower edge of the light switch plate (6 mm); steering wheel angle (2 degrees); height of the heater dials; dials of the owner's own gauges (no photo); climate lever (hidden in every photo); grain and gauge wiring not modeled.

## New in draft 6 and 6.1: matched to the photos from their own cameras
Twelve photo cameras were solved (three close-ups of the switches, heater panel and stripped console; eight photos together from the center stack, gauges, vents and seams, plus the driver's-seat photo the owner sent on 29 December), then the whole view was overlaid. Shapes that disagreed were redrawn. 152 parts.
- (6.1 said the two ends are not mirror images. That was wrong, see 6.2.)
- Moved in the car: dash +26 mm in Y and -4 mm in Z with the console; steering wheel and column +12, -16, -30 mm (X, Y, Z). Load with interior draft 12 or later.
- Redrawn in 6: shell and covers, hood round the gauges, gauge cluster, all vents, light switch, glove box set, lower end pieces, heater control panel, center gauge bodies, switches and their housings. gauge_backing is gone.
- **Redrawn in 6.1**: raised passenger pad (its edge was 10 to 15 mm too low), airbag lid and frame (346 square cm, was 517; its upper edge was about 70 mm too far forward), right window outlet and duct (about 13 mm too low), and the seam, now at the foot of the raised pad with a lip behind it.
- Fit to the photos: about 4 mm on the pad, 1 to 4 mm at the center stack.
- Overlaps: none new above 1 cubic cm. radio_blank_cover and the radio knob overlap because only one of the two is fitted.
- **STEP and STL differ a little.** dash_body, passenger_cover and window_duct_right are STEP solids made of flat facets (within 0.05 to 0.12 mm of the STL), since the smooth version could not be joined. The CAD checker marks window_outlet_right as not valid, though its volume matches the STL. airbag_lid_frame is slightly narrower in STEP than in STL.
- The airbag lid is a visual shape only, never a real airbag cover.
- Scripts: `source/draft6/` (cameras and traced points in `data/`; run62.py makes the pad, lidA.py and lidB.py the lid, ovl.py and sheets6.py the overlays, csv6.py the table).

## New in draft 5.6: the gauge cluster, from two photos of a loose one
The owner's photos show another Z3's cluster, front and back. `cluster-photo-parts.md` lists every part in them with BMW numbers.
- Redrawn: cluster_bulb_holders (19, was 27), cluster_coding_plug. **Removed: cluster_plug_sockets**, now three parts: cluster_plug_white, _blue, _black.
- New: cluster_back_cover, _circuit_board, _contacts, _plug_pins, _coding_label, _back_screws, _reset_knob, _reset_collar, _screws.
- Changed: instrument_cluster (screw ears, tabs, ribbed strap), instrument_tunnel (pockets and lugs for the ears), cluster_lens (hole for the knob; it cut into the dials before).
- The dials stay the M Coupe's. The digital clock in the third photo is not modeled: the owner's car has the analog one.
- center_gauge_bodies and _bulb_holders are now marked approximate: the BMW photo they followed (R62 0028) shows the digital clock.
- Checked against the dash: no overlap above 2 cubic mm, except the screws' bite in their lugs.
- Scripts: source/cluster_back.py, then source/cluster_ears.py.

## New in draft 5.5: the glove box fits
The lid was too wide at the console side, too upright, and nothing carried its hinge pins. The set is now drawn as one (`source/gbox.py`), with edges from a straight-on cabin photo of a 1999 M Coupe (listing 99, link only) lined up with the airbag lid, the side vent and the cover's lower edge. About 1 cm.
- **These seven were interior parts and keep their names**: glove_box, glove_box_handle, glove_box_lock, dash_lower_end, dash_lower_end_button, dash_lower_end_outer, dash_lower_closing. The files here replace the interior's.
- glove_box: X -571 to -243 (was -554 to -184), the face leans forward about 45 degrees, tray and two hinge eyes behind it.
- New: glove_box_frame (strip behind the lid's upper edge, plates that carry the hinge), glove_box_screws, dash_cover_corner (the corner of the dash cover that comes down beside the console; one piece with passenger_cover on the car).
- Redrawn and moved: pins, rubber stops, catch, cover (now over the back of the handle, as in BMW's photo R51 0739).
- Moved with it: dash_lower_trim_right (now under the closing panel; it stuck out behind the lid), dash_small_cover.
- The round button on the inner end piece is a screw cap: BMW's photo R51 0740 shows a screw there. dash_trim_screw_caps therefore has one cap left, at the knee panel.
- Checked: closed, nothing overlaps by more than 2 cubic mm except the thin seats of the stops. Turned about its hinge, the lid opens 30 degrees freely (apart from a light touch on relay_bracket near 8 degrees); by 45 degrees the tray touches support_bracket_right, whose shape is a guess.
- Estimates: tray depth, frame, eyes, pins, catch.

## New in draft 5.4
The engine bay's draft 4.2 moved its blower 20 mm to the car's right and 6 mm back. The heater box's fan opening follows it.
- Changed: heater_housing, evaporator_core, evaporator_lines, evaporator_sensor with its grommet and cable, flap_motor and lever, heater_flap_levers, heater_cable_footwell, ac_control_unit with its tray, sensor_plug_clip.
- New: steering_column_body_holder (41117042136), the arm from the firewall to the steering column bracket. Its shape is a guess.
- relay_blue is now the crash alarm relay (61358364691) and relay_grey the hazard relay (61361388547). Place and color are still guesses.
- No overlap with the engine bay's blower or wiper motor.

## New in draft 5.3: what BMW's parts list still had and the model did not
50 new parts, all behind or under the dash. Shapes follow BMW's repair manual photos where one exists (picture numbers in the `source` column; workshop-manuals.com, links only). **Sizes come from the space and the parts they touch, so they can be off by a few centimeters.**
- **Heater**: core with cover, gasket and screws; evaporator core; expansion valve with rings, screws and pipes; temperature sensor with grommet, cable and plug; control unit and tray; fresh air flap motor and lever; flap levers; three control cables and a clamp; condensation hoses.
- **Behind the center panel**: heater control base plate, cable drums, blower switch, micro switch, bulb; bodies and bulb sockets of the clock, temperature gauge and voltmeter.
- **Behind the instruments**: 27 bulb holders, three plug sockets, coding plug; light switch body.
- **Structure**: support tube, side brackets, center leg, steering column holder, bolts; airbag box with brackets (outer shape only, nothing inside, never a real airbag part).
- **Behind the glove box**: relay bracket, five relay carriers, five relays. **Which relays sit there, their colors and the bracket are guesses.**
- **Clutch switches** on the pedal bracket.
- Changed: heater_housing reaches forward under the fans and has the opening for the core; heater_pipes start at the core; evaporator_pipes start at the valve.
- **Removed: blower_housing, blower_straps, blower_wheels, blower_motor.** The engine bay's blower-* parts take their place (theirs are in engine bay axes: Z minus 10 for the car).
- Guesses without a photo: cables, levers, clamp, side brackets, center leg, column holder, condensation hoses. Marked `approximate`.
- Touching on purpose: the three cables pass through the front wall of the interior's console_body (0.1 cubic cm each; the real console should be open there), center leg bolts and condensation hoses go through the tunnel carpet (0.25 and 0.6 cubic cm each).
- Left out for now: generic screws, cable ties, wiring and plug housings. The clock's face and the heater knobs are in the interior set.
- The evaporator's tubes are drawn square inside the fin pack, where nothing shows them, to keep the mesh small.

## New in draft 5
**Shapes cleaned up, checked against the bare-dash photo and the listing photos from their own cameras.** Edges that had wobbled are drawn as molded shapes: straight or gently bowed sides, real corner radii.
- Redrawn: passenger_cover (one fair skin, no step under the airbag lid), driver_cover (dents beside the center vent taken out), airbag_lid, window outlets, side vent openings, all three vents (six taller slots, a shut-off flap behind them), center_duct (now ends on the heater box).
- light_switch is now two parts: the knob, and switch_panel_left (BMW 51458398844), the panel it sits in.
- The center opening stays 211 mm. It looked wider in one photo only because the pad's edge is nearer to that camera.
**The master's stand-ins are replaced.** The `replaces` column in parts.csv names each one.
- From BMW's repair manual photos (R64 0189 to 0211, workshop-manuals.com, group 64 11; links only): the blower (since draft 5.3 in the engine bay set), heater_housing, heater_pipes, evaporator_pipes, evaporator_cover. The shapes follow the photos. The sizes are fitted to the space behind the dash, so they can be several centimeters off.
- Estimates, no photo found: aim_control_cover, fog_switch_cover, cluster_lens, dash_lower_trim_right, pedal_area_trim, panel_turn_locks and inserts, glove box buffers, catch, cover and pins, radio_frame, radio_support_pin, radio_blank_cover (for a car without a radio, starts off), dash_trim_screw_caps, dash_small_cover. Marked `approximate`.
- dash_small_cover (51168104346): where it sits is unknown. It showed on the smooth face of the passenger cover, where no photo has it, so it is parked out of sight under the passenger side.
- radio_frame fits round the interior's radio block as it was on 2026-12-28.
- The interior's dash_lower_closing is notched round the heater box from interior draft 8.2.
- Draft 5.1: the pipes now follow the engine bay model. Air conditioning, from the owner's engine bay scan (about 10 mm): X -287 Z 599 (16 mm) and X -312 Z 612 (11 mm), ending at Y 560. Heater, from close photos of a like car's valve (about 15 mm): X 222 Z 596 and X 205 Z 580 (16 mm), ending at Y 535. They cross the firewall sheet until the engine bay's next files add the openings.
- Still approximate from before: airbag_lid_frame, cover_flange, instrument_plate. No photo shows them.

## New in draft 5.2
Refitted to the master's windshield of 28 December, 10:50 UTC. The front edge of the dash moved back: 18 mm at the center, up to about 60 mm at X 410, almost nothing at the ends. The height of the dash top stayed.
- Changed: dash_body, driver_cover, passenger_cover, cover_flange, the three defrost strips, dash_screw_cap, front_panel, airbag_lid, airbag_lid_frame, window outlets and their ducts, cover_brackets, aim_control_cover. The strips are narrower (36 mm at the center, 12 mm at the ends) and roll down at about the slope of the glass.
- Air under the glass, square to it: 3.4 mm at the covers' outer corners, 4.7 to 7.1 mm elsewhere. The covers' outer corners are cut back from the hood and the pillar.
- In the bare-dash photo the front edge now sits about 1 cm lower than the real one, so the defrost strip is hidden there. Either the glass or the dash is off by about that much.
- The master's door_seal runs 0.5 to 1.2 cubic cm into the ends of the dash (side vents, ducts, window outlets).

## New in draft 4
From photos of two 1999 M Coupes for sale, sent by the owner: bringatrailer.com/listing/1999-bmw-m-coupe-99 (US car: gallery photos 53, 54, 60) and .../1999-bmw-m-coupe-97 (Canadian car: 90, 91, 92, 94, 99, 110). **These are other people's cars, not the owner's.**
- Rebuilt: instrument_cluster, cluster_face (dark grey, not silver), cluster_markings (mph dial with inner km/h ring), light_switch, airbag_lid (SRS AIRBAG pressed in as outlines), center_vent, side_vent_left, side_vent_right (rounded slots, scalloped wheel).
- New: cluster_rings, cluster_needles, cluster_blue_marks, light_switch_rim, light_switch_symbols, vent_marks.
- Moved: two spring_nuts, from in front of the gauges to behind them. Two cover_brackets moved about 10 cm toward the middle, because they poked out beside the window outlets.
- The odometer display is left blank.
- The right-hand-drive video the owner sent (youtu.be/l4TKlqxnA2A, 7:31) was used as a look only: same layout, mirrored. Nothing was measured from it.

## New in draft 3
The back of the dash and the gauges now follow BMW's repair manual photos (R51 0716 to 0730, R62 0020; workshop-manuals.com, M Coupe S52, group 51 45 and 62 21).
- Rebuilt: center_duct, side_duct_left, side_duct_right, instrument_cluster. side_vent_left and side_vent_right have a round neck at the back.
- New: center_vent_seal, side_vent_seal, window_duct_left, window_duct_right, cover_brackets, front_panel, cluster_face, cluster_markings.
- Removed: vent_bracket (it was a guess).
- The other parts keep their draft 2 shape and place. `preview-underside.png` shows the back, ducts colored for clarity.

## New in draft 2
- Every part moved: 3 mm rearward, 5.5 mm up, so the center vent meets the panel around the radio as in the owner's scan of the center stack (enlarged 3.5 %, as the interior model did against the printed console lid).
- Center vent: stepped lower lip, "0" mark and wheel width from that scan. Hidden side flanges.
- Covers: gauge rim and hood step, shoulder bands, rims around the window outlets, pocket frames, groove around the airbag lid, AIRBAG lettering. Main pad: thin front lip and stepped rail.
- New parts: gauge_backing, clip_sockets, first ducts and cluster.

## Where it comes from
- Pad, covers, airbag lid, strips, outlets, clips, backing, bracket: one photo of a bare Z3 dash (not the owner's).
- Vents: listing photos and the owner's photo of loose parts. Center vent's lower edge and the position: the owner's center stack scan.
- Ducts, felt rings, brackets, front panel: BMW's repair manual photos, sizes scaled from the dash width, about 1 to 2 cm. The loose ribbed duct in the owner's photo is the one to the window outlet.
- Gauges, light switch, lettering: listing photos. No ruler in them, so sizes come from the opening they sit in.

## Still guessed
Sizes of the heater, everything listed as an estimate under draft 5, wall thicknesses, how far the ducts sit below the pad, how deep the gauges sit. The rev counter follows the Canadian car. Its "coupe" script is left off, because the steering wheel hides that spot in the US car's photo.

## Accuracy
- Width 1364 mm. The body allows about 1367. The opening between the covers is 211 mm at its front edge; the panel around the radio is about 218 to 220 mm wide.
- Shapes facing the photo's camera: roughly 1 cm. Position: about 1 cm.
- Gaps: see draft 5.2. No overlap with the body panels.
- clip_legs and clip_sockets touch the interior's gauge_panel, radio and console_body (under 1 cubic cm each).
- Inside the dash, hidden flanges and clips overlap by up to 2.7 mm (largest: side vent into its cover, 3 cubic cm).

## For neighbouring parts
- Steering column, estimate: passes the cut-out under the instruments near X 325, Y 1098, Z 746. Its tube just touches the driver's cover.

The airbag lid is a visual model. Do not use it as a real airbag cover.
