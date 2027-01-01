# Design notes

Written while the parts were drawn, newest first. Folders and pictures named here that are not in this repository hold other people's photos and are not shared.

**Draft 5.8, 2027-01-01 (afternoon):** both steering column covers redrawn and placed again. The key follows the lock hole.

![Both covers, draft 5.8](images/steering-column-covers.jpg)

- **How it was sized:** the covers, the steering wheel and all cameras were solved together, now with the open-door photos of a yellow stock 1999 M Coupe from both sides. Laid over those photos, the edges, folds, windows and lock hole land within about 2 mm. On the owner's car (IMG_1007) too.
- **What changed:** the top line runs straight to the wheel (it was humped by up to 10 mm). 155 mm long (was 159), front 159 wide (was 163). The lock hole sits 6 mm higher, the turn signal window 5 mm further forward and 4 mm lower at its top. A second fold runs from the wiper stalk's window over the passenger side. The lower cover has a flat plate beside the stalk windows.
- **Place:** parallel to the wheel within 0.7 degree, about 3 mm. Matrices are in [lock-and-stalks-move.json](source/draft-5/covers-5.8/lock-and-stalks-move.json).
- **Needs these neighbours moved:** the ignition lock of interior draft 13.11 has to go up 9 mm and forward 5 mm with the hole (rim then at 253.8, 1143.1, 678.4). Until then it cuts into the lower cover. With that move, lock, switch, key and all three stalks clear both covers.
- **Still touching:** the estimated lock housing under the upper cover's front (about 760 mm3) and the edge of the estimated knee panel at the driver's side front corner (330 mm3, up to 4 mm deep). Both should give way, because the covers were measured and they were not.
- **Largest miss:** the loose pair's left rear corner, up to 6 mm. Both cars' photos disagree with the loose pair there, so the cars were followed.
- **Estimated, in no photo:** wall thickness, catches and pins, the inside.
- Checked: closed, valid, one solid each, no overlap between the two. Waves in the outer surface are under 0.1 mm. The group is still 25 mm lower than in the real car, like all interior files.

**Draft 5.7, 2027-01-01 (midday):** both steering column covers, ignition key, blade and battery cover moved, shapes unchanged.

- Two open-door photos of a stock 1999 M Coupe put the column about 1 cm further forward. It leans 20.3 degrees and points 3.0 degrees to the left going rearward. The matrix is in [covers-move.json](../interior/draft-13/source/steering-wheel/covers-move.json), accuracy about 5 mm and 1 degree.
- The middle of the lock's rim is now at (254.3, 1148.3, 669.1).
- The group is still 25 mm lower than in the real car, like all interior files.

**Draft 5.6, 2027-01-01 (morning):** side fender gills solved again. 5.4 was tilted: one of the two ruler photos was taken at a different zoom than assumed.

![Side gill, front and back](images/side-gill.jpg)

- **How it was sized:** the two ruler photos and six photos of a yellow 1999 M Coupe taken from about 10 m away, one shape and eight cameras in one fit (`source/draft-5/side-gill/gs.py`). Outline, paint line, bar and blade ends land within 0.5 to 1 mm in the ruler photos and about 2 mm on the car. The ruler itself was left out of the fit and reads the bar right within 1 mm.
- **What changed:** front tip 12 mm longer at the top, rear edge leans the other way, hollow 8 to 15 mm deep under the bar (4 to 5 mm deeper), blades deeper, clip posts moved a few mm. Body 507 long, 98 high, chrome bar 430 long.
- **Corner points in car axes (left side):** nose Y 308, Z 690; top rear corner Y 815, Z 705; bottom rear corner Y 809, Z 610; bottom front corner Y 367, Z 611.
- **Good to about 4 to 6 mm only:** the blades' feet and the floor of the hollow. They are dark or hidden in most photos.
- **Estimated:** wall 2.5 mm, underside of the chrome bar, the closed panel behind the bar's two ends, tabs of the blades, clip size.
- Checked: every file closed, one solid each (black paint areas 3, clips 6), no faces crossing. Bar and body overlap by under 3 mm3 in total.

**Lower steering column cover and key, draft 5.6, 2027-01-01 (morning):**

