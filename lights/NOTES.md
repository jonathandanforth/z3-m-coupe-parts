# Design notes

Written while the parts were drawn, newest first. Folders and pictures named here that are not in this repository hold other people's photos and are not shared.


Axes are the master car's: mm, zero on the ground at the centreline under the front axle, +Y rearward, +Z up, +X the car's left. Every file is already in its place on the car.

- `car/NAME_left.stl`, `car/NAME_right.stl`: one closed mesh per part. The high brake light sits in the middle and has no side in its name. Parts a side: headlight 75, taillight 52, side marker 13, side signal 13, plate light 12. High brake light 12.
- `.step` files beside them, flat-faced copies of the meshes where a part has no drawn surfaces, thinned by up to 0.13 mm. The largest parts have none (headlight housings, cover, reflector, beam lenses, turn lens, red high brake lens): use the STL. The taillight lenses' STEP files leave out the fine pattern: the STL has it.
- `parts.csv`: names, colors, materials, version. `pictures/`: renders of this model only; headlight-top shows draft 3.2, headlight-inner-corner* show 3.1, headlight-front, -close and -back still show draft 3. `source/`: the scripts.

## Taillight draft 4, 1 January 2027: the back redrawn to the measured steel

52 parts a side in `cad/car/` (STL, closed; STEP where the file is small enough), car mm, left and mirrored right. `parts.csv` lists them. They replace every taillight part of draft 3.1.
Lenses and `gasket_strip` are the car model's bent 3.1 parts, unchanged. `gasket` is the bent one with 1.5 cm3 taken out where it cut into the new bumper.

### Changed
- Housing: black, its back follows the steel with 3 mm between them (`back_gasket`, new). It steps in 38 mm behind the lens to stay clear of the body. Bright linings (`reflector_*`) are new, because the plastic seen from behind is black.
- Bulb holders `turn`, `tail`, `reverse` (milky) and `brake` (gray) sit at the hole centers, shafts along the car. Plug shaft 28 x 12 mm, its mouth 7 (brake) to 21 mm (reverse) out of the steel, measured from two or three photos at once.
- One tail bulb instead of two: one hole, one holder in the photos.
- New: `blank_cover` and `blank_screw`, `connector_*` (2 x 4 places, two empty), six wires, a yellow wire with its clip, `washer_1`, `washer_2`.
- Gone: everything `*_fog`, `*_tail_inner`, `*_tail_outer`, `socket_turn_yellow` (now `socket_turn`), all `spacer_*`, `stud_3` to `stud_6`, `nut_3` to `nut_6`.
- New numbers: stud 1 is the upper one (X 542.7, Z 703.7), stud 2 the inner one (X 426.2, Z 637.3).

### Checks
- All parts closed, none overlap each other (the lens and clear window share 0.8 mm3, as before). None of the new parts touch tail_panel, quarter or bumper.
- Laid over photos 0952 and 0953 with the cameras of right-rear-corner-3.json: steel and lamp sit together about 3 mm to one side of the photo. Measured against the holes around them, the holders, connector and black cover were within about 2 mm with the first steel, and they moved with the steel as one piece (turned 7.9 degrees, holes fit to 2 mm, the tail hole to 5).
- OPEN: `hatch_opening.stl` still runs through the corner above the reversing light, X 405 to 446, Y 3047 to 3064, Z 648 to 681: 114 mm3 in the housing, 41 in its lining, 39 in the back gasket. Holder and bulb are clear of it.
- OPEN, from the bent parts: red lens in the bumper 77 mm3 (X 707 to 722, Y 2937 to 2966, Z 574 to 596); gasket pressed into the quarter panel 1201 mm3, edge strip 43.

### Guesses
How the hidden outer end is held (no third stud drawn), the tail bulb's type (drawn as a small ball bulb with a 15 mm base), housing depth inside, back ribs, connector pins, the wires beyond the first 50 mm, and everything inside the holders.
Place good to about 5 mm, like the steel. If the steel moves again, replace tail-panel.json and tail_panel.stl, delete the .npy caches and run source/back.py: every detail follows the holes. Then gk.py, clash4.py, st.py, ho4.py.

## How these were checked
The model was laid over 17 photos: five of the front, five of the rear, one side view, four of removed headlights and two of the owner's own, each with its camera solved from points whose place is known independently, plus the scans. Every mismatch, its size and what was done: `../overlay-check/views/lights.csv`.

## What changed in the headlight, draft 3
- Front: the glass leans back 35 to 45 mm more at its top edge. Round lenses 13 mm further out, 5 to 9 mm lower, clear radius 62.5 and 63.5 mm. New black band between glass and hood.
- Back, from photos of a removed pair: joint between front and rear housing up to 30 mm further forward, rear housing 15 mm shorter at the outer end, high beam cap 75 mm wide (was 98), two zigzags in the cover's rear edge, clips at X 352, 498 and 667, aiming knobs 24 mm wide (was 28), turn signal socket 22 mm shorter on a wide tapering bell, high beam socket 28 mm further out of its cap, soft creases.
- Those photos show a EUROPEAN pair (BMW 63 12 8 389 693). Shared with the US car by part number: low cap 63128361101, high cap 63128361961, adjusting screw 63121387026, housing screw 07149110670. Left out because the US lamp does not have them: parking light in the center barrel, vent pipe beside the high beam, amber lens.
- Mount holes, left (X, Y, Z): lower tabs about (290, -535, 504) and (621, -389, 508).

