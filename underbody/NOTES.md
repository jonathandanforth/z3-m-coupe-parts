# Design notes

Written while the parts were drawn, newest first. Folders and pictures named here that are not in this repository hold other people's photos and are not shared.

328 parts, right sides mirrored: wheels, tires, brakes, hubs, suspension, gearbox, driveshaft, differential, half shafts, tank, exhaust, floor, arch liners, heat shields, undertray and the small hardware. `parts.csv` marks each one detailed or approximate. Updated 2027-01-01.

The rear wheel, its caps, valve and tire follow the owner's phone scan of the left rear wheel. Everything else in this folder was not measured on the car. Do not make brake, steering, suspension or other load-carrying parts from these files. Prints of them are for display.

## Files
- `cad/stl/`, `cad/step/`: one closed solid per part, full size, in place on the car. Left-hand parts are mirrored across X = 0 for the right, except parts with lettering or badges: those come as their own `_right` files, turned instead of mirrored, so they still read correctly.
- Sets of identical bolts, clips or bushings are one file with several closed solids.
- `parts.csv`: name, title, area, side, color, material, detail, source, replaces (which part of the master it takes over).
- `pictures/`, `source/` (CadQuery scripts; `build.py` makes the parts, `printkit.py` the 1:5 set).

## Axes
Millimeters. Zero on the ground, on the centerline, under the front axle. +Y rearward, +Z up, +X the car's left. Rear axle at Y 2459.

## Sources
- Shapes, and positions not listed under the scan or BMW sections: underside photos of a 1999 M roadster and a 1999 M Coupe, both other people's cars. Three photos were solved together for camera position, which places parts to about 2 cm. The photos are not stored here.
- Heights, thicknesses and anything hidden in the photos are estimates.

