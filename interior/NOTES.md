# Design notes

Written while the parts were drawn, newest first. Folders and pictures named here that are not in this repository hold other people's photos and are not shared.

435 parts in the master model's shared axes (mm, zero on the ground at the centerline under the front axle, +Y rearward, +Z up, +X the car's left). Everything in the cabin except the dashboard and the parts in ../trim-parts. The detail column in `parts.csv` says for every part what was measured, how well, and what is an estimate.


- `parts.csv`: name, title, area, side, color, material, detailed or approximate, source, option, what it replaces. "left with a mirrored right" means one file, mirrored across X = 0.
- `cad/stl/`, `cad/step/`: one closed mesh (earlier drafts under 20,000 triangles; the draft 13 parts are finer) and one solid per part, same names.
- Print files: only ../printable-releases has them. The older STL drafts are in `old/draft-12-replaced/print/`; the diagnostic socket cover stood upright for printing is `draft13/stl/obd_cover_upright.stl`.
- `source/`: build123d scripts of the earlier drafts; those of the new console are in `draft13/source/`.

## How sure the sizes are

- **Center console** (draft 13): photographed and scanned on the bench and in the car. Outlines 1 to 2 mm, front walls and rear opening about 3 mm, screws and small parts 0.5 to 1 mm where a photo shows them. Wall thickness from the scan.
- **Where the console sits in the car**: about 3 mm along the car and across it, its turn toward the driver 3.5 degrees, give or take 1.
- **Seats**: cushion inner side about 3 mm where scanned, backs and place about 1 cm. **Steering wheel**: place about 1 cm.
- **Belt pillars and padded side trim**: from two photos of the cargo area, about 2 cm. On the driver's side the belt guide is really set about 4 cm higher than modeled.
- **Sun visors, fuel pump cover**: from photos of the loose parts, about 10%.
- **Door trim** (draft 11): outlines from a fitted straight-on photo, 5 to 8 mm; depths about 1 cm. **Footwell side trim and woofer**: from photos of the BMW part, 1 to 1.5 cm.
- **Tunnel carpet** (draft 11.2): flanks measured in the owner's two console scans, 2 mm from Y 1000 to 1340; mirrored to the driver's side; ahead of Y 960 an extension. **Floor carpets, seat frames**: follow the floor pan in ../underbody, 1 to 2 cm.
- **Fuel pump cover and ring**: laid flat over the right half of the tank, an estimate agreed with the underbody model.
- **Shift knob**: from five photos on the sizing sheet, outlines within 0.5 mm; collar height, socket diameter and depth, and notches as the owner measured them. The floor beside the crossbar and the lever's slot come from the scan of 27 December, about 1 to 2 mm.
- **Steering wheel**: traced from a straight-on photo, scaled to its 375 mm rim, about 3 mm. **Stalks, ignition lock**: about 3 mm in size, 1 to 1.5 cm in place. **Pedals, foot rest, mats, net, knee panel, glove box, mirror, grab handle, rear speakers**: shape from photos, size from the parts beside them, 1 to 3 cm in place. **Column, pedal box, seat frames and rails** (draft 8): shape from BMW's repair manual pictures, size from the parts they meet, 1 to 2 cm.

## New in draft 13: the center console redrawn from the console on the bench
the owner took the console out on 31 December 2026. Nine photos (1009 to 1016, 0985) got their own solved cameras, the scan of the console upside down gave the wall thickness, the scan from above the place in the car. Every outline is drawn with true lines and arcs and laid back over the photos. The new parts, their sources and the corrections are described one by one in `draft13/README.md`; `draft13/parts.csv` and `draft13/wiring.csv` list them.

**What was wrong before**: the shell with both sides is one molded piece (was three), about 100 deep at the handbrake (was 63). One long tray lies under the lid and the cup holder (was two boxes). The rear end rises behind the tray (was falling). Storage box, both cup holders and the coin dish are one piece. The hazard switch has no frame. Both lids turn on rubber rings, not on springs. `console_rear_cover` and `console_rear_switch_panel` were guesses and are gone.

**New**: both knee bolsters with carrier, foam, leather, seams, steel brackets and screws; the strap across the front; back of the gauges with lamps and contacts; the warning chime; the diagnostic socket; cigarette lighter with its light ring; the handbrake with its two cables, nuts, base and axle; the lever's rubber boots; 14 plugs with 62 wires in their real colors; 38 screws and seven spring clips; the coin holder in the door pocket; the cargo side flap and the tie-down eyes.

**Moved or cut to fit the new console** (`source` in draft13: `fit13.py`, `column13.py`):
- `turn_signal_stalk`, `wiper_stalk`, `cruise_control_stalk`, their switches and carrier moved by (1.6, 18.9, 6.4) and the ignition lock with its housing by (2.4, 29, 9) into the new column covers of ../trim-parts. The wiper stalk's paddle agrees with photo 1007 within about 3.
- `knee_panel` has the opening for the new gauge panel; `radio`, `radio_display` and `radio_knob` sit in that panel.
- `tunnel_carpet`, `bulkhead_carpet_center`, `floor_carpet`, `floor_carpet_right`: cut where the console's walls stand. `footwell_net` and its frame 9 toward the right. `audio_wiring` runs beside the console.
- The rear storage box and its panels (11 parts, `trim_...`) stand 21 further to the rear: the console's rear end is longer than drawn before.
- `quarter_trim`: the lower rib is lower, so that the cargo cover clears it.

**Gone to the dashboard's own folder** (../dashboard/draft-8): glove box with handle and lock, the lower dash end, the heater levers, the airbag, general and wiper control units.

**Overlaps that are left** (mm3): cruise stalk in the lower column cover 120, ignition lock 239 and ignition switch 702 in the covers (the lock's exact place is not settled); coin holder in the door panel 2913 (the panel's pocket is about 9 too shallow); `trim_storage_box_cover` in the floor carpets 78 each side; net frame in the right floor carpet 160; storage insert and seat backrest 142; net wires and strap 69. The carpet is pressed by the console's lower edge on purpose.

**Estimated or not seen**: the steel bracket on the driver's side, the depth of the cup holders, the length of the screws, how the insert is fastened under the carpet, the handbrake's teeth and pawl, the foam under the shifter trim.

The parts of draft 12 that were replaced are in `old/draft-12-replaced/`.

## New in draft 12.1: the shift knob's socket is 48 deep
Changed files: `shift_knob`, `shift_lever` (stl and step), nothing else. Outside shape and places are the same.
- **the owner measured the inside of the knob: 48 deep.** Read as the distance from the opening up to the crossbar in the socket. The bar was 7 too deep before (55.3).
- Why the bar and not the floor: the bare lever in the owner's scan of 27 December ends in a fork, tip 59 above the collar's lower edge, slot floor at about 50, slot about 4 wide and turned 11 degrees. A flat floor at 48 would leave the knob standing 11 proud, but the scan with the knob on shows the collar from 0 to 15 and the top at 78, as modeled. The photo from below agrees: with the bar at 48, bar 2.65 wide and turned 15 degrees, bore 13.8 across with the floor at 59 (12.5 with the floor at 48, too tight for the lever); lines fit within 0.1 (`source/overlay/knob_socket_fit.py`).
- **Knob**: crossbar face at 48.0, bore 13.8, floor beside the bar at 59.8 (worked out, not measured), at least 8 of body left under the cap's pocket.
- **Lever**: forked tip with a slot 3.6 wide and 11.5 deep (was 3.2 by 3.1); its groove is now shallow (11 across, Z 42 to 45 along the lever), as the scan shows. No overlap between knob and lever.

