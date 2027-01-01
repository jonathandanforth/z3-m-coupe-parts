# Design notes

Written while the parts were drawn, newest first. Folders and pictures named here that are not in this repository hold other people's photos and are not shared.


Replaces the trim set's draft 4 roller case, rollers, end covers, bracket, clips, spacers and nuts, and the older `f_blind_*` stand-ins. The `replaces` column of parts.csv names each one. The pull edge, cross bar, net bar and net hooks stay with the trim set.

- `car/` STL and STEP in the master's axes. `parts.csv` in the master's format. `measurements.csv` old size, new size, source, doubt.
- `source/case.py` builds everything (`python3 case.py [names]`, needs lib.py beside it).

## How it was sized
Camera matched to the owner's photo of the open case end, using parts whose place was already known (pillar trim, sill line, amplifier cover), not the case. Those land within 5 px, about 4 mm. The case's own edges then agreed with the trim set's within 3 mm. The end cover was also laid over the black car's photo (within about 5 px). BMW R51 1195 to 1197 show the feet, clips and end cover from other sides.

## Draft 5.4: end covers for printing
Only the end cover's inside changed (outside shape as 5.3), plus the clips and their posts, which follow the pockets. Case, rollers, screws, spacers and nuts are the 5.3 files.
- Pockets, ribs and tab were placed by triangulating two of the owner's photos of the broken cover (source/end-cover-5.4/). All ribs stand along the mold's pull direction, 23.6 degrees off the skin.
- Stronger than BMW's, approved by the owner 2026-12-31: pocket walls 3.0 mm (original 1.4), long ribs 2.2, rounded roots 2 mm. Pocket gap 9.1 (caliper 8.90)
- Estimated: the tab's tip (broken off), the height of the rear pocket's rear wall (broken top), the ramp the clip hooks behind, about 2 mm
- car/cargo_cover_case_end_test: fit test piece, both pockets of the right cover, notch to the front. Print it first
- Print: ASA, 4 walls, supports on, standing on the outer front edge so the layers run along the pocket walls. Strength not tested.
- Clearance to the bracket in the owner's photo of the open case end: judged by eye with a matched camera (about 5 mm); the clip posts cannot be made out for sure and may be broken. The bracket itself is still the 5.3 guess

## Draft 5.3: net slot
5.2 had moved the front lip back 14 mm to clear the real end cover, which squeezed the net slot to 6 mm; the photo shows 13. The car photos cannot tell the end cover's fore-aft place within 6 mm, so the cover now sits 4 mm further forward and the lip 4 mm further forward than in 5.2. The slot is 12.8 mm and the clips land within 3 mm of where the photo showed them. Lip front Y 2155, top panel front Y 2176.

## Draft 5.2: end covers from the real part
the owner's broken right end cover, five pieces: a photo and a scan on the sizing sheet, plus caliper readings. Marks: 51.47 8 399 606, mold 40-410-606-02.01, RH, ABS+PC. The amber lumps are an old glue repair and are left out. The pieces were put back together along the breaks (`source/end-cover-pieces/`), and `source/cover.py` builds the cover from that shape (needs soft.npy). The left one is the mirror image.
Changes: whole end cover; front of the case back 14 mm (Y 2159; corrected in 5.3); clips and their posts moved and turned to the pockets.
Estimated: rib heights (6 to 13 mm), the tab's broken tongue, web shapes. Molded lettering is left out. Tilt in the car (about 17 degrees) comes from two car photos. In the black car the outer front edge lies about 7 mm outside what the photo shows.

## Draft 5.1
Checked against a photo of a silver car with the hatch open. Its camera was solved from 16 points that are not the cover (subwoofer and amplifier covers, heater knobs, tie-down loops, taillight tips): within 6 px, left-out points 1 to 8 mm, heater knobs up to 11 mm. Changes: top 6 mm lower and nearly flat, a crease between top and back, both ends 7 mm further in, end covers pointed. The black car and the photo with the end cover off were laid over again. In the second one the case only fits if that camera moves by 7 mm sideways and 6 mm down, so the pillar trim and sill line there are about 9 mm off. The silver car sees both ends at once and has the better scale, so it won. The holders also show up in this photo, see measurements.csv.
`source/lib.py` moves the ends in (DX): the sideways numbers in case.py are still those of draft 5.

## Doubt
Shapes about 3 mm, sideways place about 4 mm. Estimated: faces hidden in the photo (behind the end wall, under the feet), rollers, the height of the feet (Z 821 to 824), plastic thickness. Only the end cover has caliper sizes.

## For the neighbors
- Side trim: studs at X +-599, Y 2194 and X +-593, Y 2262; pocket floor at Z 816.5; pocket edge unchanged, in measurements.csv. Interior draft 12 has that pocket; but it was cut for the 5.1 end cover. The real one is bigger: outer edge X 619 to 629 at Z 828 to 835, front foot at X 567, Y 2112, Z 800, tab on the outer edge at X 616 to 621, Y 2201 to 2221.
- Net top bar and cross bar: fixed by the trim set, draft 4.1.
- the owner asks first.