## What changed in the headlight, draft 3.1
- Inner upper corner: the edge of the clear cover lies up to 5.4 mm further in (X 280 to 350), measured in four lamp images that agree within 0.3 mm. The gap to the hood edge is now 8 mm all along that corner. Between X 560 and 660 the top edge is up to 1 mm higher. Lower edge, tip and outer side are unchanged.
- The ribs on the cover's upper side start at Z 560 (were 579). Housing, reflector, beam lenses, clips and every part that follows the edge were rebuilt. Old files:
- New outline for the car: `draft-3/for-car-model/cover_outline.csv`.

## What changed in the headlight, draft 3.2
Only what the hood hides changed; the visible face, its outline and the lower edge are those of 3.1. Measured on four photos of a removed US lamp solved together (points agree within 1 to 3 mm, positions good to about 5 mm) and checked on three photos of a yellow 1999 car with its hood open, where the new rear edge falls on the seal.
- The cover's top is 46 mm deep at the inner clip, 28 mm at the outer one and 50 mm at the outer end (was 20 mm), and rises 8 to 14 mm in three slopes with two creases. It is clear and ribbed, not black. The sloping inner side is plain black.
- New parts: `headlight_cover_seal` (the light strip between cover and housing), `headlight_mount_screw_1` and `_2` (inner and outer bracket; approximate).
- Clips on top: arched springs at X 443 and 632, a third on the inner side near (295, 538).
- Housing: raised roof over the joint with a rounded bar, fan of low ribs, two stepped brackets. Bracket eyes, left (X, Y, Z): (405, -493, 651.5) and (578.5, -392, 650).
- Adjusters 31 to 35 mm further rearward, the outer one 8 mm taller; bubble level 18 mm further rearward.
- Open: seen from above, the front fold of the cover near the inner upper corner (X 300 to 360) lies up to about 8 mm too far forward. From the front it fits. Not changed yet.
- Old files:

## What changed in the taillight, draft 3
- Outline 8 to 14 mm larger at the top and outer edge, 6 mm smaller on the tailgate side; visible black seal 5.4 mm.
- Lens face 7 to 10 mm further rearward in its lower and middle part, outer third up to 13 mm fuller. The scans read too deep here: the lidar looks through red plastic.
- Patterns from the scan's own texture: brake ribs 6.7 mm, tail 3.3 x 2.3 mm, clear window 4.4 x 2.2 mm, six sloping stripes, honeycomb corner.

## What changed in the bulbs, taillight draft 3.1 and small lamps draft 1.1
- 21 W bulbs 50 mm long (were 38), their holders 10 mm longer, so they reach 10 mm further into the cargo area. 5 W bulbs about 26.8 mm (were 21 to 25), holders to match. Old files: Lenses, housings and gaskets are unchanged.
- The photo of a lamp back with fixed holders and a knob shows the left bulb panel of a Z3 ROADSTER (BMW 63218389861). BMW lists six loose twist-in holders for the 1999 M Coupe, so that panel is left out on purpose.

## New
- High brake light: 445 mm wide (the car model had 410), 23 bulbs 17.7 mm apart.
- Plate lights, side markers (163 x 33 mm) and side turn signals (gasket 100 x 28.5 mm).

## Left and right
Everything mirrors except the low beam lens: its pattern faces the same way on both sides. `headlight_beam_lens_low_right` is its own part. Never replace it with a mirrored left one.

## Accuracy
- Outlines 1 to 3 mm. Taillight depth about 5 mm, headlight back 5 to 10 mm. Insides, wall thicknesses, sockets, wires and hidden mounts are approximate. No lamp was measured by hand.
- Laid over the owner's own night photo the headlight fits within 8 mm, except 13 mm at its lower outer corner; that photo's camera is only good to 7 mm, so nothing was changed for it.
- GUESS: stud positions and the shared 5 W hole of the taillight; everything behind the lens of the side lamps, plate lights and high brake light.
- DOT, SAE and E approval marks are left out on purpose: a replica must not carry them.

## Known contact
- No two parts of one lamp overlap by more than about 5 mm3, except the bulb wires through the glass and the paint reaching 0.05 mm into the clear cover.
- The taillight is larger than the car model's present opening (`draft-3/for-car-model/taillight_opening_xyz.csv` is the right one). Headlight adjusters and rear housing meet the engine bay's scanned air duct (1.2 cm3 at most, one part).

## Finish, still off
In renders the low beam glass and the brake light ribs look darker than in the photos.

## Not checked
Nothing was printed or strength tested. Not approved road lamps. Have someone qualified check anything made from these before it goes on the road.

## Rebuild
Headlight: `all2.sh`. Taillight: `tl2.sh`. Small lamps: `high3.py`, `side3.py`, then `trim3.py`. Checks: lensck, lensckt, fit3, clash. STEP: tail_step2, steps4. Hand-out: handout2. Page: page, thin, tryit.