- The lower cover has a round channel behind the lock hole, 24.6 mm across, so the lock's barrel passes. It is hidden in the car and no photo shows it. The upper cover is still 5.5.
- The ignition key turned 3 degrees with the redrawn lock of interior draft 13.1. Its head clears the covers by 4.9 mm and the lock by 2.5 mm.
- Checked against interior draft 13.1: lock, ring antenna, switches, all three stalks, tube and lock housing clear both covers. The front edge of the upper cover touches the knee panel by 44 mm3 (about 4 mm at X 240 to 250, Y 1088 to 1109). The cover's edge was measured, the knee panel's is estimated, so the cover stays.
- **Height in the car:** photos and the owner's scan of 29 December show that the whole steering column with wheel, covers and key sits about 25 mm higher than in all these files. The master model adds 25 mm in Z when it loads them. The files keep the older place so that they still fit each other.

**Draft 5.5, 2027-01-01 (morning):** both steering column covers redrawn again. The passenger side of 5.3 was wrong.

- There is only one version in the car: BMW lists one upper (32311091698) and one lower cover (32311093274) for every Z3. The owner's photo IMG_1007 and a photo of a black 1999 M Coupe from the passenger seat show the same windows, seam and lock hole within 2 mm. Drafts 4.8 and 5.3 each used only one of them.
- On the passenger side the upper cover reaches much lower. The joint runs straight from 38.6 mm below the driver's side joint at the stalks to 51 mm at the front, through the middle of a round lock hole of 49 mm. Behind it a straight seam, the wiper stalk's window (20.5 x 27 mm) and the cruise stalk's window in the lower cover (19 x 30 mm, round at the bottom). Below the lock hole the lower cover has a notch.
- The shop's picture of the lower cover shows its lock hole about 25 mm nearer the wheel and its joint level, so that is not the owner's version. It counts only for the slot, the screw pocket, the finger hollow and the outline.
- One shape, six cameras, solved together (`source/draft-5/cf13.py`): 0.7 mm in the black car, about 1 mm in the owner's car and the shop photos, 2 mm on the loose pair. The rim sits up to 5 mm outside the loose pair's outline at its left rear corner. That is the largest miss.
- Drawn as one smooth surface each (`col6.py`, `col6b.py`): closed, valid solids, wall 2.5 mm measured square to the outside, no overlap between the two. Size: upper 159 long, 167 wide, 119 high with its low side; lower 159 long, 166 wide, 81 high with its pins.
- Estimated, in no photo: wall thickness, catches and pins, the front edge of the notch below the lock, the inside.
- Ignition key, blade and battery cover (draft 5.5): shape unchanged, moved into the lock of interior draft 13.1. The head clears the covers by 4.5 mm and the lock's rim by 2.9 mm.

**Draft 5.4, 2027-01-01 (night):** side fender gills redrawn as clean CAD, wheel pin and ignition key moved.

- **What the real part is:** one painted body whose hollow is painted satin black, one chrome insert (bar, six blades, tabs on the back), a small badge, six clips a side. The older model had a separate backing and three clips.
- **How it was sized:** two of the owner's photos with a steel ruler, one shape and both cameras solved in one fit. Outline, paint line, bar and blades land within about 1 mm, blade feet about 2.5 mm. The back (flanges, six posts, slots) was read from two shop photos, about 1.5 mm; those are linked in parts.csv, not copied.
- **Size:** body 501 long, 97.6 high; chrome bar 428 long. The part is drawn on the left, the right is its mirror image.
- **Files:** `cad/car/trim_side_gill_{body,chrome,black,badge_plate,clips}_{left,right}`. `black` is a paint area 0.2 mm thick, only to show the color. The badge plate has no lettering.
- **Estimated:** wall 2.5 mm, depth of the hollow about 3 mm, underside of the chrome bar (drawn solid), the blades' own tabs, clip size. The fender needs a pocket behind it: post tops lie about 24 mm in at the top, 42 mm at the rear top post, 15 mm at the bottom.
- `tool_wheel_pin` moved 1.7 mm so it clears the tray nut. `trim_ignition_key`, its blade and battery cover follow the ignition lock's new place. Shapes unchanged.
- `source/draft-5/side-gill/`: readings, cameras, fits, CAD, checks.

**Draft 5.3, 2027-01-01 (night):** both steering column covers redrawn, now the version in the owner's own car.