## New in draft 12: every photo and the owner's scan laid over the model, the owner's own shift knob
Each reference photo got its own solved camera, and the whole view of the model was drawn over it. Every mismatch is a row in `../overlay-check/views/interior.csv` (63 rows: photo, camera error, size, proportions, finish, what the size was worked out from, what the scans say, fixed or open). The cameras are in `source/overlay/`. The photos are not the owner's car; they stay out of this folder's public copy.

**Shift knob (the owner: "this is my knob")**: redrawn from the owner's five photos on the sizing sheet, solved together (outlines within 0.4). Head 54 deep x 47 wide, 77 high with the collar; leather body with two seams 45 degrees either side of the front, satin collar 15 high (the owner), gloss black domed cap 30.6 x 34.4 with R at the upper left, amber ring, four black grips. the owner's 14 between the grips and 2.4 notches both agree with the photos (14.2, and 2.0 to 2.4). the owner's scan of the knob confirms the height but reads the head 3 to 4 slimmer, because dark leather scans badly; the photos were used. Estimated: depth of the notches. (Socket and lever tip: see draft 12.1.) The lever's tip was thinned to 13.96 for the 14 socket.

**From the scan of the driver's footwell and open door, 29 December, the owner's own car** (alignment in `source/overlay/scan-2026-12-29-1907.json`, about 1 cm)
- **Door card**: front edge Y 903 (was 893 in 11.5), with 16 of painted steel showing in front of it. The straight-on photo alone had made the whole card 1.5 percent too short: stretched about Y 1820 by 1.0147 (`source/doorstretch.py`, last step of the export), all seven clips land in the holes of ../door-inside 1.9 within 3 (924/554, 936/412, 1324/402, 1476/402, 1620/404, 1793/543, 1844/689), the inner handle frame (Y 1345 to 1448) agrees with the steel's opening, and the strip of steel agrees with a photo (17) and the owner's scan (19). Loudspeaker cover 205 long at Y 1026 to 1231, open mesh over its whole face; loudspeakers, wiring, seams, pull handle, studs, clip brackets and mesh went with it. The black corner in front of it is printed on the glass and belongs to the glass.
- **Pedals**: clutch pad 12 forward and 29 up, brake 25 forward, 24 inboard, 29 up, gas 50 forward and 51 inboard; foot rest redrawn. Arms follow.
- **Sill**: two steps, ridge at Z 359 and the M strip on a step at Z 290, `coupe` script outboard of it; inner trim strip and carpet follow.
- **Footwell**: side trim 320 long, 31 further rearward, a right one of its own; hood release as in the scan with its screw; woofer 48 rearward. Mats end where the owner's does, with light binding, turn locks, no M mark. The passenger carpet now clears the raised floor over the exhaust.
- **Seat rails**: front foot Y 1297 to 1336, rails 462 apart.
- **Trim under the column**: about 100 high and close under the dash; its lower end sat 6 cm too low. Toward the tunnel estimated.

**Steering column**: covers, lock housing and ignition lock 56 further forward along the column, read from a photo taken on the passenger seat, about 5. Lock face at 240/1150/676. The covers are ../trim-parts draft 4.8, redrawn over that photo and loaded unmoved: slots for the faces of the stalk switches, joint 44 below the column, room for lock and tube.

**Moved or resized** (mm, before to after)
- **Center console**: 26 rearward, 4 lower. From the shifter forward the stack is **turned 3.5 degrees toward the driver** about a vertical line at X 0, Y 1191. The console scan says 2.7 to 4.5 degrees on four surfaces, the close-up photo 4.1 plus or minus 3. ../dashboard 6.2 and ../shifter-surround have the same turn.
- **Gauges and heater dials**: ring holes 53.3 (was 50.7), 65.2 apart; marks, needles, hubs and symbols redrawn; clear glasses added.
- **Steering wheel**: center 350/1292/778, that is 28 further left, 18 forward, 28 lower; tilted 23 degrees, turned 5 degrees with the column. Emblem to M badge 136 (was 123.5). Column, stalks, lock and covers follow. Spoke inserts #55585C, as in both photos.
- **Pedals**: clutch 35 left and 46 forward, brake 59 forward, gas 41 forward and 184 tall (was 164). Foot rest 83 forward.
- **Seats**: cushion 503 x 501 x 197 (was 442 x 466 x 127), backrest 529 x 450 x 770 (was 470 x 357 x 653), center X 354. They stand 38 forward of their rearmost place, clear of the sloped wall. Rails 472 apart over all (was 332). Power switch 24 x 51 x 30 with its body, clip and symbols; height motor, lever and shafts are new.
- **Belts**: over the guide and behind the seat; buckle, stalk, tensioner and lap anchor moved with it.
- **Floor**: carpets follow the tunnel and the rear wall, which slopes 33 degrees; driver's mat 374 x 532 (was 348 x 639), runs up under the pedals. Footwell side trim 354 long (was 426), 60 forward. Fuel pump cover moved with the wall.
- **Storage net**: two bent rods with eyes, elastic along the top, knotted at both ends, lying on the tunnel. It was a straight wire frame.
- **Sill cover**: one angled plate 848 x 121 (was 1078 x 67) with clips and foam, the coupe lettering kept.
- **Doors**: back of the card (studs, clip brackets, glue dots, mesh), pull handle with core, foam, insert, screws and staples in stitched leather, mirror switch 48 x 48 x 38 (was 23 x 41 x 31), clips within 5 of the holes, one clip only with side airbag.
- **Cargo area** (new here): floor carpet, molded side carpets, tie-down eyes in cups, tool flap with knobs and label, padded side trim with the pocket for the cover case, luggage net (option, off). The pocket has room for the rebuilt end covers (cargo-cover-case 5.3) and an edge their tab hooks onto. Read from one photo of a silver car, camera within 3 to 5 mm; the owner's own measured tie-down points agree within 5.

**Switches**: `rear storage box` also covers the cargo carpets, because the trim is out of the owner's car. `luggage net` is off. The seat occupancy mat, alarm and door bracket stay as they were.

