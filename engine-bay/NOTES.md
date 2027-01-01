# Design notes

Written while the parts were drawn, newest first. Folders and pictures named here that are not in this repository hold other people's photos and are not shared.

865 parts of the 1999 BMW M Coupe engine bay (US S52), 2027-01-01. Each part is one closed STL and one STEP file, already in place on the car's shared axes. 552 are modeled in detail, 313 are approximate.

Axes in mm: zero on the ground at the centerline under the front axle, +Y rearward, +Z up, +X the car's left. **The master model moves this whole set down 10 mm, as before.**

## What changed in 4.6.7

**The firewall is redrawn as one clean sheet, and the steering column now has its hole where the column really runs.** 22 parts changed: the firewall, 13 clips and plug holders, the sound mat, four seals, pads and trims on its edge, the strut in front of it, the control loom and the cable of the heater valve. Above 4.6.6, below 4.6.7:

![Firewall before and after](images/firewall-before-after.jpg)

What was wrong: the column's hole had only been placed by eye. No scan and no photo shows that spot. The stretch of draft 4.6 then moved it up by about 15 mm and made it oval, like all the other round holes in the sheet. The interior's older column had been turned onto this hole, so the two seemed to agree. The sheet also had ragged cuts where clips and the cowl cover ran into it.

| Part | Place and size in 4.6.7 (master heights; 10 more in this folder) | How it is known | Error |
|---|---|---|---|
| Line of the steering column | through X 305.5, Y 610, Z 552, direction (0.049, 0.937, 0.347) | interior draft 13.11: measured from the steering wheel in five photos | 15 mm sideways |
| Hole for the column | 58 mm, center of the seat at X 305, Y 594, Z 546 | on that line; the size fits the lower bearing of the interior | size estimated |
| Seat around it | flat, 94 mm wide, square to the column | estimated: the flange of the lower bearing has to lie flat | not known |
| Three screw holes | 6.6 mm, on a circle of 78 mm | from the interior's bearing | not known |
| Hole for the gas pedal cable | 14.6 mm at X 258, Z 575 | from the interior's cable bush | not known |
| Surface, outline, beads, other openings | within 0.1 mm of 4.6.6 outside the seats | as before | as before |
| Top edge | up to 21 mm lower at the outer ends, so it stays under the cowl cover | the cowl cover | estimated |
| Clips and plug holders | 1 to 4 mm further forward, so the base lies on the sheet and only the shank goes through; three moved up 8 to 13 mm, clear of an opening or a hose | which clip sits where is a guess, as before | not known |

Checked: one closed body, 2.4 mm thick. The interior's column tube, lower bearing and inner shaft pass without touching it; in 4.6.6 the bearing and the shaft cut into it. All 22 parts were tested against every other part here.

Still open: the lower edge of the seat reaches back to Y 614, and the driver's floor carpet and foot rest already ran into the old sheet and still do. The steering shaft of interior 13.11 passes the left engine mount arm about 8 mm too low (at Y 41 to 108).

## What changed in 4.6.6

**The engine mounts stood in the wrong place in 4.6.5. Now they stand on the holes of the real crossmember, 6 cm further out and 9 cm further back, and both arms are 10 to 15 percent bigger.** 7 parts changed (`changed-in-4.6.6.csv`). Don't use the arms, the mounts or the engine block of 4.6.5.

What was wrong: the left arm was bolted to a pad that carries the oil filter housing. The real four pads are one bay further back. The arm's photos have no scale of their own, so the wrong pads also made it too small. The right arm had been fitted to that wrong place.