- The owner's photo IMG_1007 settles which version the car has: the joint runs about 10 to 15 mm below the column axis, as on the loose pair, not 44 mm as on the black 1999 car. One shape was solved against five photos together (`source/draft-5/cf.py`, readings and cameras inside), then drawn as clean surfaces (`col5.py`, `col5b.py`) and laid over the photos again.
- Size: upper 154 long, 147 wide, 62 high over the joint; lower 149 long, 60 deep. Joint, rim, crease, sunken panel, stalk windows, front slot, screw pocket, finger hollow and the opening for the lock come from the photos. Edges land within about 1 to 2 mm, on the loose pair about 2 mm.
- Unsure: front tips of the upper cover (the photos differ by 4 mm), rear lower edge of the lower cover (the owner's car shows it running forward as it goes down, the shop photo does not; up to 10 mm), wall thickness 2.5, catches inside.
- The pair stands 4 degrees steeper than the column. It clears the column tube, the contact ring and the wheel. Still cutting into it, because these follow the older covers: turn signal and wiper stalks with their switches (about 20 mm too far forward), ignition lock and switch (about 30 mm too far forward), and the dashboard's driver cover at the front left corner (up to 10 mm).

**Draft 5.2, 2027-01-01 (night):** only `tool_tow_eye`. Shape unchanged, but its STEP file held the ring inside out (volume read 4.3 cm3, really 28.1 cm3). Use the new file. All other STEP files were checked the same way (`source/draft-5/volchk.py`) and are sound. The 3D page now shows the cargo pieces; `page_step.py` and `page5.py` put them there.

**Draft 5.1, 2027-01-01 (night):** 28 parts redrawn or fitted again, two new, five old hardware rows now made from the real pieces.

- **Soundproofing:** redrawn from 0949 and 0951. The upper edge now runs in and out as in the photo (two flutes, rear wing turning outboard to X -643), edges within about 2 mm. In the photo the upper tab is broken off along a Y-shaped crack and leans inboard; it is drawn unbroken. Front of Y 2690 is estimated and led between the side carpet and the damper tower of the car model.
- **Left corner well, floor flap, strap, screw:** outlines on the lines of 0948 and 0946. The flap lies flush with the floor carpet and 1.5 mm inside the side carpet. Heights of the well are estimated.
- **Jack tray, tool tray, tow eye, pliers:** redrawn with the settled camera of 0948 (the older one was 3 to 7 mm off). `jack_tray_clip` is now part of `jack_tray`. New: `tray_nuts` and `tool_small_sleeve` (purpose unknown). Depths are estimated.
- **Tie-down eyes:** shape and place solved from 60 edge points in two photos (cupfit.py), 1 to 3 mm. The photos would like the two side cups 10 to 15 mm further outboard and about 10 mm lower; they are held at the side carpets of the car model.
- **Side flap:** the carpet no longer shares space with the molded back.
- **Hardware:** trim_cover_rivets, trim_storage_box_caps, trim_tailgate_screw_caps, trim_console_screw_caps and trim_floor_mat_lock_button are the real pieces from `../loose-hardware/` in the old places.
- Same shape otherwise.

Overlaps among these parts are below 25 mm3 each, except soundproofing skin and foam, which touch (about 0.01 mm on average).

**Draft 5.0, 2027-01-01:** 58 new rows for the cargo area and the tailgate, drawn from the owner's photos of 30 December 2026. They replace the older estimates (see "replaces" and the rows marked superseded in parts.csv).

- **Tire repair kit** (22 parts): case, lid, screws, gauge, labels with print, strap, buckle, base plate. Front, lid and plate lie on the lines of four photos to 1 to 2 mm. Estimated: the bottom of the case and the cup below the plate, the far side.
- **Side flap** (molded back, carpet, label, symbols, four locking buttons) and the **upright bracket** behind it. In the photos without the flap the bracket stands turned 22 degrees about its clips; in the car it is drawn square to the flap, with both clips on the flap's holes (within 2 mm). Estimated: the bracket's flange under the carpet, the plastic edge under the carpet wrap.
- **Tie-down eyes** (three), **soundproofing** behind both side carpets (left is the mirror image, in no photo), **tool tray, jack tray and tools** (outlines 2 mm, depths estimated), **left corner well** with flap, strap and screw, **loading sill trim** with six caps, **tailgate hinge covers**, **license plate base** with lamps.
- Place: cameras of ten photos solved together and tied to the sill and the tail panel, `../overlay-check/cameras/right-rear-corner-3.json`. About 3 mm, sizes about 1.5 %.
- Photo 0941 was taken zoomed in (focal length about 1250 pixels, not 980). Older readings from it alone are wrong in depth.
- Tow eye and tie-down parts are for show: never print or use a copy.
- Small caps, rivets and buttons of draft 3 and 4 are replaced by `../loose-hardware/`, measured from the real parts.
- Left out of the car: trim_spare_bulb_box (place unknown) and trim_tire_kit_holder_late (this car has the earlier kit).
- `source/draft-5/`: shapes (kit, flap, flapsurf, flapbuild, cells, trays, more, sill, lib), `place.py` (where each set sits), `fit.py` (last step, seats), camera solve (joint8, run10, handcam), reading and overlay tools (kitfit3, kitread, plate, brfit, ov3, side), checks (col, nbcol).

Nothing here has been printed or test fitted.

## Older: draft 4 (2026-12-29)

**Draft 4.9, 2026-12-30:** key, blade and battery cover back in the ignition lock's final place (interior files of 02:09 UTC, lock face at Y 1150, Z 676). Shapes unchanged.

**Draft 4.8, 2026-12-30:** the upper column cover's front left corner is set back about 1.5 mm clear of the dashboard's opening and spring nut (driver_cover 7.1). The key's 4.8 place followed a trial move of the lock; use 4.9. The lower cover stays 4.7.

*Joint 44 mm below the column axis, stepped slots for the stalk switches, round lock hole, lower cover 36 mm deep. They already stand in their final place with interior draft 12: do not move or cut them again. The key follows the lock. No overlap with the lock, stalks, switches or column. Guesses: the left switch slot is mirrored from the right, and the front end is hidden in the dash.
It is kept in `loose-column-covers/` (draft 4.4 shapes, about 3 to 8 mm), as its own parts, not in the car. Which version the owner's car carries is not settled.

**Draft 4.4, 2026-12-30:** fitted to interior draft 12. Steering column covers and ignition key moved with the column (shape of the covers unchanged). Tool tray's raised edge is 1.8 mm above the deck instead of 6; its strap now lies in the pressed way, ring on top, all under the floor carpet. The later tire kit holder is 5 mm lower and stands beside the jack tray, which it cut into. The column covers and key of this draft are replaced by 4.7.

**Draft 4.6, 2026-12-30:** the luggage net's top bar sits in the net slot of roller case draft 5.3 (center Y 2168.95, Z 848.05): it rests on the lip's rear edge and touches the front edge of the top panel. The pull strap is flattened where it touches the case. The net hooks sit at the headliner and stay put. Draft 4.5 was for case 5.2, whose slot was too narrow.

**Draft 4.2 and 4.3, 2026-12-29:** pull edge, cross bar and net bar fitted to the new roller case and to two photos (black car, silver car). The pull edge (4.3) is 192 mm deep and droops 2.5 degrees, a mean of the two photos within about 5 mm; they look along nearly the same slope, so droop and depth can trade off; the bar ends at X 472 with folded tabs; the net bar is 26 mm further forward and 11 mm lower. The roller case, rollers, end covers, bracket, clips, spacers and nuts are superseded: use `../cargo-cover-case/`.

35 of 74 parts redrawn after laying the model over the photos with a matched camera. `parts.csv` says "draft 4" on those rows. The full list of mismatches is `../overlay-check/views/trim.csv`. Nothing has been printed or measured with calipers. README-draft-3.md has the older notes, which still hold for the other parts.

**Redrawn:** steering column covers, cabin air outlets with flaps, front plate base, front bumper side supports, inner sill strips, luggage cover (cassette, rollers, pull edge, cross bar, end covers, clips, spacers, nuts), luggage net bar, amplifier cover and plate, subwoofer cover and loudspeaker cover, cover clips and rivets, tool tray with tools, jack tray, spare bulb box (moved).

**Front plate base:** the car version is bent 40 mm at its six folds so that it lies on the bumper. The loose part is flatter: set BEND = 0 in source/draft-4/lot.py for that shape.

**Still superseded:** the storage box panel, its cover, mat, caps, lock button and trim_partition parts (use `../interior/`), and trim_luggage_cover_support (use `../cargo-cover-case/` for the bracket and `../cargo-cover-holder/` for the holder).

**Neighbors that have to move:** see "open" in trim.csv: stalks and ignition lock, luggage cover studs, padded side trim, subwoofer box, battery cover, left cargo side wall.

- `source/draft-4/`: shapes (trunk, trays, column, outlet, lot, lotcar) and camera matching (ovt, b18, sec, f16, g17).
- `compare/draft-4/`: overlays on photos.
- The only print file is still the side fender grille, unchanged.
- Have someone qualified check the steering column covers before anyone drives with a printed one.

## References (links only, pictures are not copied)
- BMW repair manual, group 51: https://workshop-manuals.com/bmw/3_series_e36/m_coupe_s52_coupe/2_repair_instructions/51__body_equipment_(coupe)/
- Parts diagrams and product photos: https://www.bmwpartsdeal.com/parts-list/1999-bmw-z3_m-coupe_e36/
- Black M Coupe listing: https://bringatrailer.com/listing/1999-bmw-m-coupe-99/