**Gone**: belt_lap_webbing (part of seat_belt_webbing), floor_mat_m_* (the owner's mats have no M mark).

**From ../dashboard 6.2**: glove box set, lower dash ends, closing panel (`source/fromdash.py`).

**Overlaps left**, cc: seat back / raised luggage net 2.0 a side (soft, option), side carpet / rear strut brace 1.6 (brace is the car model's), console body / dash_cover_corner 1.4 before dashboard 6.2 and 0.9 with its clip sockets now, console lid / storage box rim 1.2 (as before), seat back / floor pan 0.95, grab handle foot / card 1.2, console body / diagnostic socket 0.7, others under 0.7. Parts that sit inside others on purpose (heating mats, seat frames, armrest option) are not listed.

**Still open**: cupholder lid reads 77 to 78 x 160 in one photo, the model has 84 x 174; slot at the console's rear end; shifter boot folds; horn marks; seat rib lines up to 15 off at the edges; map pocket opening taller in the photo; inner handle frame 1 to 2 cm deeper in the photo; course of the speaker wires; pull handle's foot ends about 1 cm short in one photo; lettering in the handle not readable; that the roadster's sill plate fits a coupe is likely, not proven; four listing photos without a solved camera; the sill cover's upturned rear end crosses the shut door's lower rear corner by 0.6 cc (Y 1760 to 1809, Z 300 to 390); the pull handle's lug hole (1264/685) and the nut in the door (1281/672) are 21 apart; the carpets don't follow the new step at the tunnel's foot under the seat rails (../underbody, 30 December).

## New in draft 11.5: the door cards at the right depth
The cards of 11.4 stood upright with their flat face at X 668. BMW gives a front hip room of 54.1 in and a shoulder room of 51.7 in for the 1999 Z3 and M Coupe (truedelta.com, carspecs.us), so the trim should be 687 mm from the centerline low down and 657 mm at the upper roll. The door cards left 1336 and 1293 mm where BMW gives 1374 and 1313.
- **Agreed with ../door-inside (draft 1.4) and ../m-coupe-master**: the door steel's raised face lies at X = 691 - 0.054 x (Z - 400), easing 12 mm further inboard between Y 1700 and 1890. **The card's flat face is 10 mm inboard of it: X = 681 - 0.054 x (Z - 400).** This is the middle between BMW's widths (700 instead of 691) and what the photos prefer (675 to 683), plus or minus about 1 cm. If the width between the doors is ever measured, change `X0` in doorfield.py, `OUTB` in the door model's geo.py, and export both again.
- Hip room in the model is now about 1356 mm, shoulder room about 1290.
- **Everything on the card moved and leans with it**: panel, inserts, molding, roll, handles, cover, clips, pocket, loudspeakers, wiring branches. The scripts work in the card's own upright frame; `CAR()` in doorbase.py tilts the finished parts into the car.
- **Card flatter at the back** (rim 9 mm, was 22), map pocket 8 mm shallower, so they end in front of the steel. The upper roll overhangs the card by 15 mm (was 21).
- **Places along the car**: camera solved again from five photos (`source/door-five-photos/`): left and right door of a yellow 1999 M Coupe, a close-up of a black one, a bare black Z3 door, a bare yellow M Coupe door. The handle frame is at Y 1347 to 1450, Z 616 to 688, within 5 mm of 11.4. The hole for it in the steel of ../door-inside 1.4 was placed from an earlier solve (Z 623 to 695), so it sits about 7 mm high; it is hidden behind the card and nothing touches. The black door's handle was left out: it hangs loose without its card.
- door_corner_cap is thinner and further inboard, clear of the body's door seal.
- Overlaps left, cc: roll/sealing bead 0.98 and card/sealing bead 0.54 (soft butyl), roll/end of the dash cover 0.64, wiring/insulation sheet 0.60 (foam), card/airbag brackets 0.33, others under 0.3. The master's side airbag case has to lean with the card: its cabin side at X = 690 - 0.054 x (Z - 400).

## New in draft 11.4: clips on the door's holes, seat heating on
- **Door card clips**: Y/Z 924/554, 937/412, 1324/402, 1477/402, 1620/404, 1792/540, 1849/699, the same places as the holes in ../door-inside draft 1.2. They are the middle of two sources: BMW's picture R51 1743 laid over the card, and the holes in the photo of the bare door, up to 18 mm apart in height. BMW's picture is not tilted. The tops of the three drain pockets, visible in both door photos, show that the two photos' cameras differ by 7 to 12 mm in height (`source/door-height-check.py`); nothing shows which is right. Expect the clips to be within 1 cm of the real ones.
- Clips and door steel no longer overlap.
- **Seat heating mats** are switched on: the console scan of 27 December shows the buttons for both seats. Their shape stays approximate.
- Only door_panel_main and door_panel_clips changed shape.

## New in draft 11.3: the door cards, checked against the bare door
The door model (../door-inside) found from a photo of a bare Z3 door that the inside handle and the card sat too far forward. Checked here again, independently: three photos of M Coupe doors (both doors of a yellow 1999 car, a close-up of a black one) were solved together on the door's outline and the marks in its steel. The handle was left free to move, and it came out at Y 1340 to 1447, within 1 mm of the door model's 1339 to 1447.
- **Inside handle and frame**: 45 mm further rearward. **The card's front half** 35 to 55 mm further rearward, front edge at Y 883 to 913. **Its rear edge was right and stays**, so the card is about 4 cm shorter than in draft 11, not moved as a whole. (Solved again with five photos in 11.5.)
- Second check: BMW's picture of the back of the panel (R51 1743, link in the list of sources) laid over the new outline fits within 3 to 8 mm.
- **Clips**: seven, not six, on the places in that picture (moved in 11.4). Y/Z: 922/553, 938/410, 1328/393, 1482/395, 1624/396, 1791/533, 1849/690. The two in front meet the holes in the bare door within 7 mm.
- **Loudspeaker cover** redrawn from the photos: 215 x 85 mm. The older outline came from a slanted photo of the loose part and was 12% too short. Back side approximate.
- **Upper roll**: front corner follows the photo. Midrange, tweeter, carrier and window triangle moved with it.
- **Map pocket box** no longer cuts into the sealing bead of the door.
- **Door wiring**: only the branches the M panel needs (two loudspeakers, mirror adjuster, side airbag). They leave ../door-inside's door_loom and lie in the steel's pressings. **door_wiring_boot is gone**, ../door-inside's door_loom_boot replaces it.
- Load it with ../door-inside. Overlaps left, cc: upper roll/door seal 0.99 (soft rubber), wiring/insulation sheet 0.45 (foam), clips/door steel 0.26 (goes when the holes are in), wiring/door_loom 0.18 where they join, others under 0.2.

## New in draft 11.2: the real tunnel, the console's front corner, the glove box
The car model showed the tunnel carpet stepping down in flat strips.
- **Tunnel carpet** (`source/tunnel3.py`): both console scans of 27 December show the carpet beside the console, passenger side. 796 points on it, box and net hook left out, fit one smooth surface within 2 mm (rms). The flanks slope and the tunnel narrows evenly toward the rear; the old carpet followed upright walls up to 5 cm too wide. Between Y 1200 and 1300 it also sat 37 mm too high. `source/tunnel-sections.csv` has the steel's half widths (7 mm inside the carpet) for the floor pan.
- **Load the three carpets together with the underbody's floor_pan of 28 December, 23:59 UTC or later.** An older pan sticks through them. With the new one nothing shows through (4000 sight lines from above). Both floor carpets are clear of it. The pan's top corners still sit inside the tunnel carpet's thickness, about 72 cc along Y 612 to 1207 and 1327 to 1394; the underbody model has the measured corner radius for its next draft.
- **Floor carpets** meet the new tunnel. The raised place over the outer front pipe, passenger side, follows the new floor pan and slopes away by Y 1100: the scan shows a flat floor from Y 1120 back.
- **Console sides**: seam above the diagnostic socket, top front corner, both screws and the lower edge corrected from a listing photo of a 1999 M Coupe (link only), camera matched on the socket cover, whose place comes from the scan. The corner was 12 mm too low, the front screws up to 3 cm off. The lower edge is as in the scan behind Y 1130. Changed: console_body, console_side_panel, console_side_panel_right, console_side_panel_caps.
- **Door grab handle**: the switch end is a hollow shell, as in the owner's photo of a broken handle. The repair bracket (../door-handle-bracket) still does not fit in it: its size rests on an assumed 8 mm screw head and was never measured.
- **Seven parts now belong to ../dashboard** (draft 5.5) and are only copied here: glove_box, glove_box_handle, glove_box_lock, dash_lower_end, dash_lower_end_button, dash_lower_end_outer, dash_lower_closing. Do not rebuild them from wraps.py; `source/fromdash.py` copies them.
- Checked: all solids valid, all meshes closed. The console sides, caps and the new glove box parts touch nothing. The tunnel carpet has holes for the dash's two drain hoses and two support bolts. Left: tunnel_carpet with the floor carpets 0.2 and 0.3 cc, handbrake_base pressed 2 mm into the tunnel carpet 1.4 cc.

## New in draft 11.1: the OBD cover and the console's sides

**No phone connection.** `phone_connection_cover` is gone. BMW lists number 09 of the console drawing as "Cover f carb connection" (51162497214 black, 51168412639 beige). CARB is the California Air Resources Board, whose rules brought in the diagnostic socket: it is the OBD cover. The "phone" was a misreading.

**OBD cover** (`source/obdgeom.py`): the owner's console scan of 27 December shows it hanging open on its strap, back side up, with an adapter plugged into the socket. Measured there (scan times 1.035), about 1.5 mm:
- `obd_cover`: 80.6 x 57.6 mm, corner radius 4.5. On the back two hooks on the rear long side, two spring catches on the front long side, three ribs, a fence behind the finger scoop. Scoop, rounded edges and raised letters from BMW's photos of the part. The first draft was 74 x 96 and slanted.
- Opening: 65.3 x 43.5 mm, two notches in its rear edge. The cover goes in with the hooks through the notches, 5 mm above its final place, then slides down.
- `obd_cover_strap`, `obd_socket` (new, approximate).
- Guesses to measure before printing: thickness of the plastic at the opening (2.6 mm assumed, up to 2.9 fits), thickness of the cover (3.8 mm), the exact shape of the catches (our own).
- `print/obd_cover-11.1.stl`: stands on its upper short end, 45 degree bevel there, all overhangs 45 degrees or steeper except the rounded corners and the 0.5 mm letters. No supports, about 20 g of ASA solid. It stands on a strip of 72 mm2, so it needs a brim. Checked on the computer only: the hooks pass the notches, only the catches have to bend, nothing else touches.

**Console sides** (`source/consoleside.py`): the same scan shows the sides flaring outward by 17 degrees ahead of the gauges, up to 20 mm wider than drafts 1 to 11 at the cover. The leather ends at a seam; ahead of and below it lies a plastic side.
- `console_body`: new leather sides ahead of Y 1300, no closed front box any more. `console_side_panel` (driver's side, with four vent slots) and `console_side_panel_right` (with the opening) are now two different parts; on the car they are one piece with the console (51162496668). Seam and surface about 2 mm, front end and screws about 1.5 cm (BMW's drawing).
- `console_vent_grille` sits over the slots, `console_side_panel_caps` on the two screws, `console_stiffeners` follow the leather's edge as in BMW's drawing.
- `dash_lower_end`, `dash_lower_end_button`, `dash_lower_closing`, `knee_panel` end at the wider console.
- Open: in the photo of listing 99 the end piece beside the glove box is about 75 mm wide, here about 35 are left; the glove box probably has to move outward by about 4 cm.

Pictures (links only): [BMW's photo of the cover](https://www.bmwpartsdeal.com/parts/bmw-cover_for_carb_connection-51168412639.html), [drawing of the console](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/vehicle_trim/storing_partition.html), [in a 1999 M Coupe](https://bringatrailer.com/wp-content/uploads/2026/10/IMG_8945-scaled-b124adc91a812895bf0319b6e31e05fc.jpg)

## New in draft 11: door cards and footwell redrawn from photos
the owner: "fix the door cards by analyzing photos and all other resources that we have. the speakers are in the footwell for instance, the pocket, the handles (use the normal handles, not my weird ones), etc. etc. really reexamine the whole footwell."

How: a camera was fitted to a straight-on photo of the driver's door (known points: door skin, seam, hinges, BMW's photo of the loose panel), then every outline was read in that photo and laid on the door of the car model. Check: the handle bezel and the airbag tag land within 1 cm of their old measured places; the loudspeaker cover from the owner's loose part fits its place.

**Door card** (`source/doorfield.py`, `doorbase.py`, `doors.py`, `doors2.py`, `hf.py`)
- `door_panel_main` is one molded piece with the armrest ledge and the bulge of the map pocket. `door_armrest` and `door_insert_lower` are gone.
- `door_map_pocket` (new): the pocket is at the front of the door, below the leather, with `door_coin_box` in its front end.
- `door_insert_front`, `door_insert_rear`: two leather pads with a seam between them; the front one runs to a point under the molding.
- `door_molding`: thin strip under the upper roll that widens to a wedge at the front (51418398737, 738).
- `door_grab_handle`: curved leather handle that grows into the mirror switch housing (51418401173, 174). `mirror_switch` driver's side, `mirror_switch_cap` passenger's side (51411903734). `door_panel_seam`: its two rows of stitching.
- `door_handle_inner`, `door_handle_bezel`: the stock chrome lever and frame (51228219023, 024).
- `door_corner_cap` (new): rubber cap at the rear upper corner.
- `door_midrange`, `door_midrange_cone` (new), `door_tweeter`, `door_tweeter_dome`: both small speakers sit behind the cover in the upper roll.
- Gone because no photo shows them: `door_speaker_basket`, `door_speaker_cone`, `door_screw_covers`.

**Footwell** (`source/footwell.py`, `pedals.py`)
- `kick_panel` (51438399853, 854): one piece with the slotted loudspeaker grille, the lower end of the windshield post and the front end of the sill. `kick_panel_foam` (new) behind it, `kick_panel_buttons`: one push button (51458116321) with its insert (51711916199).
- `footwell_speaker_basket`, `_cone`, `_ring`, `_screws` (new): the woofer, center at Y 706, Z 455, flange at X 685, rear end at X 729. The body needs a round opening of about 120 mm there.
- `foot_rest`: reaches the floor; seven round ribs, plain lower end. `gas_pedal`: five flat ribs, with `gas_pedal_hinge` (new, its base is a guess). `clutch_pedal_pad`, `brake_pedal_pad`: full diamond pattern with a dimple in each. `throttle_lever` follows the pedal.
- `floor_mat`, `floor_mat_binding`: run up the bend under the pedals, cut out round the gas pedal and the foot rest.

How sure: outlines on the door 5 to 8 mm, depths 1 cm (read from shading and from BMW's side photos). Footwell trim 1 to 1.5 cm, pedals 1.5 cm, all from other 1999 M Coupes, none measured in the owner's car.

Fit: no overlap over 0.5 cc with dash, body, seats or door insides. Left over: the door triangle in the door steel 0.4 cc, the loudspeaker cover's carrier in the door seal 0.4 cc, and the woofer in the inner steel of the windshield post until that gets its opening. The dash end reaches X 677 while the door seal sits at X 673, so the front corner of the upper roll is cut back there; the dash end is probably 10 to 15 mm too wide.

Pictures used (links only, nothing copied here):
- Yellow 1999 M Coupe, listing 97: [driver's door](https://bringatrailer.com/wp-content/uploads/2026/05/IMG_0428-27775.jpg), [passenger's door](https://bringatrailer.com/wp-content/uploads/2026/05/IMG_0459-27774.jpg)
- 1999 M Coupe, listing 99: [door close-up](https://bringatrailer.com/wp-content/uploads/2026/10/IMG_8927-scaled-b82df05b895bd6c52847ee237b197a53.jpg), [driver's footwell](https://bringatrailer.com/wp-content/uploads/2026/10/IMG_8922-1-scaled-2850773c366bb8bd5b6e87876cc4b33b.jpg), [passenger's footwell](https://bringatrailer.com/wp-content/uploads/2026/10/IMG_8945-scaled-b124adc91a812895bf0319b6e31e05fc.jpg)
- Photos and drawings of the BMW parts: [footwell trim](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/vehicle_trim/trim_panel_leg_room.html), [door panel](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/vehicle_trim/door_trim_panel.html), [door small parts](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/vehicle_trim/door_lining_single_parts.html), [loudspeakers](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/audio_navigation_electronic_systems/single_components_hifi_system.html)
- BMW repair manual R51 0658, 0659, 1742

## New in draft 10.1: the storage box is 140 mm deep
the owner: the shelf is "only maybe 5 inches roughly deep". Draft 10 had the back wall about 12 cm too far back, a wrong reading of BMW's photos; the scan does show the back wall, from both sides.
- Box depth 140 mm from the inside of the front lip (Y 2044) to the back wall (Y 2184 at the floor). The scan reads 138 at the floor and 147 at mid height.
- `trim_storage_box_rear`: back wall and ceiling follow the scan; two 16 by 8 mm slots at X 54 either side, a recess between two raised pads and a step at the back, seen in the scan's picture (step height, 5 mm, estimated). `trim_storage_box_cover`: upright inner wall behind the lip. `trim_storage_box_mat`: shorter, lies lower.
- `trim_partition_side_front`, `trim_partition_side_rear`, `trim_storage_box_caps`: 0.8 mm of room for the shelf hooks, as cut in the master.
- Open: the scan reads the box floor about 2 cm lower (Z 608) than it is here (Z 632). Here it stands on the shelf of the car model, which follows measured photos. A ruler from the box floor up to the top of the front lip settles it: about 60 mm in the scan, 36 here.

## New in draft 10: rear storage box and center panel, from the owner's scan of 28 December
The scanned piece is the panel behind the seats with the open storage box, BMW 51468400131, not a part of the console between the seats. Identified from BMW's repair manual (R51 1330 to 1337, "Removing and installing rear storage box") and parts drawing 17919. Pictures are not copied here.

14 parts, area "Rear storage box", made by `source/partition.py`. Eleven keep the names of the trim parts (draft 3) that they replace; `trim_storage_box_rear`, `trim_storage_box_nuts` and `trim_storage_box_bracket` are new.
- Scale 0.98 of the raw scan, from its screw holes against the hooks measured in the car (616 mm raw, 604 between hooks); the deck boards agree. Width 676 mm (the older model had 588).
- Lean 32 degrees (older model 9), box floor level at Z 632, panel top about Z 822. The middle of the scan points is 0.6 mm from the model.
- `trim_storage_box_cover` comes off separately; `trim_storage_box_mat` lifts out over the shelf stud.
- `trim_amplifier_cover`, `trim_subwoofer_cover`: the trim parts' covers with the front edge shortened to Y 2213.6. Not shown on the 3D page.
- Sure: outline, front surface, opening (scan, about 1 mm in shape, 2 percent in size). Less sure: lean (3 degrees), outer edge of the side panels (2 cm). Foot bracket 51468400380: approximate.
- Fit: ends behind the console, so it touches neither the console lid, the switch trim nor the dashboard. Box and cover do not overlap. Left over: `trim_partition_side_front` and a shelf hook 0.5 cc, side panels and the master's front luggage side panels up to 0.17 cc each.
- Open question, nothing changed: the owner's cargo photos put the console's rear tray about 60 mm further forward (Y 1850) and 50 mm higher (Z 508) than the model, give or take 20 to 30 mm.
- On the 3D page the M marks on door sills and floor mats are now one item per color, to stay under the file limit. Files here are unchanged.

## New in draft 9.3: room for the wiper motor above the pedals
- `pedal_bracket`: flat roof at Z 715 (was up to 784); only the round ends that hold the axle reach Z 736. No overlap with the wiper parts of engine bay 4.2.
- `clutch_pedal_spring`, `clutch_pedal_spring_guide`, `clutch_pedal_arm`: the spring lies nearly flat under that roof, in line with the axle, top Z 701. The position is chosen to fit, not taken from a picture.
- `brake_pedal_return_spring`, `brake_light_switch_bracket`: shortened to the lower roof.
- `kick_panel`: notch from the top down to Z 612, Y 659 to 693, for the center floor drain hose.

## New in draft 9.2: room for the body steel under the trim
- `b_pillar_trim`: a molded shell 2.5 mm thick instead of a solid block (112 cc, was 682), open toward the window and at the bottom, closed on top. Same outside shape.
- `floor_carpet`, `floor_carpet_right`: ridge over the pressed crossmember under the front of each seat, from the master's note on BMW's body drawings (about 1 cm). Room below it: Y 1350 to 1420, X 177 to 659.5, top Z 224. Ridge top Z 229.4. `sill_carpet` is notched for it.
- `seat_floor_rail`, `seat_rail_bolts`: the front feet step up onto the ridge (Z 229.7, bolts at Y 1384); the channel and the seats keep their height.
- Floor mats and their locks: rear edge 25 mm further forward (Y 1331). `seat_occupancy_module` 34 mm further back.
- Headliner and roof trims refitted to the 12:48 UTC roof, 1.1 mm at most.

## New in draft 9.1: room for the insides of the doors
- `door_panel_main`: pocket in its back, X 675 to 690, Y 1484 to 1742, Z 490 to 730, for the side airbag's closed outer case (modeled in the master), and a 2.8 mm deep groove for the wiring.
- `door_wiring`, `door_wiring_plugs`: along X 687 to 696, clear of the door's inner steel (X 698) and insulation sheet (X 696.4). The run now goes under that case at Z 474. Route in `source/doorloom.py`. Overlaps 0.1 cc or less.

## New in draft 9
52 parts that sit behind or under the trim, found by going through the 437 interior rows of `../m-coupe-master/gaps-2026-12-28/bmw-parts-list.csv`. All in `source/hidden.py`. "detailed" means a BMW repair manual picture shows the shape; sizes come from the neighbours.

- Seat belt reel (outside shape), rear and door loudspeakers, door tweeters, door wiring with plugs and boot, audio wiring under the console.
- Plain outside housings: airbag control unit, side airbag sensors, central body electronics, wiper control unit, immobilizer unit, seat sensor electronics. Places of the last four and of the side sensors are guesses.
- Pedals: brake light switch, return springs, clutch stop, axle clips, gasket, gas cable with bush, stop under the gas pedal.
- Steering column: slip ring, spindle bearings, snap rings, ignition switch, ring antenna.
- Seats: steel back frame, release cable, seat sensor mat (passenger). Others: handbrake base and cable ends, console stiffeners, mirror base plate, child seat anchor bolt.
- Options, off at first: alarm set (tilt sensor, siren, ultrasonic sensor), a dealer option with guessed places.
- `console_body` has an opening in its front wall (X -90 to 115, Z 625 to 655) for the dashboard's heater cables.

Overlaps left: `seat_back_frame` lies inside `seat_backrest` (385 cc, wanted: foam around a frame). `throttle_cable_bush` with the engine bay's firewall insulation 1.1 cc and firewall 0.2 (needs a 14 mm hole at X 258, Z 547). `child_seat_anchor_bolt` with `headliner_rear_edge` 0.7. The rest under 0.5 cc.

On BMW's list and not modeled on their own: generic clips, screws and plugs; pedal bushes (the arms sit right on the axle here); the rear covers of the steering wheel (part of the spokes body); seat foam and leather apart (one body); the rear tweeter of the hi-fi roof cover (the cars in the photos have the plain round cover); kick-down switch and other-equipment versions (automatic, sound system, CD changer, telephone). The ashtray in BMW's console drawing: only the one in the master's photographed parts. Insides of the doors, amplifier and subwoofer box are in the master; clutch switches and center gauge bodies are in the dashboard.

## New in draft 8.4: meshes that follow the solids
- **Why STEP and STL differed**: the STEP files were right. The CAD kernel's default mesher only checks edges, so large curved faces sagged up to 5 mm in the STL (and in any program that meshes the STEP with the same defaults). source/surfmesh.py also checks inside the faces: `fmesh(import_step(file))` is within 0.1 mm of the true surface.
- Every part was remeshed. Moved more than 0.3 mm somewhere: seat_spring_wires, belt_tongue, rear_speaker_cover, rear_speaker_mesh, belt_lap_webbing, roof_handle_caps, roof_grab_handle, headliner, sunroof_shade, coat_hook, headliner_side_edge, a_pillar_trim, headliner_front_edge, kick_panel, headliner_rear_edge, c_pillar_trim, console_body, dash_lower_end_outer, console_vent_grille, glove_box, knee_panel, side_trim_rear_lower, phone_connection_cover, headliner_corner_cover, dash_lower_closing, b_pillar_trim, seat_belt_webbing, console_side_panel, dash_lower_end, belt_buckle_stalk, seat_backrest, sun_visor_bracket, quarter_trim, sunroof_opening_strip, seat_cushion, door_panel_main, seat_rear_panel, door_molding, door_grab_handle, tunnel_carpet, b_pillar_trim_front, door_armrest, steering_wheel_spokes, steering_shaft, steering_wheel_rim, shift_knob, sun_visor, interior_mirror.
- Compared again, 99th percentile: all parts within 0.5 mm except seat_backrest (4 mm, in the last few mm of its hidden lower edge and at the top edge, where the solid ends 4 mm lower). console_lid is a copy of the printed lid and was not compared.
- **Faulty solids redrawn**: seat_spring_wires (all five wires now), belt_buckle_stalk, interior_mirror, end caps of the seat_rear_panel and seat meshes.
- **headliner** no longer cuts into sunroof_opening_strip. Handle, caps, coat hook, speaker rings and belt tongue sit on the corrected surfaces.
- New overlaps with other projects (cc): a_pillar_trim with the new windshield_seal 1.9, rear_speaker_mesh with trim_speaker_ring_rear_left 5.4, radio_knob with the dashboard's radio_blank_cover 1.8.

## New in draft 8.3: refit to the body of 28 December, 10:50 UTC
Same 261 names. Changed files: headliner, sunroof_opening_strip, sunroof_shade, dome_light, dome_light_lenses, dome_light_switches, sunroof_switch_frame, sunroof_switch, rear_speaker_cover, rear_speaker_mesh, roof_grab_handle, roof_handle_caps, interior_mirror, coat_hook, door_strip_clips, headliner_corner_cover, mirror_stem_cover, sun_visor_bracket, alarm_sensor_mount, a_pillar_trim, headliner_side_edge, headliner_front_edge, headliner_rear_edge, glove_box, glove_box_handle, dash_lower_end, dash_lower_end_button, dash_lower_end_outer, dash_lower_closing.
- **Headliner**: its front edge curves back at the sides with the windshield (Y 1300 in the middle, 1328 at X 500; source/front_edge.py) and its sides reach the new roof frame (X 530 at the front). Dome light, sunroof parts, speakers, handles and hooks follow it.
- **headliner_front_edge, a_pillar_trim, headliner_side_edge**: 2.1, 2.7 and 8.6 mm behind the inner face of the glass at the closest point. The pillar trim now runs up to Y 1318, where the pillar meets the roof frame.
- **interior_mirror, mirror_stem_cover**: the foot sits on the new glass. Sun visors did not move: 45 mm behind the glass, 20 mm below the headliner.
- **roof_grab_handle**: same shape, built from sections, 3,900 triangles instead of 10,000.
- Glove box and lower dash ends: follow the dashboard files of 10:50 UTC.

## New in draft 8.2: refit to dashboard draft 5
- **dash_lower_closing** is notched around the heater box and AC cover (X from -340, Y up to 883), 3 mm clear of both.
- **glove_box, glove_box_lock, glove_box_handle, dash_lower_end, dash_lower_end_button, dash_lower_end_outer** follow the dash's moved lower edge, 1 to 2.5 mm. No other part changed.

## New in draft 8.1: refit to the body of 28 December, 07:20 UTC, and to the new firewall
Same 261 names. Changed files: sun_visor, sun_visor_fittings, sun_visor_mirror, turn_signal_stalk, wiper_stalk, cruise_control_stalk, stalk_markings, ignition_lock, ignition_lock_cylinder, steering_column_cover_lower, steering_column_cover_upper, steering_shaft, steering_column_tube, steering_column_floor_bearing, steering_spindle, steering_column_spring, steering_lock_housing, steering_column_bracket, column_switch_carrier, column_switches, pedal_bracket, throttle_bearings, headliner, sunroof_opening_strip, sunroof_shade, dome_light, rear_speaker_cover, rear_speaker_mesh, roof_grab_handle, roof_handle_caps, coat_hook, b_pillar_trim, b_pillar_trim_front, door_strip_clips, headliner_corner_cover, sun_visor_bracket, column_cover_clips, alarm_sensor_mount, a_pillar_trim, headliner_side_edge, headliner_front_edge, headliner_rear_edge, c_pillar_trim.
- **Roof and pillars**: the windshield pillar trims follow the wider pillars; the headliner reaches the roof frame's inner edge (up to 506 each side at the front, was 471); its corner at the windshield is redrawn without the lumps. Visors moved 15 outward with it. A seam of 1 to 3 mm of bare metal shows between pillar trim and headliner corner.
- **Steering column**: turned 2 degrees about the wheel, which stays, so that the axis passes (290, 600, 541), the middle of the firewall's hole. The two column covers in ../trim-parts need the same move. source/trim.py prints the matrix. The lower bearing starts at Y 625, the shaft joins the column at (281, 418, 473).
- **Pedal bracket**: front at Y 619.5 or later, top front edge at Z 756. Throttle bearings start at Y 620.
- **Overlaps left with other projects** (cc): steering_shaft with the rack 2.9 and the old place of the steering reservoir 1.6; spindle with the old firewall without a hole 0.9; lock housing with the dash's driver_cover 1.0. The booster and cowl seal overlaps are gone. The body model's door_seal still lies 37.5 in the sill tread and 2 in its insert, also after its move of 14 mm: its bottom run belongs about 8 mm higher, on top of the tread.

## New in draft 8: the unknowns
Every row marked "interior" in ../m-coupe-master/gaps-2026-12-28/gaps.csv has a model; `replaces` in parts.csv names the stand-in it takes over. Shapes come from BMW's repair manual for this car (https://workshop-manuals.com/bmw/3_series_e36/m_coupe_s52_coupe/2_repair_instructions/ , linked only, no copies kept). Parts nobody has a picture of are drawn the way such a part is normally made and marked approximate.
- **Seats**: floor and slide rails, brackets, lift links, cross tubes, frame with dished pan, springs, motor, gear units, shafts, wiring, plugs, front valance, inner cover, belt tensioner, ribbed buckle sleeve.
- **Steering**: jacket tube, floor bearing, spindle, spring, lock housing, bracket, switch carrier and blocks. The steering shaft is now sized with the 307 mm floor tile: at that length it runs exactly from the rack's pinion to the column's line. The column covers are copies of ../trim-parts draft 3; load them from there.
- **Pedal box**: arms, bracket, pivot, clutch spring and guide, brake push rod, throttle lever and bearings.
- **ERROR FIXED**: BMW's picture R51 1350 shows the side trim BEHIND the door, not the footwell trim. That trim (side_trim_rear_lower) is now one molded piece and replaces the carpet panel and the lower B-pillar trim. The footwell trim (kick_panel) has no picture and is approximate.
- **Carpets** with rounded bends; **sill treads** with ribbed insert, M stripes and coupe script; **belt height rail** with bolts and slider; belt tongue, lap run and anchor.
- **Doors**: handle cup and lever redrawn, window channel cover, molding, clips, buffers, coin box, screw covers.
- **Alarm sensor mount** (approximate) between sunroof switch and opening.
- **Refitted** to the body panels of 28 December, 03:00 UTC: headliner and its edges, windshield, belt and rear pillar trims, padded side trim (also redrawn: it was lumpy).
- **Unchanged, still approximate**: sunroof shade (accessory), closing panel under the dash, fuel pump ring and door lock button are as in draft 7.
- **Known overlaps with other projects** (cc): door seal of the body model with door_sill_tread 26 and door_sill_insert 14 (the seal's bottom run belongs about 14 mm further inboard, x about 716); steering_shaft with the engine bay's steering-reservoir 9.3 and the rack 2.5; steering_column_floor_bearing with the brake booster 9.3 and steering_spindle with it 3.8; pedal_bracket with the cowl seal 3.1; carpets with the floor pan 22 and 18; quarter_trim with the quarter panel 4.2.

## New in draft 7: details from two 1999 M Coupe listings and a video
Shape and detail only, no colors: https://bringatrailer.com/listing/1999-bmw-m-coupe-99/ , https://bringatrailer.com/listing/1999-bmw-m-coupe-97/ and https://www.youtube.com/watch?v=l4TKlqxnA2A (right-hand drive, seats from 455 s). No copies are kept here. None of them has a ruler, so every size comes from a part it touches. They are other cars: the owner's own car may differ.
- **Steering wheel** redrawn: side spokes that narrow toward the rim, silver-grey inserts out to the spoke's edge, narrower lower spoke, thumb rests, M badge on a plate, airbag lettering, lacing in three colors.
- **Cruise control stalk** added (was missing); turn signal and wiper stalks redrawn, with printed marks.
- **Ignition lock** now faces the driver, right of the column. It passes through trim_steering_column_cover_lower, which needs a hole there (1.1 cc).
- **Pedals**: ERROR FIXED. The gas pedal stood inside the transmission tunnel. All three are now spaced between tunnel and foot rest. Clutch and brake are each an arm and a rubber pad.
- **Seats**: shoulder panels, headrest seam, tongue-shaped front panel, five stitch lines (the cushion's curved the wrong way before), outer cover with switch, paddle and pocket. What the paddle does is assumed.
- **Floor mats** to their real outline, with binding, heel pad and M mark. **Knee panel** joins the dash. **Glove box** lid shorter, lock added, separate end pieces.
- **New**: grab handle over the passenger door and two caps on the driver's side, net in the passenger footwell, cloth and openings for the rear speakers. The plate on the console's side is the diagnostic socket cover (obd_cover), not a phone cover.
- **Mirror**: the oval one, 272 mm wide, sized beside a 375 mm wheel.
- Seen but not modeled here: stock cargo trim, roller cover and net (out of the owner's car).
- Gone: brake_pedal, clutch_pedal, phone_connection_cover.
- Overlap check: nothing new above 0.5 cc except the ignition lock above and seat back against cushion (soft, 38 cc).

## New in draft 6.2
- shifter_boot (now a thin skin with a hole for the lever), shifter_surround and both window switches taken over from switch trim draft 0.7. Checked against the lever and rubber boot: no overlap.

## New in draft 6.1: door triangle from the sizing sheet, and what is under the shifter trim
- door_window_triangle (left, 51418407767) and door_window_triangle_right (51418407768) are now two parts, measured from three photos on the sizing sheet: about 150 by 42 mm, plate 1.7 mm, rib 4.2 mm deep, tabs 46.6 mm apart. The earlier 205 by 56 mm was wrong. The clips are broken off on the photographed part; their shape follows product photos of an unbroken one. The right part carries its molded markings; the left one's are unknown.
- door_tweeter_carrier (new): the long trim the triangle clips into, traced from the parts-lot photo. Its three slots and three notches fall within 1 to 4 mm of the triangle's tabs and clips, and its two half-round notches line up with the loudspeaker openings. No BMW number found. Bend angle and depth are estimated.
- door_tweeter_grille is now the real loudspeaker cover (51418397539/540), about 191 mm long, in its real place on the upper roll. It replaces trim_door_speaker_cover_*, which sat inside the door, turned end for end.
- Floor tiles in the parts-lot photos are about 307 mm (30 cm plus joint), not 337. Set from the triangle (304) and the hazard switch (318), so about 4%. Resized: sun visors, fuel pump cover, lead and ring. The steering shaft still has the old length.
- shift_lever and shift_dust_boot (new), from the console scan with the trim open. That scan needs a factor of 1.0256; it agrees with the corrected console within 2 to 4 mm, so the console was not changed.
- In that scan the tunnel's sheet metal around the rubber boot is about 85 mm below the shifter trim's face at the lever (car Z about 409), roughly 35 mm lower than the underbody model's floor pan there, with a round opening of about 125 mm.

## New in draft 6: what you see from the driver's seat
- **Shift knob**: the short BMW M knob in the car, sized from the console scan (about 2 mm): leather body, chrome cap with shift pattern and M stripes, brushed collar. It looks like BMW's 5-speed "ZHP" knob, 25117896031; that name isn't confirmed. (Redrawn in draft 12.) The place of reverse is assumed.
- **Steering wheel**: three-spoke M sport wheel from photos of a matching 1999 M Coupe, about 5 mm: badge, M mark, airbag cover with seams, spoke inserts, rim stitching. The thumb rests in the rim are not modeled.
- **Painted metal covered**: windshield pillar trim, rear pillar trim and three headliner edge pieces (side, front, rear). In the car the headliner edges are one piece with the headliner. `side_glass_trim_strip` is gone; `headliner_side_edge` replaces it.
- **Glove box** closed under the dash, with its handle, an end piece beside the console and a closing panel below.
- **Footwell, sill and door pillar**: larger footwell side trim, sill carpet, ribbed tread and a side trim behind the door. The tread leaves room for `trim_sill_inner_strip`. Sizes are estimates.
- **Seat back**: a shallow pocket behind the rear panel. Before, the backrest could show through it at coarse display settings.

## New in draft 5.1

- alarm_light is gone: it is aftermarket, and the owner asked for it to be removed. shifter_surround and its companions are now copies of ../shifter-surround draft 0.5, which has no hole for it.

## New in draft 5: glass sunroof and the door triangle

- The car has BMW's glass tilt roof. The headliner now has its opening (about 750 by 340 mm, from BMW's photo of the bare frame), with sunroof_opening_strip, sunroof_switch and sunroof_switch_frame. The liner sits 21 mm under the new roof skin; that depth is a guess. It clears the drip tray by about 8 mm.
- There is no sliding shade: BMW's shade was a snap-in accessory (82110021741). It is here as the option "sunroof shade", off by default. Nobody has said whether the car has one.
- dome_light redrawn from BMW's photo, with dome_light_lenses and dome_light_switches.
- door_window_triangle (BMW 51418407767 left, 51418407768 right): outline, tabs and back pocket from the owner's photos of both sides, place from BMW's photo R51 0734. (Replaced in draft 6.1.) Its clips are broken off on the photographed part, so only stubs are shown.
- seat_side_cover_inner moved out of the transmission tunnel. Still a stand-in.
- Known: the dashboard's end is modeled into the door's front corner, so the upper roll stops at Y 957 and leaves a gap under the front of the triangle.
- quarter_trim is unchanged here; the master model shows it 6 mm further in and 3 mm lower.

## New in draft 4: door panels and headliner from BMW's repair manual

- Door: armrest and grab handle are one flowing form with the factory joint line, mirror adjuster behind the handle, rounded insert panels, bulged map pocket, straighter front edge, the upper roll slopes down at the front. New door_panel_clips.
- Headliner: its sides now reach the roof frame. New coat_hook and side_glass_trim_strip.
- Photos used: They are BMW's pictures, so they are not stored here.

## New in draft 3: console matched to the scan of 27 December

- The dash panel is curved and narrows downward; it was one flat slope.
- Center gauge is a voltmeter and the right one is oil temperature in F, with the scanned markings and needle positions. The gauges are smaller than the heater dials. Knob positions and the colored bands follow the scan.
- The radio is the aftermarket one in the car, brand left off.
- The handbrake recess is open toward the driver's seat, and its floor and leather cover sit about 5 cm lower than in draft 2.
- Raised leather rails with double seams beside the trim. Shift knob longer front to back.
- shifter_surround, shifter_ring (screws included), shifter_gasket, shifter_boot, both window switches and switch_row are copies of ../shifter-surround draft 0.4; source/trim.py copies them again. shifter_ring_screws is gone.
- The console's centerline is at y = -46 in the scan, not -40, so the lid, storage box, cupholder and armrest moved 6 mm toward the passenger side.
- Small known overlaps: the belt buckles touch the console sides by about 4 mm, and the gauge panel touches the dashboard's clip sockets (under 1 cubic cm).

## New in draft 2

Rebuilt from the console scan and the owner's own photos: seat cushion (inner edge and height fitted to the scan), seat back with its rear panel, seams and stitching; cupholder wells, lid underside, hinge rod and springs; removable storage box tray; handbrake grip, sleeve, collar and stitching; gauges with markings and needles, trim rings, switch row, shifter boot, knob with metal cap and collar; gas pedal; B-pillar trim in two pieces with the belt slot, belt guide and bolt, webbing path; padded trim beside the cargo area with its stud recess; sun visors with mirror frame and pivot clip; fuel pump cover with its plug and lead; seam lines under the door's upper roll.

Still without any scan or photo of this car: steering wheel detail, column, stalks, ignition lock, clutch and brake pedals, foot rest, seat frame, skirt and side covers, rear speaker cover, interior mirror, A-pillar trim, carpets and mats, kick panel, glove box, knee panel, phone connection cover. Seat front quilting too.

## Choices

- Option "armrest with cupholder" replaces console_lid and cupholder_lid. It was drawn for the older console and has not been refitted to draft 13.
- Option "door handle repair" shows the printed bracket. It sits inside the hollow door pull, which is modeled solid, so they overlap on purpose. Which hand goes on which door is a guess.
- The console lid's shape is the printed one. Print from ../console-lid.
- Armrest shapes are the outside only; the working design is in ../armrest.
- Belts, buckles, airbag cover, pedals and steering parts are for looks only: never print them for use.
- Known overlaps are listed in source/overlaps.txt. What is left: foam against foam, the lever inside its boot, the carpets brushing the floor pan (about 15 cubic cm along the tunnel, 13 on the passenger side), and a few edges under 5 cubic cm. Doors, roof and quarter panels couldn't be checked, because the body meshes there are open.