How it was found: [shop photos of the bare front crossmember](https://www.bmwpartsdeal.com/oem-bmw-z3_m-front_cross_member.html) for this car (31112229040). Four of them were matched with a camera each. With the frame bolts on BMW's own points, the two holes for each mount lie at X 327, Y 100 and X 312, Y 70.

| Part | Place and size in 4.6.6 (master heights; 10 more in this folder) | How it is known | Error |
|---|---|---|---|
| Hole for the mount's lower bolt | X 323, Y 100, Z 239 | four shop photos; moved 3 mm inward so that the mount clears the frame rail | 4 mm |
| Hole for the mount's locating pin | X 309, Y 70, Z 237 | the same | 4 mm |
| Mount (11812283798) | 104 mm wide at the rim, 72 mm high, leans inward 17 degrees | [two shop photos](https://www.fcpeuro.com/products/bmw-engine-mount-11812283798), sized from the M10 threads and the two holes | 3 percent |
| Left arm (11811141137) | four bolts 102.5 x 44.5 mm apart, seat at X 299, Y 97, Z 307.5 | [three product photos](https://www.fcpeuro.com/products/bmw-engine-support-left-e36-z3-11811141137); pads from [a photo of a bare S52](https://brentfordracing.com/2019/10/10/bmw-e36-s52-engine-swap-long-block-strip-and-planning/) | 2 to 5 mm on the photos |
| Right arm (11811138249) | four bolts 86 x 61 mm apart, seat mirrored | [two photos of a used one](https://www.ebay.com/itm/174390790553), older number 1136540; the two upper bolt holes in the photo of the bare block | 2 to 4 mm on the photos |
| How far the right pads stand out from the block | 116 mm from the cylinder plane, like the left ones | estimated | not known |
| Two lower bolt holes on the right | from the arm's own pattern; covered in the photo of the block | fitted | about 3 mm |
| Top side of the right arm (scoop, lip, pockets) | after BMW's parts drawing | shape only | not known |
| Wall thickness of both arms (6 mm), heat shield's size | estimated | | not known |

The check that matters: crossmember, mount, arms and block were each measured on their own photos, and together they close within about 4 mm on both sides. In 4.6.5 only the height had been compared, and that was not enough.

**Steering shaft:** the answer given with 4.6.5 no longer holds. The straight line from the column (X 267, Y 389, Z 471) to the rack (X 183, Y -58, Z 319, master heights) now runs through the left arm at Y 40 to 115. The arm's top there is at Z 364 to 380, its underside at Z 349 to 352. The shaft most likely passes over the arm: with a radius of 10 mm its middle has to be at Z 393 or higher at Y 85 to 115. That means its lower end, above the flexible coupling, sits about 35 mm higher than the line assumed. No photo shows this place.

**Place of the engine:** these measurements don't ask for a move either. The left arm alone would like the engine about 12 mm lower, the right one about 16 mm higher.

Checked: every part is a closed body, and the new parts were tested against all others here and against the underbody's steering rack, front pipes and suspension. Only the crossmember's own seat and one nut beside it still have to follow. The photos belong to other people and are not stored here.

## What changed in 4.6.5

**Corrected in 4.6.6: the places and sizes of the arms and mounts in this section are wrong.**

**Both engine mount arms are redrawn as the real castings, the mounts stand where the arms put them, and the washer hoses reach the nozzles on the hood.** 18 parts changed (`changed-in-4.6.5.csv`).

- **`engine-mount-arm-left` (BMW 11811141137), `engine-mount-arm-right` (11811138249):** they were plain wedges. Now they are hollow castings with their flanges, tabs, pockets and openings.
- **`engine-mount` (11812283798):** redrawn after BMW's drawing, upright, center at X 262.8, Y 8.9 on both sides, rubber body Z 264 to 337. It used to lean, 5 mm further in and 23 mm further back. **The seat in the front axle carrier has to follow.**
- **`engine-mount-arm-bolts` (07119901314, M8 x 26), `engine-mount-nuts` (22116779973, M10), `engine-mount-heat-shield` (11811138228):** redrawn at the new places. The lower nut was missing, and the heat shield used to float.
- **`engine-block`:** eight tapped holes, and a flat seat with two pads for the right arm.
- **`washer-hose`, `washer-hose-tee`, `washer-valves`, `washer-hose-elbow-left`, `washer-hose-elbow-right`:** the hose used to end under the cowl cover. It now runs from the hood hinge on the right under the hood to both nozzles.
- **`right-harness` with straps and tag, `washer-hose-main`, `washer-hose-rear`:** lowered behind the strut tower (wiring up to 13 mm, hose up to 24 mm), because the closed hood pressed on them.
- **`cowl-panel`:** the three holes made for the old hose way in 4.6.3 are gone.

**How sure is it?**

| What | How it is known | Error |
|---|---|---|
| Shape and size of the left arm | [three product photos](https://www.fcpeuro.com/products/bmw-engine-support-left-e36-z3-11811141137), one matched camera each | 2 to 4 mm |
| Place of the left arm | four bolt pads in a photo of a bare block, 91 x 45 mm apart; the seat for the mount then comes out within 3 mm of the height found from the carrier | about 3 mm |
| Shape of the right arm | [two photos of a used one](https://www.ebay.com/itm/174390790553), older number 1136540, same engine family | about 1 mm between the two photos |
| Overall size of the right arm | the photos have no scale; fitted between block and mount | about 10 mm |
| Scoop, lip and pockets on top of the right arm | [BMW's parts drawing](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/engine/engine_suspension_damper.html), shape only | not known |
| Where the right arm bolts to the block | fitted; no photo of that side of the block | not known |
| Wall thickness of both arms (5 mm) | estimated | not known |
| Rubber mount and heat shield | shape from BMW's drawing, size from the gap between carrier and arm | about 5 mm |
| Both nozzles | measured by the whole-car model (X 280 left and right, Y 358.8, Z 849 in this folder's heights) | see there |
| Way of the hose under the hood, place of T-piece and valves | estimated, follows the underside of the hood | not known |

**Steering shaft:** with the real arm, the straight line from the column to the steering rack passes under the left arm, between arm and front axle carrier. It clears the arm's lower rear edge (X 199, Y 25, Z 370 in this folder's heights) by 12 mm, measured to the middle of the shaft. So the shaft has to be thin there, or sit lower. No photo shows this place.

Checked: every part is a closed body, and every new part was tested against all others. Nothing bites into the arms, the mounts or the closed hood. The photos belong to other people and are not stored here.

## What changed in 4.6.4

**Both inner fenders and the front panel are redrawn as clean pressed sheets, and everything that sits on them was fitted again.** 90 parts changed, 2 of them are new (`changed-in-4.6.4.csv`).

- **`front-apron`, `front-apron-right`:** each is one sheet on an even 1.25 mm net. Before, the tower followed the scan, the outer strip was welded on, and every clip had left a ragged cut. New: round holes, a flat seat for the front panel, the outer wall along the wheel arch with 21 spot welds, and the front wall behind the headlight with its two beads.
- **`front-panel`:** same shape as before within 0.15 mm, with flat seats under its four outer bolts and round holes.
- **`panel-bolt`, `panel-bolt-front`, new `panel-bolts-right`, new `panel-clip-nuts`:** the bolts were tilted by about 45 degrees and the right pair was missing. All four sit flat now, each with its clip nut.
- **`fender-harness`, `fender-cable` and their clips** lay up to 4 mm inside the metal. They rest on it now.
- **`harness-clip`** sat 2 cm under its loom, half inside the sheet. It is redrawn as a strap over the loom with a bolted foot.
- About 60 clips, plugs, nuts and brackets were seated on the sheet or trimmed flush. Pins and stems go through round holes.
- A raised ring without any purpose on the left inner fender is gone.

**How sure is it?**

| What | How it is known | Error |
|---|---|---|
| Outer edge and fold along the wheel arch, seat of the front panel, bolt places, beads, spot welds (left) | two photos of other cars with the front fender off, one matched camera each | about 4 mm |
| The same on the right | the left side mirrored; no photo | not known |
| Strut towers, place in the car | nine photos of a like car with its hood open, scan of this car | 3 to 6 mm |
| Bolt head and washer | one of the two photos | about 1 mm |
| Shape of the clip nuts, length of the bolts, sheet thickness (drawn 3 mm) | estimated | not known |

**Found, not changed:** low in the front wall both photos show a round hole of about 20 mm (X 637, Y -358, Z 545), and the wall goes on toward the middle to about X 576. In the model the cap of the low beam and the washer tank stand there, so that part is not drawn. One of them is off by about 1 cm.

Checked: every part is one closed body or a set of closed pieces, and nothing bites into the new sheets any more. The two photos belong to other people and are not stored here.

## What changed in 4.6.3

**The cylinder head is redrawn all round, and everything that touches it follows.** 93 parts changed or are new, 2 are gone (`changed-in-4.6.3.csv`).

- **`cylinder-head`:** the front corner with the tower of the chain tensioner; an underside with six combustion chambers, flat squish areas and the holes of the deck; an intake side whose flange leans 27.5 degrees; the valley with six spark plug tubes; the rear end with its caps and plugs.
- **`valve-cover`:** one piece from the front edge over the timing chains to the rear, with eleven bolts, washers and rubber rings. Its ribs, clips and pins are exact bodies, 1.8 to 3 mm thick. The separate front cover of earlier versions (`timing-cover`, `timing-cover-bolts`) does not exist on this engine and is gone.
- **New: `valve-cover-gasket`, `valve-cover-plug-gaskets`:** the rubber loop in the rim of the cover, round every bolt and the two half-round tongues at the back, and six rings at the spark plug wells. BMW sells them as one set.
- **Ignition coils:** the plate sits 12.6 mm lower, on two rubber mounts with studs. Ground strap and screw are new.
- **`intake-manifold`:** feet, flange, injector seats and seal grooves are drawn clean on the leaning face of the head. The lumps of the scan in the tubes' roots are gone.
- **`lower-timing-case`, `timing-chain-tensioner`, `head-gasket`, `chain-housing-nose`, `cam-adjuster`:** follow the head. The tensioner screws into the head, not into the timing case.
- **`heater-outlet`:** a cast elbow with its bolts at the back of the head. The hose and its clamp meet it.
- **New at the head:** `cylinder-head-front-plug`, `-side-plug`, `-rear-plug`, `-rear-plug-ring`, `-core-plug`.
- **New: `oxygen-cable-shield`** (BMW 11 78 1 744 154) with its bolt M6 x 12.
- **`engine-block`:** the six connecting rods cut 0.1 cm3 each into the crankcase. They have about 1 mm of room now.
- **`cowl-cover`:** the waves are gone. Rear edge, tray and slopes are each one smooth surface; the round recess at the middle wiper spindle is drawn on purpose. Clips, flange and grilles moved with it.
- **Edges:** head, valve cover, lower timing case and intake manifold had edges with a fine saw tooth, left by the way they are computed. They are sharp now.

**How sure is it?**

| What | How it is known | Error |
|---|---|---|
| Head: bolt and stud places, chambers, deck outline | photos of a bare head and of the block, one matched camera each | about 1 mm |
| Head: front corner, intake side, rear end, top | five photos, one matched camera each | about 2 mm |
| Valve cover: outline, steps, bolts, necks | three photos of an S52 with its stock cover | 2 to 3 mm |
| Heater outlet | two photos of the rear corner | about 2 mm |
| Lean of the intake flange | the faces of bare studs and nuts in two photos | about 1 degree |
| Height of the manifold's stud bosses (26 mm) | nuts that stand 40 mm off a bare head | about 3 mm |
| Guide shield: outline | BMW's drawing, scaled on its bolt holes. Drawn weight 0.042 kg, listed weight 0.043 kg | about 2 mm |
| Guide shield: how far it leans back, its lower end | estimated, no photo shows it in place | not known |
| Water passages, port roofs, depth of pockets, inside of the valve cover, cutouts for the rods | estimated | not known |
| Way and cross-section of the valve cover's rubber gaskets | reasoned from edge, bolts and tongues | not known |
| Small screw plug beside the tensioner, ground strap's way, washer hoses' way | assumed | not known |
| Size of the oil sticker | made to fit its flat field | open |

Checked: none of the changed parts runs into another, apart from threads, press fits and contact faces. Crankshaft, rods, camshafts, trigger wheel and valves were moved through a full turn: nothing touches head, block or valve cover. The camshafts still graze their bearing ledges by 0.05 cm3, as before. Every part is one closed body or a set of closed pieces.

**Found, not changed:**

- **Place of the engine in the car: checked again after 4.6.4, evidence mixed, not moved.** The valve cover lies about 12 mm too low and 10 mm too far forward in four photos, and the oil pan seen from below points the same way. The crankshaft pulley in that same photo points the other way, and after such a move the fan would touch its shroud. Settles it: the gap between fan blades and shroud at the top and at one side, or a scan from below. Numbers: `source/engine-place-in-car.txt`.
- BMW gives the head 140 mm in height; here it is 138.6.
- The deck of the head ends 4 to 5 mm behind block and gasket.
- The fuel damper and a fuel line press up to 8 mm into the top of two intake tubes.
- The engine's heater hose still touches the heater valve and one cable clip (0.3 cm3 each), as in 4.6.2.

Photos and drawings, to look at rather than copy: [S52 built and bare, many sides](https://brentfordracing.com/2019/10/10/bmw-e36-s52-engine-swap-long-block-strip-and-planning/), [bare head of the same family](https://brentfordracing.com/2020/06/30/bmw-e36-m50-s50-m52-s52-high-performance-head-rebuild-upgrade/), [guide shield](https://bmwpartsdeal.com/parts/bmw-guide_shield-11781744154.html), [names of the oxygen sensor fixings](https://leebmann24.com/li/en/component/lambda-probe-fixings-116071).

## What changed in 4.6.2

**The exhaust side of the engine is real now.** Until 4.6.1 it was a guess: bent tubes after the scan, 12 studs, and ports that only joined two holes. Nine parts are redrawn, four are new, two are gone (`changed-in-4.6.2.csv`).

- **`cylinder-head`:** six exhaust ports that fork to their two valves, one flat flange over all six, 24 stud holes, ribs, cast lattice, bolt bosses and oil return holes on the exhaust side. Its rear end was 8 mm short. The intake side, the ends and everything for camshafts and valves are as before.
- **`exhaust-manifold-front`, `exhaust-manifold-rear`:** redrawn from photos of BMW's own parts 11 62 1 744 250 and 251. Each has one flange plate 263 x 52 x 11 mm, three tubes of 42.5 mm that run into a collector of 48 to 49 mm, a round weld seam, a threaded boss and a triangular outlet with three bolts.
- **`exhaust-manifold-studs` (new name, 24 studs M7 x 42), `exhaust-manifold-nuts` (24 copper plated nuts):** there were 12 of each in one file.
- **`exhaust-gaskets`** with all ports and holes, **`exhaust-outlet-gaskets`** (new), **`exhaust-flange-bolts`** (six M10 x 40).
- **`exhaust-manifold-plugs`, `exhaust-manifold-plug-rings`** (new): two M14 x 1.5 plugs with copper rings. BMW lists them for this car's manifolds. The only holes of that size lead into a flat air channel between ports 2 and 3 and between 4 and 5, so they are placed there. Reasoned, not seen.
- **`valve-guides`:** the exhaust guides end at the roof of the new ports.
- **`engine-block`:** a 5 mm plate that stuck out 32 mm on the exhaust side was a modeling error and is gone.
- **`ac-compressor-switch`:** moved 10 mm outward and 20 mm forward to clear the manifold. Its place is still a guess.
- **Dropped:** `horn-left`, `horn-bracket-left`. The whole-car model has its own pair of horns.

**How sure is it?**

| What | How it is known | Error |
|---|---|---|
| Stud holes, flange plate, port openings | measured in photos, one matched camera each | about 1 mm |
| Tubes and collector, rear manifold | outline in three photos | median 0.5 to 1 mm |
| Tubes and collector, front manifold | outline in two photos | 1 to 2 mm; the outlet up to 5 to 10 mm in one of them |
| How far the front neck stands from the block | scan of this car and the room beside the block | about 8 mm either way |
| Exhaust side of the head | two photos of bare heads | about 1 mm |
| Mouth, floor and throats of the ports | a look into a stock port | about 1 mm |
| Roof of the ports, guide bosses inside them | estimated | not known |
| Wall of the tubes 2.2 mm, outlet plate 15 mm, gaskets 1.5 mm, weld beads | estimated | not known |
| Threaded boss beside each outlet | seen. The front oxygen sensors sit there: BMW lists them with the engine, and its drawing of the pipes has openings only behind the catalysts. The sensors are in the underbody set (`oxygen_sensors_front`) | |
| Guide shield for the sensor cables, BMW 11781744154 | modeled in 4.6.3 | see there |

Checked: the new parts run into none of the others, apart from threads and press fits. Crankshaft, rod 1, camshafts, trigger wheel and valves were moved through a full turn: nothing new touches. Rod 1 still grazes the block by 0.1 cm3, as in 4.6.1. Every part is one closed body or a set of closed pieces.

**For the underbody:** both outlets have moved, the rear one by about 11 cm to the rear. Numbers in this set's heights (the master lowers them by 10 mm):

| Outlet | Center of the face | Direction out | Bolts |
|---|---|---|---|
| front | -148.0, 206.6, 286.9 | -0.152, 0.480, -0.864 | -133.0, 171.6, 264.8; -120.2, 238.2, 299.6; -190.9, 209.9, 296.3 |
| rear | -213.1, 368.3, 321.7 | -0.006, 0.454, -0.891 | -257.1, 366.2, 320.9; -189.2, 335.5, 304.8; -193.1, 403.3, 339.4 |

The pipe's flange starts 1.5 mm further out, after the gasket. Threaded bosses (M18): front at -152.7, 185.4, 348.4 pointing 0.404, 0.402, 0.822; rear at -187.0, 358.2, 366.6 pointing 0.938, 0.309, 0.160.

**Found here, changed in 4.6.3:** the front exhaust corner of the head reaches about 27 mm further out, over the chain tensioner.

Photos, to look at rather than copy: [rear manifold](https://www.bmwpartsdeal.com/parts/bmw-exhaust_manifold_rear-11621744251.html), [BMW's list for the exhaust manifolds](https://www.bmwpartsdeal.com/parts-list/1999-bmw-323i-convertible_e36/engine/exhaust_manifold.html), [bare S52 head and block](https://brentfordracing.com/2019/10/10/bmw-e36-s52-engine-swap-long-block-strip-and-planning/), [head rebuild, same family](https://brentfordracing.com/2020/06/30/bmw-e36-m50-s50-m52-s52-high-performance-head-rebuild-upgrade/), [gasket](https://www.fcpeuro.com/products/bmw-exhaust-manifold-gasket-e36-11621744252), [stud kit](https://www.turnermotorsport.com/p-348631-m50m52s50s52-6-cylinder-head-to-exhaust-manifold-stud-nut-kit/), [flange made for this head](https://www.turboloch.com/Flansch-Abgaskruemmer-BMW-M50-10mm-14571-Edelstahl_1). None of them is stored here. Cameras and measured points: `source/draft-4.6.2/photos/exhaust-manifold-measurements.json`.

## What changed in 4.6.1

Seventeen parts, same day as 4.6. No name changed. Everything else is as in 4.6.

- **`cowl-cover`:** a thin lip now runs from its front edge up under the rubber seal, along the whole width. Before, painted metal showed between cover and seal, which no photo has. The STL file of 4.6 also had spots thinner than half a millimeter; they are 2 mm or more now, apart from a few trimmed edges.
- **`cowl-panel`, `cowl-pads`:** the painted edge stands in the slot of the seal and carries it. It ended up to 2 cm below the seal before. The three foam pads sit on its front.
- **`air-duct`:** openings for the aiming parts of headlight 3.2, front edge set back by 12 mm. That half is hidden and was a guess already.
- **`front-apron`, `front-apron-right`:** small notch at the outer aiming wheel. **`lamp-cable`:** led round the aiming drive. **`plug-box-right`, `plug-box-plugs-right`:** 9 mm back and 10 mm up, clear of the turn signal's cable; their place is a guess.
- **`heater-pipe-seal`:** oval instead of round, with its two holes on the pipes of the dashboard set 7.2. Its lips are a guess.
- **`front-duct-cover`:** 1 cm narrower on its outer side and 4 mm higher, 3 mm clear of the final bumper.
- **Inside the engine, six parts:** the crankshaft, rods and camshafts were turned once round and compared with everything that stands still. `oil-pump` is scooped out where connecting rod 1 and the crankshaft pass (they ran up to 11 mm into it), its cover bolts moved round (`oil-pump-bolts`), `flywheel-bolts` are 10 mm shorter, `bearing-ledge-intake` and `bearing-ledge-exhaust` have pockets for the cam lobes, `cylinder-head` one for the trigger wheel. Nothing runs into anything now, apart from the chains, which stand still in the files. The depth of the oil pump is not certain: its photo was taken straight from below.

Checked: none of the 848 parts touches a headlight of the set in `../lights/car/` (this set lowered by 10 mm), and the parts outside the engine press into their neighbors by less than 0.2 cm3.

## What changed in 4.6

Nine photos of a like 1999 car with its hood open were each matched with a camera, and the whole model was laid over every one of them. **The bay was about 3 cm too long between the hood lock rings and the cover under the windshield, and tilted by about 1 degree.** The scan it was built from stretches about 2.5 percent along the car there. So nearly every part moved a little and all files are new; one part is new, five are gone.

- **Length and tilt.** Front panel, radiator, towers, firewall and the cover under the windshield sit where the photos put them, and between the final hood, side gills, side panels, bumper and windshield of the master model.
- **Engine 16 mm higher at its front end, 9 mm at the gearbox flange, and its top 3 mm further back.** It now falls 2.9 degrees to the rear, not 2.27. Crankshaft axis in the master's heights: X -6, Z = 335.5 - 0.0501 x (Y - 75). At the end of the gearbox the change is 3 mm. This settles what 4.5.1 left open: photos and scan agree on it.
- **Intake manifold** redrawn from lines measured in three photos at once: deep valleys between the six tubes, arched tubes, slanted rear wall, thin ribs. The scan had filled the valleys.
- **Front panel** has its real openings, depressions, folded rim and bolts, different left and right. It stays yellow; it is black on the photo car.
- **Washer tank** with its new outline and its filler neck 5 cm from where it was.
- **Coolant tank** with its wide grooved collar, light lower half, taller cap, and a black plastic vent screw instead of a brass one.
- **Oil filler cap** with six rounded grips and a dome, collar round it in the engine cover, dipstick and its tube moved.
- **Inner fenders and strut towers** smoothed again and closed, wiring on the left fender redrawn along its line in this car's scan.
- **Cover under the windshield** with a new front edge and seal line. In one piece with its two intakes.
- **Five parts dropped**, because the photos show that they are not there or belong to another part: `cowl-intake-hood`, `cowl-intake-rim-left`, `cowl-intake-rim-right`, `cowl-intake-screws`, `washer-tank-mark`.
- **Crankcase vent pipe** redrawn from its line in four photos: 2 cm higher and 17 mm thick, with quick lock, elbow and bellows. New beside it: `front-conduit`, a ribbed conduit behind the camshaft adjuster. The oil line's hose is shorter, because the scan had run the two together.
- **Control unit box:** rim, seal, lining and plugs about 3 cm higher. The seal's line was measured in four photos. The underside of the final hood now passes 15 to 22 mm above it all round (28 to 59 mm before), which confirms the height.
- **Cooling fan:** the copper strap of its frame passes under the lip of the front panel.
- **Colors:** straps of the cable duct are painted black, not bare metal.

`changed-in-4.6.csv` lists what was redrawn. The nine cameras are in `../overlay-check/cameras/open-hood-nine.json`.

How well it fits now: median 3 to 6 mm between model and photo at about 150,000 matched points (4.5.1: 11 to 18 mm). The ninth photo was used only as a check. A measured camera is good to about 2 mm, so what is left is partly the cameras, partly this car being a different one.

**For the neighbors:** the oil pan now has about 12 mm more room above the crossmember, and the engine mounts sit about 12 mm higher, so the seats of the underbody have to follow. The headlight holders moved with the front panel, about 4 mm toward the middle, 10 mm back and 12 mm up.

**Different on the photo car, kept as this car's scan shows them:** yellow front panel, narrower radiator seal, gray-brown intake, camber plates, end of the secondary air pump.

**No photo or scan shows these:** everything listed under "What is still approximate" below, first of all the exhaust side (until 4.6.2), the engine from behind, the underside of the intake and of both engine covers, and the inside of the relay box.

## What changed in 4.5.1

15 parts are redrawn (`changed-in-4.5.1.csv`), none is new or gone, no file name changed. They were the open differences from the photo comparison of 4.5. The table `../overlay-check/views/engine-bay.csv` now has 84 rows: 57 fixed, 16 where the photo car simply differs, 2 that the photos cannot decide, 9 open.

- **Stock airbox:** horn, crease and the flat arm lie within 3 to 5 mm on two photos taken from different sides (the horn was 4 to 17 mm too wide). The collar at the air meter has its two double rings and the catches of the wire clips.
- **Washer hoses:** they ran between strut tower and engine. They now lie on the wiring along the outer fender, pass outside the control unit box and end at the hood hinge, near X -718, Y 410, Z 776. The rear hose dives behind the strut tower and is cut short there.
- **Seal of the control unit box:** round bead on top, ribbed skirt down the outside. The fender wall has an upright edge that carries it.
- **Steel vacuum pipe:** crosses the front of the engine below the front cover, as the photo shows. The way round the right corner of the head is hidden and guessed.
- **Front cover:** lower lip up to 6 mm further forward, between the scan (about 9) and the photo (about 0).
- **Lower cross member of the front panel:** its lower edge is 17 mm higher and sits on the undertray, which it ran into before.

Checked: every changed part is one closed surface with fewer than 20,000 triangles. Overlaps between these parts and their neighbors are 0.05 to 0.16 cm3, where they press together.

**Left as it was in 4.5.1 (changed in 4.6):** the height of the engine. The scan of this car puts the engine's front about 8 mm higher and 5 mm further forward than drawn (front cover, thermostat housing and alternator agree, 1.3 mm left over), and the photo from the front points the same way. The fan shroud's ring does not. The oil pan and gearbox against the floor hint that the floor, crossmember and rails belong lower instead. A tape height from the ground to the floor pan settles it. Until then the camshaft adjuster and the vacuum pipe sit about 8 mm lower than in the photo.

**Still open:** seam of the front sheet (Y 240 in one photo, 156 drawn), front seal of the cover under the windshield (photo 475 to 485, scan 498, drawn 488), height of the round end plates below the front panel, oil pan against the crossmember, lower run of the air conditioning hose. Windshield edge, horns and crash tubes belong to the master car.

**Different on the photo cars, kept as this car's scan shows them:** end of the secondary air pump (raised letters here, a round disc there), wiring in the control unit box, ribs of the engine conduit.

## What changed in 4.5

18 parts are new, 2 are gone, 296 are redrawn or moved and 564 have a corrected color (`changed-in-4.5.csv` lists them). Every reference photo was matched with a camera, the model was drawn over it from the same spot, and each difference was measured. All 81 comparisons are in `../overlay-check/views/engine-bay.csv`: 52 fixed, 17 open, 12 where the photo car simply differs. Before-and-after pictures:

How well the photos fit: engine bay from the front 2.6 mm, straight down 4 to 5 mm, hood up 5.7 mm, the disassembled engine 1 to 5 mm (medians). Known sizes that carry the measurements: strut tower studs, bore 86.4, stroke 89.6, cylinder spacing 91, deck height.

- **No more visible polygons.** All curved surfaces are drawn again at higher resolution. Large flat triangles of the sheet metal are split, because the 3D page outlines them otherwise.
- **Colors.** The metals had the warm light of the scan in them. They are neutral now, the hoses and looms black, the engine covers black.
- **Intake manifold:** front end was 14 mm too long, the runners up to 18 mm off. Slots, webs, ribs and flange follow two photos.
- **Belt tensioners:** both were the wrong kind. They are hydraulic, with a strut.
- **Block:** 12 mm too long, cylinders 7 mm off. **Head:** ports 35 mm off, thermostat flange 30 mm off. **Carriers of the camshafts:** were flat, now lean 19 degrees. **Timing chains:** 17 mm off, crankshaft sprocket has 15 teeth, not 22.
- **Oil pan:** 25 bolts 61.5 mm apart (was 28 at 41 mm), stepped front, pocket for the pump, 12 to 15 mm deeper bulge. **Lower timing case:** a deep casting, was a flat plate. **Upper timing case and valve cover:** front ends redrawn.
- **Brakes:** reservoir was 20 percent too small and 2 cm too low. Booster and master cylinder lean 18 degrees up to the front, they were level.
- **Smaller:** fuse box lid with its ledge, dipstick ring 35 mm higher, upper hose 42 mm thick (was 49), open arch of the fan shroud, white end bars of the radiator, coolant hose no longer runs under the crankshaft pulley, washer tank creases.
- **Sheet metal:** inner fenders roll over at their upper edge and have their folds, spot welds and holes.
- **Cover under the windshield** redrawn after six photos, with the hood of its air intake and the lip at the glass. It fits the corrected windshield; `cowl-4.5/` is the hand-over set.
- **New parts:** gaskets, studs, sleeves, seals and plugs of the engine, element of the oil filter, struts of the belt tensioners, pressure pipe of the steering pump, end bars and clips of the radiator.
- **Engine covers and washer tank are on by default.**

**Only on the photo cars, not copied:** aftermarket pistons, rods and studs, the magnesium valve cover and the longer intake of the disassembled engine, black front panels, A/C labels.

**Photo and scan disagree:** the engine's slope (about 4 degrees in the scan, 2.27 drawn after BMW's manual) and the height of the coolant tank cap (14 mm apart, 8 mm left open).

**Open after 4.5:** see 4.5.1 above.

## What changed in 4.4

25 parts are new, 43 are redrawn or moved, 3 are gone (`draft` in `parts.csv` says 4.4). The source is three photos of like M Coupes from the internet, seen on 2026-12-29: across the front of the engine, the whole front with the hood open, and the electric fan close up. `photo-parts-2026-12-29.csv` lists every part in them, with BMW's number, the file here and what became of it (114 entries, plus 9 for hidden parts that belong to them). The photos themselves are not stored here.

The camera position of each photo was worked out from parts that the scan of this car fixes. Where the photo car and the scan differ, the scan wins.

- **Electric fan** sat about 8 cm too far back, 6 cm too low and was too small. Grille, blades, ring, motor and holders are redrawn, with BMW's intermediate ring. The bent steel tube in front of it is new in shape, with its welded strap, bracket and bolt.
- **Front panel** has its ledge, steep front wall, round recesses and holes, plus the sheet under its front edge, the two upright stays and the lower cross member. The rings of the hood locks lie flush now.
- **Three wrong names corrected.** The parts taken for hood stops are the mounts of the condenser: screw, sleeve, rubber grommet and nut. The ones taken for headlight knobs are the threaded hood stops. The six small plugs at the lock rings are the Torx bolts of the hood locks.
- **Condenser** moved 17 mm rearward onto those mounts. A pale hooked bracket on each side is new; the scan shows it too.
- **Cam adjuster** redrawn: housing with bolted pad, solenoid with its cable, bent lifting eye, oil line with hollow bolt and copper rings. The silver casting behind it was an open gap before.
- **Front cover of the engine** has its open mouth with three fins, bolt pocket and rim. The oil filter cover has its eight hollows.
- **Washer tank** redrawn and shown by default, with cap, strainer, pump, seals, level switch, foam pad, push button and corrugated guard. This car has one; it is only not in use. The outline was measured from two photos at once and lines up with both within 5 to 10 mm; it holds about 4.8 liters inside. Hidden and guessed: the underside, which follows the wheel housing, the place of pump and level switch in the lower part, and the way of the two new hoses (to the hood and to the rear window). Its STEP file is made of flat faces.
- **Loose ends.** The two fuel hoses between the intake pipes, the two conduits at the round diagnosis plug, the ribbed conduit beside the cam cover and the thick conduit from the cable duct stopped in mid-air where the scan loses them. They now lead on to where they belong; those last stretches are a guess.
- **Smaller:** worm clamp on the upper radiator hose, quick connector and bellows of the vent pipe, cover and rivet of the hood's safety catch, two air conditioning lines moved clear of the condenser.
- **New option:** the oil sticker on the front cover, in the group "stock parts missing on this car", off. The scan shows none on this car.
- **BMW numbers** added or corrected for about 60 parts. `intake-boot` had the number of the airbox suction tube.

**Only on the photo car, not copied:** front panel painted black, stock strut tops, plastic engine covers on, a wider radiator seal.

**Could not be identified:** the pale brackets beside the condenser mounts and the fan's steel tube (drawn, number not found), a thin cord at the coolant tank's vent screw, a brown collar under the cam adjuster's hollow bolt, a bright round housing behind the oil filter.

## What changed in 4.3.1

The dryer of the air conditioning moved 15 mm toward the middle of the car and 8 mm back, with its clamp, bracket, screws, both pipe ends and service valve (8 parts, marked 4.3.1 in `parts.csv`). It ran 5.4 cm3 into the master model's `front_brake_funnel_right` and now has 7.5 mm to it. Both places are estimates: no photo or scan shows this corner.

## What changed in 4.3

No part is new or gone, no file name changed. 285 parts have new files: `draft` in `parts.csv` says "moved in 4.3", or 4.3 where the shape changed too.

- **The engine slopes 2.27 degrees to the rear instead of 4.** At 4 degrees the crankshaft did not line up with the gearbox. BMW's repair manual for this engine works through an example with the engine at 2 degrees 16 minutes and the driveshaft at 2 degrees 6 minutes, and says the bend at the joints should be as small as possible ([page](https://workshop-manuals.com/bmw/3_series_e36/m3_s52_sal/2_repair_instructions/26__propeller_shaft/11__propeller_shaft_assembly/3_ra__balancing_propeller_shaft/page_999/)). It is an example, not a specification.
- **What the scan says.** The valve cover in the detailed scan falls about 4 degrees, which is where 4.2 had its slope from. The two phone scans of this car disagree with each other by several degrees in places, so they cannot settle a difference of two. At 2.27 degrees the top of the engine lies 4.6 mm (median) from the scan, against 3.4 mm before; four in five points stay within 10 mm in both.
- **What moved.** The engine and everything bolted to it turned as one about the valve cover: 8 mm up at the back of the cover, 7 mm down at its front, 10 mm up and 8 mm rearward at the rear end of the crankshaft, 9 to 12 mm down at the front pulley. Hoses, cables and engine mounts keep their end on the body and follow at the engine. The body, radiator, firewall and frame rails did not move.
- **Alternator and engine fan** were drawn level in 4.2, about 4 to 5 degrees off the crankshaft. Their shafts are parallel to it now. The fan sits on the axis of the water pump, 10 mm further forward, clear of the upper radiator hose, and its blades are trimmed to leave about 4 mm to the shroud. The fan's real diameter was never measured.
- **Oil pan:** the rear rim ends 151 mm below the crankshaft, to clear the cross tube of the underbody.
- **Trimmed for clearance:** timing cover under the coolant tank, intake boot at the air meter, engine mount under its arm. The two air conditioning hoses at the compressor were drawn again.

## What changed in 4.2

215 parts are new, 52 are redrawn or moved, two are gone. `draft` in `parts.csv` says 4.2, or "moved in 4.2". The list to work from was BMW's parts list for this car, compared row by row with the model. BMW gives the parts and their numbers, almost never sizes, so most of the new parts are marked approximate.

- **Windshield wipers** (`wiper-*`, 32 parts): motor with gearbox, plug and label, frame tube, crank, two rods with ball joints, levers and spindles with their seals. They sit under the cover below the windshield. The blower moved 20 mm toward the car's right and 6 mm back to make room, as on the real car.
- **Inside of the engine** (63 parts): crankshaft with bearings, flywheel, rods, pistons with rings and pins, both camshafts, 24 valves with springs, seats, lifters and keepers, the three chains with guides and tensioners, the cam adjuster, oil pump with pickup, oil deflector and spray nozzles. Main sizes are BMW's (bore 86.4, stroke 89.6, bore spacing 91). It was turned through two full crankshaft turns on its own 3D page: pistons, rods, valves and counterweights clear each other and everything fixed. The oil pump, the spray nozzles and the piston skirts were trimmed after the first try, because the crankshaft hit them.
- **Engine block and cylinder head** drawn again, with real bores, water jacket, ports, combustion chambers and bolt holes, so the inside parts fit.
- **Outside of the engine**: starter motor, crankcase vent valve with pipe and hoses, intake supports, lower intake cover, vacuum pipe and valve, knock, oil, coolant, camshaft and crankshaft sensors, rear crankshaft seal and cover.
- **Engine bay**: 13 relays, a bridge plug and their sockets, second horn, control unit and brackets of the ABS, brackets for alarm, cruise control, air cleaner, air pump and pipes, radiator supports and buffers, front wall struts, air conditioning dryer with pipes and service valves, washer pump and valves, drain hoses.
- **Coolant tank corrected.** 4.1 had a narrow box. The tank is white, wide at the top (136 mm in the scan) and flares toward the engine, with a black welded top, and the vent screw sits beside the cap. It is now drawn from photos of the loose part, placed by the scan, with its hose and return hose. The fan shroud has the cut-out for it.
- **Two parts had the wrong name.** `front-loom` and `front-loom-bellows` were not a cable sleeve but the crankcase vent pipe. They are now `vent-pipe`.
- **Timing cover shoulder** was up to 20 mm too high, and one air conditioning hose joined the wrong pipe. Both follow the scan now.
- **Radiator end tanks** are two different parts now: `radiator-end-tank` (left) and `radiator-end-tank-right`, which has the hose outlets.

## What changed in 4.1

48 parts are new and 13 are redrawn. `draft` in `parts.csv` says 4.1 for all of them.

- **Heater blower** (`blower-*`, 28 parts): housing with an air mouth at each end, cover with its two nylon straps, two fan wheels, motor, wiring, and the resistor that sets the fan speed (BMW 64116912633) with its three wire coils, contacts and heat fuse. It sits under the cover below the windshield, not in the cable duct behind the engine. It replaces the dashboard set's `dash_blower_*` stand-ins.
- **Eight push clips** of that cover (BMW 51718195811), each as a plate with a split barrel and a T-shaped pin, eight rubber grommets (51718186501), and the metal edge that they press into.
- **Cover under the windshield** drawn again: the whole surface from the scan, one even rear edge about 9 mm under the glass, the recess for the wiper, eight clip pockets, both air intakes and the two closed mesh patterns. The hole for the middle wiper moved to X 74, Y 526, where a like car's photo has it.
- **Air intakes**: rims, end walls and screws, and a right mesh of its own (the left one used to be mirrored).
- **Parts that ran into each other** got real seats and clearances: engine fan, engine block, pump and compressor brackets, air meter elbow, brake master cylinder, timing cover, firewall insulation and two plugs.

## What changed in draft 4

166 parts are new, 53 are redrawn and 42 moved a little to fit them. `draft` in `parts.csv` marks them.

- **Sheet metal is drawn as clean pressings.** Front panel, both strut towers and inner fenders, and the fenders behind the towers no longer follow the ripples and dents of the scan. The scan gives size and place only. The six pressed ribs on each tower top are real and stay.
- **Camber plates** are redrawn from the sharp part of the scan, on the right side, and tilt with the towers. The left and right scale plates are separate parts, because the numbers read the other way round.
- **Heater valve.** The unknown round valve behind the engine is the heater valve (BMW 64118375443). It now has its coil, body, bracket, rubbers, plug, hoses and clamps (`heater-*`).
- **Air conditioning at the firewall**: two pipes, their plate, ring and screws, from the scan (`ac-firewall-plate`, `ac-suction-pipe`, `ac-liquid-pipe`, `ac-pipe-*`). The hose from the strut tower now runs to them in one piece.
- **Firewall** is a shaped panel instead of a flat sheet: at Y 494 above about Z 695, at Y 562 below about Z 640, with openings for the heater pipes, air conditioning pipes, brake booster and wiring, and an insulation mat in front.
- **Engine front**: water pump, belt tensioners, pulleys, steering pump, compressor with clutch, both belts, lower timing case and vibration damper, from the drawings in BMW's repair manual.
- **Lower engine**: block, head, oil pan, two exhaust manifolds, engine mounts and arms. Real features and main sizes, but no scan or photo of this engine from below.
- **Frame rails** have a drawn section, bumper flange and engine mount pads instead of plain boxes. There is a left and a right one.
- **Small parts from BMW's parts list**: 28 cable holders, 17 plug holders, insulation buttons, caps, fuse carriers, plug boxes, fan holder, headlight caps, washer hose fittings.
- **Cover under the windshield** with both grilles, from the scan and a listing photo.
- **Lower radiator hose** used to end inside the end tank. It now meets an outlet on the back of the right tank.
- **Washer tank** with cap, button and strainer, then as an option (since 4.4 redrawn and always shown).

## Files

- `parts.csv`: every part, with side, color, material, detailed or approximate, source, option group and notes. New columns: `replaces` (the stand-in in the master model that the part takes the place of, two names split by a semicolon), `bmw_number` and `catalog_folder`. `pieces` says how many separate bodies a file holds. Parts marked "left with mirrored right" are drawn once, for the left.
- `photo-parts-2026-12-29.csv`: every part in the three photos behind 4.4, 123 rows.
- `cowl-4.5/`: the cover under the windshield, handed to the master model early.
- `cad/stl/`, `cad/step/`: the parts in car position, each STL under 20,000 triangles.
- `pictures/`: two before-and-after sheets of 4.6.3 (`*-4.6.2-to-4.6.3.jpg`), renders of the model with each airbox, with the engine covers off, of the front panel and fan, the front of the engine, the washer tank and its hoses, from below, with the cover under the windshield on and off, of the open blower, the wiper linkage, the coolant tank and the inside of the engine.
- `source/`: the CadQuery scripts. `draft-4.6/` has the scripts of 4.6: the move (`move46.py`), the trimming, the redrawn parts and the tools that match a camera to a photo and measure lines in several photos at once. `draft-4.5.1/` has the parts of 4.5.1. `draft-4.5/` has the redrawn parts (`sheets/`), the camera and overlay tools (`overlay/`), the checks and the pages. `draft-4.4/` draws the parts of 4.4 (`p3_zt.py` the front end, `p3_zu.py` the front of the engine, `p3_zv.py` the washer tank set and the loose ends, `tank44.py` the tank itself). `draft-4.3/` turns the 4.2 files into the 4.3 ones: `turn43.py` for the move, then `fix43.py` with `hose mount boot fan cover pan`. `draft-4.2/` is complete for everything drawn since draft 3, including the page of the engine's inside; `draft-4/` and `draft-4.1/` are the older states; `shaping/` holds the sheet metal, `hand-over/` the scripts that write these files. They need the scans, which are not stored here.

They are made only when asked for.

## Where the shapes come from

- Scans and close-up photos of this car come first. They cover about 250 parts.
- Photos of like S52 M Coupes and Z3s (sale listings and a repair guide) give shape and detail for about 125 parts, placed by this car's scan or photos. They are other people's pictures: used for shape and position only, not stored here.
- BMW's repair manual for this car gives the engine front, belts, pumps and lower timing case.
- The two airbox models are placed on the scanned mounts.
- `source` in `parts.csv` has the exact wording per part.


Useful pages, to look at rather than copy: [BMW's parts list with drawings](https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/cooling_exhaust_system/radiator_expansion_tank_frame.html), [BMW manual, wiper frame](https://workshop-manuals.com/bmw/3_series_e36/z3_m54_roadst/2_repair_instructions/61__general_electrical_system/61__windscreen_wipers/5_ra__removing_and_installing_mounting_bracket_for_windshield_wiper_system_complete_wi/), [BMW manual, wiper motor](https://workshop-manuals.com/bmw/3_series_e36/z3_m54_roadst/2_repair_instructions/61__general_electrical_system/61__windscreen_wipers/4_ra__replacing_windshield_wiper_motor_(z3_roadster_z3_coup)/), [coolant tank photos](https://www.bimmerworld.com/Cooling/Expansion-Tanks/Rein-Expansion-Tank-17111723520.html), [crankcase vent valve photos](https://www.bimmerworld.com/Engine/Crankcase-Vent-Systems-Valves-and-Hoses/Rein-Oil-Separator-11151703484.html), [blower resistor walkthrough](https://doublebeegarage.com/2024/04/04/z3-blower-motor-resistor-repair/), [blower resistor write-up](https://mail.zcoupe.co.uk/threads/blower-resistor-replacement-for-a-z3-with-a-c.6370), [replacement blower with its wheel size, 127 mm](https://www.winparts.co.uk/cooling-system-heating/heater/blower-motor/c621/heater-fan-34308-nrf/p1426078.html), [heater valve guide](https://www.pelicanparts.com/BMW/techarticles/BMW-Z3/32-WATER-Heater_Control_Valve_Replacement/32-WATER-Heater_Control_Valve_Replacement.htm), [BMW repair manual for this car](https://workshop-manuals.com/bmw/3_Series_E36/M_coupe_S52_COUPE/fullindex/).

## What is still approximate

**No scan or photo at all, drawn from BMW's parts list and what the part mounts to:** cable holders, plug holders, insulation buttons, filter frames, fuses and fuse carriers, plug boxes, front cable covers, headlight caps, hood cable clamps, washer hose and fittings, tray, fan and holders in the control unit box, ABS plug cap, siren spacer, tensioner caps, strut caps, front bumper duct covers. BMW's list gives the part, but not which number has which form.

**Guessed in 4.5, no photo or scan shows it:** the exhaust side of the head (real since 4.6.2), the inside of block and head, the rear end of the valve cover, the rear half of the black coolant pipe, the way of the coolant tank's return hose, the rear and neck of the brake booster, the lower run of the brake pipes, the underside of the intake, and which pads of the block hold the engine mount arms, the intake supports and the knock sensors.

**New in 4.4 and approximate:** the lower cross member of the front panel (only its top edge shows), the hidden parts of the silver casting on the front of the engine, the blades, motor and ring of the electric fan (seen only through the grille), the lower ends of the fan's steel tube, the fan resistor's place. Engine-driven fan: BMW lists 420 mm, the scanned shroud leaves room for about 390, which is what is drawn. A tape across the shroud opening would settle it.

**New in 4.2 and only as good as BMW's drawing:** everything inside the engine except its main sizes, which relay sits in which socket, where the horn, dryer, washer pump, ABS control unit and most brackets sit, the vacuum pipe and valve, the engine sensors, the starter, the drain hoses (place guessed), the route of the coolant tank's return hose and the depth of the tank's lower half. The clip cap on the tank is a guess.

**On BMW's list but not drawn:** generic clips, cable ties and connectors, the radiator's plug screw (this car has the temperature switch in its place), dowels, the intake housings of the blower, the battery closing panel 51718398509 and seal 51718401796 (not in this bay), and the headlight washer pump (not on US cars). The hazard relay, crash alarm relay and steering column bracket belong to the cabin; the stop buffer 11811095700 to the underbody.

**Hidden in every scan and photo of this car, shape from photos of other engines:** engine block, head, oil pan, timing cases. **Hidden and guessed:** engine mounts and arms, injectors, thermostat housing, brackets of the pump and compressor, belt tensioner bodies, most of the condenser, lower radiator hose and outlet, frame rails, side walls of the fenders, floor of the control unit box, the middle of the firewall and its insulation, heater return pipe and outlet, thin air conditioning hose.

**Heater blower:** no photo or scan of this car shows it. Shapes come from the walkthrough above, a Z3 with the same resistor, sized from the fan wheels. Approximate: motor holder, copper winding, brush spring. The rear half of the housing is hidden and drawn plain. The left intake rim is partly hidden and follows the right one.

*The plate is taken from the pocket in a photo, the barrel from the 9 mm grommet. Two caliper sizes would settle it.

**Guessed inside detailed parts:** where the heater pipes pass the firewall (about 15 mm), the engine ends of the heater hoses, the foot of the purge valve bracket, the back of the alternator, the underside of the ABS unit and fuse box, the underside and clips of the engine covers, and every hidden stretch of pipe, hose and cable.

## Accuracy

- **Size:** the scan is at true scale. It puts the strut towers 980 mm apart; BMW's body drawing says 981.
- **Sheet metal:** the clean surfaces stay within 1 to 2 mm of the scan for half of the points and within 2 to 3 mm for four in five.
- **Larger parts:** about 6 mm from the scan (draft 3.1 check).
- **Airboxes:** placed to about 10 mm. The side mount of the stock airbox lands about 15 mm low in the slot of its tab.
- **Engine covers:** outside about 2 mm by photos.
- **Heater blower:** within a few mm of the photos, checked from one camera position; front to back is an estimate, about 10 mm.
- Measure with calipers before printing anything that has to fit.

## Placing it in the car

- Growl airbox assembly to car axes, 3 x 4 matrix (turn of 2.6 degrees, then move). This replaces the older values:

  ```
  0.99941  -0.00442  -0.03399   381.881
  0.00541   0.99956   0.02904  -169.439
  0.03384  -0.02920   0.99900   468.232
  ```
  The parts in `cad/stl/` and `cad/step/` are already in place.
- The cover under the windshield, its intakes, clips and pins lift off as one group; then the two straps and `blower-cover` open the blower. The 3D page has a switch for this.
- The cover follows the scan, which has the lower edge of the glass 12 to 20 mm higher at X 300 to 420 than the body model did on 2026-12-28.
- **Wipers:** the motor and linkage bring their own spindles with thread. The master model's stand-in pivots go, its wiper nuts and arms stay.
- **Crankshaft axis** in the master's heights: X -6, Z = 335.5 - 0.0501 x (Y - 75) since 4.6. That is Z 319 at Y 402, falling 2.9 degrees toward the rear. The underbody's gearbox and driveshaft use the same line. The outlets of the exhaust manifolds are in the table of 4.6.2; the pipes that meet them have to follow.
- **Front frame rail** is in two sets: `left-frame-rail` here and `frame_rail_front` in the underbody. Keep one.
- Options: `airbox` (stock or growl, show one), `engine covers` (on by default since 4.5), `stock parts missing on this car` (strut caps, oil sticker; off by default).
- The frame rails take the place of the front part of the underbody's rails, ahead of about Y 565.
- `front-duct-cover` sits in the front bumper. It is in the files, but not on the engine bay's own 3D page, which has no bumper.
- The master model moves this whole set down 10 mm. In that position the heater pipes pass the firewall at X 221, Z 620 and X 205, Z 602, and the air conditioning pipes at X -303, Z 637 and X -278, Z 624, all about 15 mm further forward than in 4.5.1. The dashboard model has to follow.
- The cover under the windshield fits the corrected windshield since 4.5. The files here replace the master's bent versions.
- The front crossmember of the underbody set still reaches into the oil pan, less than in 4.5.1 (12 mm then), because the engine sits higher. In a photo from below the pan bolts stand 23 to 27 mm higher above the crossmember than here, while the crankshaft pulley in the same photo does not show such a gap. Handed to the underbody model, still open.
- This car sits 35 to 40 mm lower on its springs than the master model.

## Checks

- STEP files: all 848 were read back and compared with the STL files. About 20 differ by 2 to 5 percent in volume, because small trims were made in the STL files only. `oil-pickup` is not a valid solid in STEP; use its STL file. Several parts redrawn as smooth surfaces are faceted in STEP.
- Small differences left on purpose or not settled, up to 14 mm: rubber hood stops on the fenders (they screw up and down), lifting eye bolt, shut-off valve of the secondary air pump, clip of the stock airbox lid, right bolt of the front panel. The front air duct cover still touches the bumper of the master model along its lower outer edge.
- All 848 files are closed, right way out and under 20,000 triangles.
- 565 pairs of parts touch or overlap, 380 cm3 in all (4.5.1: 753 pairs, 459 cm3). No pair grew by more than 0.06 cm3. Apart from the two airboxes, which are alternatives, 12 pairs overlap by more than 1.5 cm3. They are parts that sit in each other: throttle wheel and plate, cable grommets, bolts in castings. The largest is the throttle wheel in the throttle body (4 cm3).
- The 314 files of 4.5 were checked again against every other part. What is left are bolts, clips and hoses that sit in their seats; no part of the bay cuts more than 0.13 cm3 into another by mistake.
- The 68 files of 4.4 were checked against every other part and against the body, bumper, hood and headlights of the master model (washer tank: 6 mm to the hood's inner panel, 0.7 mm to the strut tower at its lug). Only parts that sit in each other overlap. Three places are left for the master model: its lower hood locks should follow the lock rings (about 5 mm outward, 8 mm forward), its hood release cable touches the fan grille, and its hood mat touches the pale condenser brackets.
- The mirrored right-hand parts were checked against the right side too.
- Nothing has been sliced or test printed. The air duct, both engine covers, the cover under the windshield and the blower housing are too long for a 256 mm bed in one piece.

## Names dropped since draft 4.4

| Old | Now |
|---|---|
| `water-outlet` | part of `thermostat-housing` |
| `condenser-arm` | left out, no photo shows it |

## Names dropped since draft 4.3.1

| Old | Now |
|---|---|
| `hood-stop` | `condenser-mount-screws`, `condenser-spacers`, `condenser-grommets`, `condenser-body-nuts` |
| `cam-adjuster-plug`, `cam-adjuster-plug-clip` | `cam-adjuster-solenoid`, `cam-adjuster-cable` |

`headlight-knob` keeps its file name but is the threaded hood stop. `panel-plug-1` to `panel-plug-3` are the bolts of the hood locks.

## Names dropped since draft 4.1

| Old | Now |
|---|---|
| `front-loom`, `front-loom-bellows` | `vent-pipe` |
| mirrored right half of `radiator-end-tank` | `radiator-end-tank-right` |

## Names dropped since draft 3.1

| Old | Now |
|---|---|
| `rear-solenoid`, `rear-solenoid-body` | `heater-valve`, `heater-valve-coil` |
| `rear-solenoid-bracket` | `heater-valve-bracket` |
| `rear-bracket-plugs` | `heater-valve-plug`, `heater-valve-rubbers` |
| `exhaust-manifold` | `exhaust-manifold-front`, `exhaust-manifold-rear` |
| `control-unit-fairing` | left out, it was only a smoothed lump of the scan surface |

`engine-cover-caps` now holds the two caps of the right cover. The two of the left cover are `injector-cover-caps`. `control-unit-box` is now the tray of the electronics box; the sheet metal box is `control-box`.

## Names dropped since draft 2.1

| Old | Now |
|---|---|
| `control-unit-box` | `control-box`, `control-box-shelf`, `control-unit-fairing`, `control-unit-bracket`, `control-unit-screws` |
| `control-loom-outer`, `control-loom-inner`, `control-loom-grommet`, `control-loom-bellows-outer`, `control-loom-bellows-inner` | `control-loom`, `control-loom-bellows-left`, `control-loom-bellows-right`, `control-unit-plug-left`, `control-unit-plug-right` |
| `right-fender-harness`, `right-fender-cable`, `right-harness-clip-1`, `right-harness-clip-2`, `right-sensor-plug`, `right-front-boot` | `right-harness`, `right-harness-sleeve`, `right-harness-straps`, `right-harness-loop`, `right-sensor-branch`, `right-headlight-plug`, `right-headlight-plug-boot` |
| `ac-port-front`, `ac-port-rear` and their caps | `ac-line`, `ac-line-hose`, `ac-line-sleeve`, `ac-line-plug` |
| `ground-wire-rear-right`, `tower-bolt` | `ground-cable-rear-right`, `ground-wire-right`, `ground-terminal-right`, `ground-stud-right` |
| `jump-start-nut` | `jump-start-base`, `jump-start-clip`, `jump-start-latches` |
| `pump-screw-1`, `pump-screw-2`, `control-unit-cover-screw` | `air-pump-screws`, `control-unit-screws` |
| `coil-cover`, `coil-cover-stripes`, `m-power-script` | `engine-cover-left`, `engine-cover-right`, `engine-cover-stripes`, `engine-cover-lettering`, `engine-cover-caps` |
| `washer-tank`, `washer-tank-cap`, `washer-tank-mark`, `ac-label` and its three prints, `lifting-eye`, `duct-loom`, `engine-plug-right`, `engine-plug-boot`, `valve-cover-ground` | left out |

The mirrored right half of `front-apron` is now its own part, `front-apron-right`. `front-apron` is the left one only. `valve-cover` is now the metal cover.