## Laid over the photos, 29 December
the owner asked for the model to be laid over every photo with the camera matched, and unknown sizes worked out from known ones. The full list, part by part, is `../overlay-check/views/underbody.csv`.
- Seven underside photos of two other 1999 M Coupes were solved together (typically 1 to 3 pixels, 2 to 6 mm). One set is on https://bringatrailer.com/listing/1999-bmw-m-coupe-97/ .
- Behind the rear axle the photos read up to 30 mm higher than the owner's scans, because the wheels hang on a lift and give no height. There, shapes follow the photos and heights follow the scans.
- Floor: the underside is now at Z 172 (182 beside the tunnel), 28 mm lower than before. Photos say 165 to 170, the carpet in the owner's console scan says 175 to 180. A tape from the ground to the floor pan would settle it. The interior set's floor carpet was made for the older floor and now meets the fuel filter recess (up to Z 224).
- Redrawn: front crossmember, X-brace, control arms, steering rack, floor pan and rails, heat shields, fuel filter place, tank front, the exhaust from the manifolds to the mufflers, axle carrier, gearbox crossmember, differential cover, battery well.
- New parts: `tunnel_insulation`, `fuel_line_cover`, `battery_well_drain`, `heat_shield_exhaust_top`, and collar, eyes and pupils of the valve caps. `exhaust_crossover` is now a small bracket plate; the old crossover pipe was a mistake.
- Finishes: wheels dark metallic (the owner's photo), not silver; the steel under the floor is body yellow under dust.
- Back of the wheels: the owner's photo of a loose rear wheel (cast number 3611-2228060, IS 8). Hub pad 153.7 mm measured against 152.4 drawn, blind holes 21.6 (22), oval pockets 57 x 23.5 (now 56 x 23), bore chamfer 78.2 (was 80.6), chamfer behind the bolt holes 17.6 (was missing). Cast marks moved to their real spokes. The maker's frame is drawn empty because its content can't be read. The front wheel carries the same layout with its own number.

## Second round of overlays, 29 December, evening
Close-ups of both right hubs, three photos of the owner's own car, one more lift photo and the owner's five photos of a green Z3 (reference only). The set now has 328 parts.
- **Front struts**: axis measured in two close-ups. Foot at X 613, Y -41, Z 236 (moved again on 30 December, see below); top at the bearing of the scanned camber plate, X 494, Y 75, Z 736 (engine bay set moved down 10 mm). Earlier it ended 5 cm too far forward at the top, because it still followed an old engine bay draft. The knuckle holes, sway bar link and sway bar arm follow.
- **Crossmember, control arms, X-brace**: no more overlaps with each other or the gearbox. Both ball joint housings hang 11 to 17 mm lower; `ball_joint_inner_front` is new. X-brace tubes are 29 and 25 mm thick.
- **Trailing arms**: redrawn as one A-shaped pressing with a cast damper lever. The outer pivot moved from X 421 to X 509 and from Y 2144 to Y 2124. The channel under both pivots was missing.
- **Parking brake cables** run behind the arm. Their way forward into the tunnel is hidden and estimated.
- **Front arch liner**: a crowned outer band was missing. Its edge follows an arc measured by the engine bay model (center Y 3.9, Z 207.4, radius 485.4, X 717 to 729).
- **Floor height**: 150, 158, 166 and 175 to 180 mm in four readings. 172 is kept. A tape settles it.
- **Behind the seats** the wall now slopes from Y 1840, Z 322 to Y 2012, Z 436, square only over the tunnel (X within 133). The interior model's seat backs need it. No photo shows this wall. (Replaced the same night: see "The tank stands up behind the seats".)
- **Fuel filter**: rear end triangulated in three photos, X 292, Y 1150, Z 174. Drawn at Z 172, pocket top about Z 209. The interior's photo shows a flat mat there, so the pocket may still be too high.
- **Tunnel top** 4 mm lower, with the interior's console.
- **Wheels** darker, #64625f, after the photos of the owner's car.
- Looked at but not measured: four lift photos of the rear corners and the tank.

## Two more M Coupes, 29 December, night
A dark red US 1999 M Coupe from below (the best front reference so far, same type and year as the owner's) and a black M Coupe on a lift. The set now has 327 parts.
- **Steering rack**: three photos put its axis at Y -48, Z 186, 13 mm further back and 20 mm lower. Redrawn with pinion block, cast grid, seam, plug and feet. Two M10 bolts at X 117 either side. The number on the photographed rack reads 1 096 240 and 7852 955 plus three unclear digits; it is not on the model.
- **Undertray**: redrawn, nine screws, two holes, clearance bump. The round cap is gone (`underbody_cap` removed): neither this car nor the roadster on the ramp has it.
- **Side covers** (`wheel_housing_side_shield`) lie flat between tray, liner and bumper.
- **Front arch liners** open forward and inward to the bumper, have a slot, and now close off the wheel arch out to the painted edge.
- **Sway bar**: its middle hangs 31 mm further forward on a car whose wheels hang. Not an error.
- **Tunnel**: 26 mm rearward, from four photos solved by the interior model. Shifter opening at Y 1308, linkage lengthened to suit, storage box recess to Y 1960.
- One more photo, a close-up under an unnamed car, could not be placed. On the M Coupe the sway bar runs beside the half shaft; there it crosses a wide tube.

## The refinement of 28 December
Every stand-in was looked at again and either drawn from a picture or marked approximate.
- Pictures used, linked and not stored: BMW's repair manual for this car (https://workshop-manuals.com/bmw/3_Series_E36/M_coupe_S52_COUPE/fullindex/ ), and square-on photos of a loose front wheel (https://www.redlineautoparts.com/bmw/damaged-1998-2002-bmw-z3-m-roadster-coupe-17x7-5-style-40-roadstar-wheel-rim-z3035/) and a loose rear wheel (https://pkautoparts.com/1999-bmw-z3-m-roadster-e36-1036-rear-17-x-9-style-40-oem-wheel-36112228060-pk011295).
- Wheels: redrawn as a clean casting. The scan now gives places and sizes only, so its bumps are gone. The back, with its reliefs, pads and casting text, follows the photos. Wall thickness is a guess.
- Brakes: calipers, carriers, pads, pistons, boots, guide pins, clips, sensors, shields, hubs, bearings, bolts and the parking brake are separate parts.
- Driveline: gearbox housing, flex disc, both driveshaft halves, center bearing, differential with side covers, half shafts with joints and boots.
- Suspension: knuckle, ball joints, tie rods, control arm bracket, both sway bars with links and bushings, trailing arm bushings.
- Floor: the tunnel top now sits at about Z 409 right behind the gearbox, about 35 mm lower than before. The shifter opening is round, 125 mm, at Y 1282.
- Undertray: its front edge now lies on the lower flange of the front bumper (body update of 28 December, 07:36 UTC), about 1 mm above it.
- Later that day: the front X-brace now runs flat below the oil pan of the engine bay set (as loaded in the master, 10 mm down), 5 mm clear at the closest point, and the front crossmember stops 6 mm ahead of it (superseded by the section on the driveline below). Both still match lift photo 131. The gearbox crossmember has seats for its rubber mounts.

### Added from BMW's parts list, later on 28 December
BMW's parts list for this car (pulled by the master model, `m-coupe-master/gaps-2026-12-28/bmw-parts-list.csv`) has 687 rows for this area. Every row was compared with the model, and 68 missing parts were added. Shapes follow BMW's exploded drawings and part pictures on https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/ ; each part's `source` in `parts.csv` links its own drawing. The drawings are linked, not stored.
The drawings give shape, not size. Sizes come from the parts each piece bolts to, plus the few sizes in the list (240 mm clutch disc, 55 mm fuel filter, 70 mm stop plate, bolt sizes). `detailed` therefore means the shape is known; places are good to 1 to 3 cm.
- Rear floor steel: side members, side floor panels, inner side panels, muffler brackets, damper mount brace, tunnel bracket for the shifting arm, and eight small welded brackets whose exact places are not known.
- Exhaust: the muffler's rubber mounts, brackets and bolts. The lugs on the muffler moved to suit; they had been invented. The hanger ring and its U-shaped holder now match lift photo 129.
- Clutch: disc, pressure plate, release bearing, fork, ball pin, clip, input shaft, slave cylinder, hose, pipe. The flywheel belongs to the engine bay set; the clutch now sits against its friction plate.
- Shifter linkage: arm, bushings, pin, lever ball and foot, selector rod, joint. `shift_lever_foot` meets the interior set's `shift_lever` at Z 389.
- Fuel: filter beside the gearbox (place from BMW's repair manual), changeover valve and cover, hoses, tank pipes, foam pads, filler cap, charcoal canister with strap and vent pipe behind the right rear wheel.
- Brakes and steering: rear brake pipes, hose brackets, cable clips; steering pressure and return hoses, cooling pipe, rack bolts. Runs of the pipes are fitted, not seen.
- Suspension: crossmember, control arm and trailing arm bolts, axle carrier studs and stop plates.
- Trim: rear wheel arch covers with screws. The underbody air duct and arch side shield were redrawn from their pictures.
Small changes to older parts to make room: gearbox (ears for the shifting arm, opening and boss for the slave cylinder), trailing arms (recess for two nuts), muffler and its heat shield, floor pan (2 mm at the axle mounts), exhaust hanger.

Not modeled from the list: the gears and shafts inside the closed gearbox and differential, the tank's pressure sensor and the canister's purge line forward (no room for them above the simplified tank), generic clips, cable ties and connectors, and fluids, labels and repair kits. Intake, injection and steering pump rows belong to the engine bay set.

### Still approximate
- Places of the 15 blind plugs and the carpet clip. The plugs have BMW's numbers, not measured shapes.
- Underbody cap, rear splash guard: general shape only.
- Muffler heat shield, fuel filler pipe and clamps, rear shock mount, rear wheel bearing, the inside of the half shaft joints.
- Bends of the brake hoses and parking brake cables.
- Tank: solved 29 December, night, see "The tank stands up behind the seats".
- The place of the charcoal canister: one owner says only that it is beside the rear axle, and no photo shows it.

### Front pipes follow the redrawn manifolds, 1 January
Engine bay 4.6.2 redrew the exhaust manifolds from photos of BMW's own parts, and both outlets moved. Load this set together with 4.6.2 or later.
- Both front pipes start at the new outlets, with a triangular flange on the manifold's three bolts and 1.5 mm for the gasket. Behind about Y 560 they are as before, from the lift photos. The pipe from the rear manifold crosses over the other one and runs outboard of it.
- `exhaust_front_nuts` is new: BMW's six M10 nuts, which were part of the pipes before.
- **Front oxygen sensors now sit in the manifolds**, in the threaded boss beside each outlet. BMW's [drawing of the front pipes and catalysts](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/cooling_exhaust_system/catalyst_lambda_probe.html) has openings only behind the catalysts, and BMW lists the front sensors with the engine. No photo of the car shows them.
- **Rear oxygen sensors** moved 10 cm forward, right behind each catalyst, as in that drawing. Their angle is estimated.
- The edge of the gearbox bell has a small scallop beside the rear outlet's nut. Assumed, for clearance.
- The front manifold's neck could stand 8 mm nearer to or further from the block (see the engine bay's README); the front pipe would follow.

### Driveline follows engine bay 4.6, 30 December
Engine bay 4.6 raised the engine after nine open-hood photos and the owner's scan. Load this set together with 4.6 or later.
- Line: X -6, Z = 335.5 - 0.0501 x (Y - 75), falling 2.9 degrees to the rear. Taken from the 4.6 files themselves: crankshaft seals, pilot bearing, friction plate and pulley all lie on it within 0.6 mm. The engine bay model confirmed this line.
- Gearbox, clutch, flex disc and shifter parts moved with it: 8.5 mm up at the clutch, 4 mm at the gearbox's rear end. The center bearing and the differential end stay, so the front driveshaft half slopes a little more.
- The gearbox rubber mounts are 4 mm taller, because the crossmember is bolted to the floor and stays.
- Engine mount seats on the front crossmember: top at Z 254 (was 251.5).
- Small clearances: arch liner at the horn and at the right front cable cover, side shield at the lower front panel.

### Driveline lined up with the engine, 28 December, afternoon
(Replaced by the section above.)
Agreed with the engine bay model. Crankshaft, clutch and gearbox share one line: X -6, Z = 323 - 0.0396 x (Y - 75), falling 2 degrees 16 minutes to the rear.
- Why this slope: BMW's repair manual uses it as its example when measuring the driveshaft angles of the S52 engine (group 26 11; an example, not a limit), and the scanned valve cover fits it nearly as well as its best fit of 4.2 degrees.
- Front exhaust pipes start at the outlets of the engine bay set's manifolds, which moved with the engine.
- Clutch: against the friction plate, six bolts on the flywheel's 255 mm circle. The bell is longer and has a pocket and bolt holes for the starter.
- Gearbox ears, rubber mounts and crossmember came down with it; the crossmember now dips in the middle, as in lift photo 131.
- Driveshaft: center bearing at Z 278 (Y 1512), about 1 degree of bend at the rubber disc. That height is estimated.
- Differential input flange: 23 mm below the axle, at Z 295, from its bolts in lift photo 129, good to about 10 mm. The housing's nose slopes down to it.
- Open point: the lift photos, taken against the floor, put the underside of the gearbox 10 to 30 mm higher than this line does. A tape height from the ground to the floor pan would show whether the floor or the engine is off.
- X-brace: rear cross tube 6 mm lower (Z 140). New stop buffer 11 81 1 095 700 on an upright plate; its size and place are estimated.
- `frame_rail_front` now starts at Y 575. The rail ahead of that is the engine bay set's `left-frame-rail`.
- The front arch liner is cut clear of both horns.
- In `source/`, `line.py` puts the parts on the line; they are drawn level in `drive2.py` and `trans.py`.

### Tunnel from the console scans, 28 December, evening
The interior model read the tunnel's side off the owner's two console scans of 27 December (passenger side, 796 points, both scans within 2 mm). The floor pan follows that table (`interior/source/tunnel-sections.csv`; in `source/`, `tunnel.py`).
- Outside half width of the steel at Z 210 / 310 / 390: 236 / 182 / 150 at Y 1000, 181 / 134 / 112 at Y 1200, 141 / 105 / 88 from Y 1340 back. The sides used to be upright and up to 5 cm wider. Top height unchanged.
- Measured: Y 1000 to 1340 on the passenger side. The driver's side is mirrored; ahead of Y 960 and behind Y 1345 the shape is carried on.
- To do at the next change of the floor pan: round the tunnel's top corners to the "shoulder radius of the steel" column that the interior model added to its table on 29 December (37 mm ahead of Y 1140, 21 mm from Y 1240 back; the pan has 19 mm). Between Y 560 and 1200 the corners stand 6 to 9 mm too far out, and at Y 1330 to 1390 the sides are 2 to 3 mm too wide. Hidden under the carpet.
- The raised place over the outer front pipe ends at Y 1098. That pipe is lower from there back: its top is at Z 196.
- Fitted to it: gearbox crossmember (feet at X 163 to 200, now on welded ears in the tunnel, which are assumed), shifting arm bracket, heat shields at catalysts and resonators, center bearing bracket, fuel filter with bracket and hoses (20 mm inward, 18 mm lower), clutch hose.

### Known clashes with other sets
- Load it with engine bay 4.3 or later. With 4.2 and older the clutch and bell overlap the flywheel.
- Against 4.3 the gearbox touches the block and starter faces by 2 to 3 cm3 (a contact face, under 1 mm deep), and the front pipes touch their flange bolts by 1.7 cm3.
- The firewall in the engine bay set has no opening for the tunnel, so the gearbox passes through it (73 cm3).
- The control box at the right in the engine bay set (X -698 to -470, Y 180 to 297, Z 498 to 615) sits in the space of the right front tire and arch liner.
- Interior draft 11.2's carpets were made for this tunnel shape: about 5 cm3 of contact at the tunnel carpet and 9 at the right floor carpet were left when checked against the files of 28 December, 23:40 UTC.

## Wheels and exhaust against the listing photos, 30 December
The master model laid the whole car over the listing photos and found four differences. The photos are linked above, not stored.
- **Front wheels lean in 2.2 degrees** at the top, turned about the tire's contact line (X 711, Z 0). Photos read 2.16; the owner's whole-car scan reads 2.2 on the left and 0.3 on the right, with about 1 degree of noise. Tire, disc, caliper, pads, hub, wheel bolts and speed sensor lean with the wheel; ball joints, steering arm and control arm stay. The rear wheels stay upright: the rear photo reads about 0.3 degrees. the owner's rear wheel scan read 2.3 at the rear, so this one is not settled.
- **Front strut foot** moved to X 604, Y -41, Z 239.6 to follow the knuckle (was 613, -41, 236). The tire clears the coilover's lower collar by about 1 mm and the spring by 1.5 mm. On a real car expect nearer 5 mm, so one of the two is a few millimeters off.
- **Wheel faces** redrawn with crisp creases, a step at each spoke's outer end and round lug pockets 36 to 42 mm across. The outer lip is one flat ring about 27 mm wide (photos: 24 to 29). The second ring in the front lip was a drawing error.
- **Exhaust tips and mufflers 22 mm higher**, moved as one piece. In the rear photo the tip centers are level with the bumper's lower edge, and so they are in the owner's scans, where the whole car sits lower. 22 is a choice between 16 and 25. If the bumper's lower edge changes, move the tips with it.
- **Assumed**: the notch in the front dust shield around the lower ball joint, and the flattened hidden top of the mufflers.

## The wheel scan
- Scale: the scan reads small.
- The spoke face is a clean surface drawn to the scan's heights and the photos' outlines.
- Read off the scan: spokes, windows, dished rim, lug pockets, five small holes, cap, M badge, valve, tire shape, grooves, slot spacing and the places of the sidewall words. The tire is a Continental ExtremeContact Sport 02, 245/40 ZR17 91W.
- Guesses: groove depth, letter shapes (a close standard font), and small print left off.
- The front wheel was not scanned.
- Brake disc edge and caliper position agree with what shows through the spokes, so they were left as they were.
- The scan was taken with the car on its wheels and about 2.3 degrees of negative camber. The model's rear wheels stand upright. The arch edge is 331 to 366 mm from the wheel center, about 20 mm from the tire at the top.

## The tail, from two phone scans
the owner's rear scan (23 Dec 2026) and whole-car scan (27 Dec 2026) were both placed on the car's axes from the painted rear body. Their ground planes agree within 0.2 mm and their bumper edges within about 3 mm. Everything below follows them, left and right averaged.

| What | Where | Model against the rear scan, half of the points within |
| --- | --- | --- |
| Muffler | oval leaning 20 degrees, outboard side down; X 118 to 418, Y 2604 to 3050, lowest point Z 151 in the scan, Z 172 in the model since 30 December | 3 mm (was 53) before the lift of 22 mm |
| Battery well between the mufflers | bottom Z 241, X 105 each side, rear end Y 3008 | 1.5 mm (was 21) |
| Scoop under the differential cover | lowest Z 116, X 146 each side, rounded rear lip at Y 2582 | 2 mm (was 14) |
| Exhaust tips | 68 mm, centers X 280 and 354, Z 243 in the scan, Z 265 in the model since 30 December, end Y 3200 | 8 mm; the scan blurs the pair together |
| Rear pipes past the axle | center about X 250, Z 126 to 132 from Y 2300 to 2400 | about 20 mm, by eye on cross-sections |
| Cargo floor end | flat to Y 3102, cross member underside Z 398 at Y 3026 to 3092 | about 10 to 20 mm, by eye |

Hidden and assumed: the top of the mufflers, the front end of the well (Y 2714), and the tail panel behind the cargo floor.

`bumper_underside_rear.csv`: the painted bumper wraps inward under the car behind each wheel. The file lists its lowest height by X and Y, both sides combined. It is a measurement for the bumper, not a part here.


## The KW V3 coilovers
the owner's car has KW V3 coilovers, purple and yellow. The parts follow KW's picture and parts list of kit 35220027 (Z3 M Coupe): https://frsport.com/products/kw-v3-coilover-kit-bmw-z3-mr-c-m-coupe-35220027
- Scale: the 60 mm bore, 170 mm main spring and 80 mm helper spring in KW's list. Shapes are good to about 3 mm. KW's logo is left off.
- Each color is its own part: yellow `spring_front`, `spring_helper_front`, `spring_rear`; purple `coilover_collar_front`, `spring_separator_front`, `spring_plate_front`, `spring_adjuster_ring_rear`; bare stainless `coilover_front`, `shock_rear`; black `dust_sleeve_*`, `spring_adjuster_rear`, `sway_link_front`; foam `bump_stop_*`.
- Drawn with the car on its wheels: helper spring closed, main spring 119 mm, collar 296 mm above the lower end of the strut.
- Assumed: the rear damper stands in the middle of its travel, which puts its upper mount at Z 673 (it was a guess of 590 before). The rear adjuster sits at the top of the spring. `shock_mount_rear` is BMW's own mount, simplified.

## Lift photos of another 1999 M Coupe
the owner sent https://bringatrailer.com/listing/1999-bmw-m-coupe-97/ as the same car. Three of its underside photos were lined up with the model by solving the camera on the jack points and the rear axle carrier mounts (`source/lift-photos/`). The points used fit within about 4 to 25 pixels, roughly 1 to 3 cm. The photos are linked, not stored.
- Changed to match: exhaust heat shields (new, embossed), tank halves (the left one is narrower), floor beside the tank, floor rails (end at Y 1500), floor pressings, brake and fuel lines, front X-brace, front crossmember plate, steering rack with its boots and clamps, rear axle carrier (about 45 mm further forward between its mounts), trailing arm pivots (inner Y 2206, outer Y 2144, X unchanged), differential cover ribs and plugs, exhaust crossover and hangers, brake hoses, parking brake cables.
- Not copied, because they are that car's own changes: its dampers, solid control arm bushings and subframe reinforcement.
- That car's underside is coated black. The floor here is dark undercoat too; the battery well keeps the tan metal seen on the owner's own car.

## BMW chassis points
Rear springs, rear shock tops, rear axle carrier mounts, front rails (as far back as the axle), front struts and jack points follow BMW's body alignment sheet for the Z3 roadster and coupe (repair manual, drawings R41 0793 and R41 0798). BMW calls it a rough inspection, good to about 1 mm on short distances and 3 mm on long ones. Widths are firm. Front-to-back places assume the M shell matches the 2446 mm wheelbase car and that the strut mount is at Y 22, so allow about 15 mm.

| Point | X | Y |
| --- | --- | --- |
| Rear axle carrier mount | 612 | 2009 |
| Rear spring | 498.5 | 2311 |
| Rear shock top | 505 | 2438 |
| Front rail center at the bumper, at the axle | 377.5, 395 | -513, -68 to 101 |
| Jack points | 665 (photos) | 735, 1834 |

The front strut line ends at X 495.5, Y 26 to meet the camber plate scanned in the engine bay; BMW's figure is X 490.5. Heights are still estimates. The rear bumper support (X 422, Y 2901) is not modeled here.

## Where the floor ends
The tunnel top is at about Z 407, with a recess at the same height in the cargo floor to Y 1960, so the console storage box measured in the phone scan clears it. The fuel pump sits in the sloped wall behind the passenger seat: see "The tank stands up behind the seats".

Cabin floor underside at Z 172 from about Y 690 to Y 1812. It slopes up to about Z 435 ahead of the tank, runs back to Y 3102, then rises to Y 3164, Z 538. An opening at X 97 each side, Y 2717 to 3007, lets the battery into its well. Behind the tank only the subframe, the differential and its scoop (Z 116), the rear pipes (Z 94), the mufflers (Z 151) and the battery well (Z 241) hang down.

## The tank stands up behind the seats (29 December, night)
- **What was wrong:** the tank was drawn flat under a cargo floor at Z 436, and held 31 of its 51 liters. BMW's tank drawing (https://www.bmwpartsdeal.com/parts/bmw-plastic_fuel_tank-16111184713.html) shows a tall body with a sloped front face and the round pump opening in that face. BMW's repair manual shows the pump behind the passenger seat, in the sloped wall beside the console (group 16, pictures R16 0113 to 0115). Photos of this car's cargo area put a raised shelf behind the seats at Z 622, Y 2090 to 2381 (master, cargo-mounting-points.csv). The missing space is under that shelf.
- **Wall:** one plane from Y 1842, Z 232 to Y 2083, Z 604: Y = 1842 + 0.6477 x (Z - 232), 57 degrees, from X -560 to 560. It meets the tunnel's end (Y 1955, Z 407) and the shelf's front edge, and runs parallel to the seat backs and the rear storage box, which were measured separately. The master's shelf closes it on top.
- **Tank:** front face 14 mm behind the wall, top at Z 594 (604 at the sender), rear Y 2202 above the floor and Y 2156 below it. 54 liters by outside volume; walls take part of that, so the inside is a few liters short of 51 or about right, depending on wall thickness. Underside unchanged, it follows the lift photos.
- **Pump:** X -300, Y 1972, Z 405 on the tank's face, axis square to the wall. Opening in the wall: oval 176 x 208 mm, center X -300, Y 1967, Z 425. X from BMW's drawing, within about 4 cm. The level sender sits on the raised block on top, X 160, Y 2142.
- **Around it:** the right rear brake pipe now crosses between wall and tank, under the pump; it ran 10 cm in front of the wall, through the seat backs. The tunnel's end has slanted shoulders (half width 133 below Z 351, 108 at Z 407), so the seat backs clear it.
- **Seat rails:** a pressed step in the foot of the tunnel each side (X 146 to where the flank meets the floor, Y 1296 to 1772, Z 184) lets the inner seat rails of interior draft 12 stand on the floor. Shape estimated. The mid heat shields follow it.
- **Still estimated:** the tank's rear face, the upright sheet behind it at Y 2208, and the pads' places.
- **Front crossmember bolts:** one ahead of the control arm and one behind it, as in BMW's repair manual (picture 36 31 019). The front one shows in the photo of the dark red car: X 383, Y -32, within about 1 cm. The rear one is hidden there; X 383, Y 105 comes from the manual's picture, within about 2 cm. They no longer cut into the control arms.

## Fitted to engine bay 4.5 (30 December)
- Front crossmember: shallow saddle in the hidden top of the beam, Z 184.6 at X -84 to 127, so the oil pan clears it. The visible plate was checked again in three photos and stays.
- Front exhaust pipes: triangular flanges on the manifolds' own studs. Gearbox: flange starts at the block's rear face (Y 401), pocket for the starter's nose. Steering: pressure hose from the engine set's steel pipe to the rack, cooling pipe nearer the engine at Z 275 to 290, valve housing of the rack 22 mm further left at its top (hidden there).
- Engine mount seats on the crossmember: round, 78 mm, top at Z 254 since 30 December, center X 258, Y 26, holes for stud and pin. Place from the engine bay set's mounts, no photo shows them.
- **Open, heights:** three separate hints say that the engine and gearbox sit about 20 mm higher above the floor and crossmember than here: the gearbox against the floor (10 to 30 mm, lift photos), the oil pan bolts above the crossmember (23 to 27 mm, dark red car), and floor heights read as low as Z 150. The crankshaft pulley in the same photo speaks against it. The scan of the engine bay puts the front of the engine about 8 mm higher than drawn, so part of the difference may be the engine's. If the tape shows the floor near 150 mm from the ground, floor, crossmember, X-brace and rails all move down about 20 mm together. the owner has been asked for that tape height. Update 30 December: engine bay 4.6 raised the engine, which gives about 12 mm at the oil pan and 4 to 8 mm at the gearbox. About half of the difference is left.

## Floor and tunnel taken over from the car model (1 January 2027)
The car model had changed six meshes here to fit the finished console and cargo area. They are now drawn in CAD, so STEP files exist as well.
- **Tunnel** (`source/tunnel.py`): behind Y 1150 the sheet follows the interior's tunnel from the scan with the console out, 7 mm under the carpet: top Z 403 at Y 1400, 387 from Y 1556 to 1790. The driver's side stands up to 11 mm further in between Y 965 and 1250. Against the car model's mesh the flanks agree within about 1 mm behind Y 1220 (a few mm in the short blend at Y 1810 to 1840) and within about 3 mm ahead of it, where the old sheet had small kinks that were not copied.
- **Under the console:** level pad for the airbag unit (top Z 444.5, Y 981 to 1119), sunk tray for the handbrake (floor Z 359 falling to 340, rear wall Y 1874), (the two pockets for the console's side walls are gone again, see "Tunnel runs on to the slanted wall").
- **Cargo floor:** opening for the battery well X -104 to 108, Y 2669 to 3008.
- **Floor pan file:** floor and tunnel are two sheets, as they are welded in the car. The STEP holds two solids; the STL is one closed mesh (54,000 triangles, more than the usual 20,000 because of the curved tunnel).
- **Following parts:** handbrake cables end at the handbrake's tubes at X 52 and 24.7, Y 1790, Z 363.7 (the way there is estimated); shifter bracket, arm and rear bushing 4 mm lower; insulation mat; center bearing bolts end at the sheet; heat shields beside the catalysts and resonators follow the slimmer tunnel.
- **Small overlaps removed:** differential mount and its ring 3.5 mm forward, now 2 mm clear of the battery well; front crossmember 0.2 mm under the frame rails; bulge in the gearbox bell over the starter's pinion, 1.6 mm clear.
- **Use the car model's version** of `arch_liner_front`: it follows the redrawn fender edge of 1 January, this one does not yet.
- **Engine place:** stays as it is (engine bay thread, 1 January).

### Tunnel raised with the cabin (1 January 2027, later)
The car model found that the cabin above the floor was drawn too low (closed-car photos through the glass). The tunnel now rises with it, by the car model's own function (`source/cabin_height.py`, kind `f`; `rise()` in `source/tunnel.py`): 25 mm at Y 1150, 17 at Y 1450, nothing at the floor and from Y 1846 back. So the heights given above grow by that much: airbag pad Z 457.5 (12 mm lower than before, because the unit's plate starts at Z 457.8; flat from X -86 to 84, Y 1013 to 1146), tunnel top about 421 at Y 1400, tray floor 364 at Y 1670. Insulation mat, shifter bracket (taller, its hole stays) and center bearing bolts reach up to the new sheet; the handbrake cables end at Z 366.3. Gearbox, shifter arm and exhaust do not move. Against the car model's raised mesh: 99 percent of the tunnel within 3.5 mm.

### Lower tunnel sides: steel left as it is (1 January 2027)
The interior model reads the tunnel's sides, Y 900 to 1220, as 6 mm narrower at Z 310 to 24 mm narrower at Z 235 in the scan of 31 December (console out). The steel here was not changed. Reason: in the lift photo the gearbox crossmember is bolted up at X 210, Y 955 and X 200, Y 1040, and its left edge reaches X 233. With the narrower sides those bolts would come up at or outside the tunnel's wall. That holds for the driver's side, Y 950 to 1050, and depends on the crossmember's height, which comes from the gearbox and not from a photo. A thick pad behind the carpet's lower edge would explain both readings, but nothing shows one yet. A photo or scan with the carpet folded back beside the tunnel would settle it.

## Known limits
- Exhaust pipes, mufflers, gearbox and tank are solid shapes, so weights are not real. 
- Coilovers: see the KW V3 section. The collar height on the owner's car has not been read, so the ride height is the one the car model stands at.
- The disc vanes are a guess.
- The exhaust pipes and mufflers overlap slightly at the slip joints, as do the tie rod ends in their joints.
- The final drive ratio is 3.23 (42 to 13 teeth), from BMW's parts list.
- On the 3D page the small new parts are shown in groups of one color each, because the page holds a limited number of files. The files here are separate.

## The 1:5 wheels
Each wheel is a face, a rear barrel, two tire halves and a disc, glued together. The barrel profile is simplified and the spoke grooves are shallower than on the full-size part. Every piece passed the overhang, floating-material and thin-wall checks, and the assembled pieces do not overlap. The tire bore has 0.12 mm of clearance per side on the wheel. Not printed yet.

To assemble: glue the outer tire half onto the face from behind, glue on the inner half, push the barrel in from the back, then glue the disc to the hub.

### Two raised places in the floor lowered, 1 January

Two listing photos through the open doors, matched with cameras by the whole-car thread (good to about 5 mm), show the carpet lower than it lay on this floor.

- **Over the front pipes, passenger's side.** The top of the steel was level at Z 257. It now falls with the pipes: Z 241.5 at Y 560, 235 at Y 700, 227.5 at Y 850, 222.5 at Y 950, 219.5 at Y 1010, then down to the floor (Z 184) at Y 1158. The underside is 12 to 15 mm above the pipes back to Y 1010, and the heat shield lies between. The old height only kept the shield far away from the pipes; nothing showed it. The pipes did not move.
- **Over the fuel filter, driver's side.** Still level at Z 209 from Y 845, but only to Y 1142, where the filter's body ends. Then down to the floor (Z 184) at Y 1165 instead of a wall at Y 1195. The hose behind the filter now runs straight back instead of over a bend that was an assumption. Both hoses ahead of the filter now pass under the floor instead of through it.
- The steel next to the tunnel, between X -350 and 350, has its top at Z 184 where nothing is raised.

**Open, tunnel side on the passenger's side (reading from the interior model, 1 January, not applied).** The net's lower wire (Y 751 to 1160, Z 274) in two photos of two cars lies 4 to 8 mm inside this steel plus carpet at Y 950 to 1060, and the scan of 31 December reads the side 10 to 20 mm narrower there (Z 250 to 290). Together they suggest about 10 mm less half width on that short stretch. Further forward, Y 700 to 820 above Z 290, the scan reads both sides 15 to 40 mm wider than this steel, and the net's front eye agrees. The evidence against a narrower tunnel (bolts of the gearbox crossmember in the lift photo) covers the driver's side only, below Z 240. To do with the next change of the tunnel: check the gearbox, the front pipes and the heat shields for room, then change both places in one step.

### Front crossmember redrawn after the bare part, 1 January

BMW 31112229040. Four [shop photos of the bare part](https://www.bmwpartsdeal.com/oem-bmw-z3_m-front_cross_member.html) (link only) were matched with a camera each by the engine bay model, and the model was laid over them. Needs engine bay 4.6.6: the older mounts do not fit.

- **Both ends are new:** pressed upper and lower shell with the curved front flange, hollow inside, with the slot and two square holes on top and the small clip tab outside. They follow the photos to about 2 to 5 mm in plan.
- **Ears for the engine mounts:** welded on behind the beam, leaning 17 degrees down toward the middle. Hole for the bolt at X 323.2, Y 100.4, Z 239.2, for the pin at X 309.2, Y 70.2, Z 236.9 (numbers of engine bay 4.6.6).
- **Frame bolts:** X 395, Y -68 and 101, BMW's own points, were X 383, Y -32 and 105.
- **Ball joint stud:** leans 31 degrees, nut at X 308, Y 28.
- **Brackets over the steering rack's lugs:** new, cut back by 17 mm where the oil pan stands.

**What does not fit yet, and why it matters.** In the photos the middle of the crossmember (rack bolts, X-brace holes) lies 20 to 28 mm lower below the frame bolts than in this model, in three separate views. The ball joints read about 25 mm lower too. Left as it was here, because steering rack, control arms, X-brace and floor hang on that height and were read in photos of whole cars from below. To clear the arms, the lower shell stands 10 to 17 mm higher than in the photos from X 300 out, and the ball joint bush is shorter and 11 mm further out. This is the fourth hint for the open question of heights above: crossmember middle, rack, arms, X-brace and floor may belong about 20 mm lower as one block, while the frame rails and the engine stay. A tape height from the ground to the floor and to the frame rail on the same car would settle it.

**How to settle the height of the crossmember's middle.** One ruler reading, independent of ride height: from the underside of the frame rail beside a front crossmember bolt straight down to the level of the crossmember's flat middle, straightedge held under it. This model: 122 mm. Photos of the bare part: 138 to 156. The dark red car's photo, solved again by the engine bay model, also says lower, without a usable number. If something moves, it is the middle with rack, arms, X-brace and floor, not the frame bolts: engine, mounts and ears tie those together within about 15 mm. The rack brackets end at X 116 now and no longer touch the oil pan.

### Tunnel runs on to the slanted wall, 1 January

Behind Y 1840 the tunnel ended in a square step, X 133 wide, with two slots for the console's side walls. Both were assumptions. The scan of 31 December (console out) shows the tunnel's top running on to about Y 1860 without a step, and the seat backs ran 16 mm into it.

- Flanks and top now keep the shape they have ahead of it (interior draft 13, 7 mm under the carpet) until they meet the slanted wall: half width 102 mm at Z 300, 94 at Z 330, 88 at Z 360; top of the steel Z 407 from about Y 1845 to Y 1957. Beyond X 80 and behind Y 1860 no scan reaches: there it is the same shape carried on.
- Slots dropped. Seat backs and console (at the old and at the raised height) are clear.
- The tray for the handbrake is unchanged, its rear wall at Y 1874.
- The heat shields beside and over the resonators stay inside the narrower tunnel until they are behind the wall.
